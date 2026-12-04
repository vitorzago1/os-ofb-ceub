import csv
import io
import time
from datetime import date
from decimal import Decimal
from functools import wraps

from flask import Flask, Response, abort, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, current_user, login_required, login_user, logout_user
from flask_wtf.csrf import CSRFError, CSRFProtect
from sqlalchemy import func, or_, text

from config import Config
from dados_demo import criar_dados_demo
from forms import ContractForm, LoginForm, OrderForm, TransitionForm
from models import AuditLog, Contract, ServiceOrder, User, WorkflowEvent, db
from services import (
    brl,
    celula_segura,
    comprometido,
    data_hora,
    dias_de_atraso,
    dinheiro,
    esta_atrasada,
    hoje_brasilia,
    saldo,
    validar_edicao_contrato,
    validar_emissao,
)
from workflow import (
    TODOS_OS_STATUS,
    acoes_permitidas,
    rotulo_acao,
    rotulo_papel,
    rotulo_status,
)

VERSAO = "2.0.0"

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
csrf = CSRFProtect(app)
login = LoginManager(app)
login.login_view = "login_view"
login.login_message = "Entre para acessar o sistema."
app.add_template_filter(brl, "brl")
app.add_template_filter(data_hora, "data_hora")
app.add_template_filter(rotulo_status, "rotulo_status")
app.add_template_filter(rotulo_papel, "rotulo_papel")
app.add_template_filter(rotulo_acao, "rotulo_acao")
FAILED = {}
ROLES = {
    "admin",
    "gestor_contrato",
    "fiscal_tecnico",
    "fiscal_requisitante",
    "fiscal_administrativo",
    "contratada",
}
# D08 (parcial): a contratada não vê contratos, relatórios nem o CSV de todos os contratos.
# O vínculo completo entre usuário e contrato fica para a 3.0.
PAPEIS_INTERNOS = ROLES - {"contratada"}


@login.user_loader
def load_user(i):
    return db.session.get(User, int(i))


def roles(*allowed):
    def deco(fn):
        @wraps(fn)
        def wrap(*a, **k):
            if current_user.role not in allowed:
                abort(403)
            return fn(*a, **k)

        return wrap

    return deco


def pendencias_do_papel(papel):
    """F2 (RN-04): ordens em que o papel tem alguma ação agora. Ordem paga nunca entra."""
    abertas = ServiceOrder.query.filter(ServiceOrder.status != "paga")
    return [o for o in abertas if acoes_permitidas(o.status, papel)]


@app.context_processor
def contador_de_pendencias():
    """Deixa o número de pendências disponível no menu de todas as telas."""
    if not current_user.is_authenticated:
        return {}
    return {"qtd_pendencias": len(pendencias_do_papel(current_user.role))}


@app.context_processor
def datas_para_as_telas():
    """F3: as telas recebem a data de hoje (Brasília) e a conta de dias de atraso."""
    return {"hoje": hoje_brasilia(), "dias_de_atraso": dias_de_atraso}


def numero_em_uso(modelo, numero, ignorar_id=None):
    """D06: confere antes de gravar se o número já existe, em vez de deixar dar erro 500."""
    consulta = modelo.query.filter_by(number=numero)
    if ignorar_id is not None:
        consulta = consulta.filter(modelo.id != ignorar_id)
    return consulta.first() is not None


def audit(action, entity, eid=None, detail=""):
    db.session.add(
        AuditLog(
            actor_id=current_user.id if current_user.is_authenticated else None,
            action=action,
            entity=entity,
            entity_id=eid,
            detail=detail,
            ip=request.headers.get("X-Forwarded-For", request.remote_addr),
        )
    )


@app.after_request
def headers(r):
    r.headers["X-Content-Type-Options"] = "nosniff"
    r.headers["X-Frame-Options"] = "DENY"
    r.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    r.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; script-src 'self' https://cdn.jsdelivr.net; font-src https://cdn.jsdelivr.net; img-src 'self' data:"
    )
    return r


@app.route("/health")
def health():
    """Verificação de saúde (Fichas 4 e 8): responde se o sistema e o banco estão no ar.

    Não pede login, para um monitor externo poder consultar. Não mostra nenhum dado.
    """
    try:
        db.session.execute(text("SELECT 1"))
    except Exception:
        app.logger.exception("Verificação de saúde: o banco não respondeu")
        return {"status": "erro", "banco": "fora do ar", "versao": VERSAO}, 503
    return {"status": "ok", "banco": "ok", "versao": VERSAO}


@app.route("/login", methods=["GET", "POST"])
def login_view():
    form = LoginForm()
    key = request.remote_addr or "local"
    nowt = time.time()
    attempts = [t for t in FAILED.get(key, []) if nowt - t < 300]
    FAILED[key] = attempts
    if len(attempts) >= 5:
        abort(429)
    if form.validate_on_submit():
        u = User.query.filter_by(username=form.username.data.strip()).first()
        if u and u.check_password(form.password.data) and u.active:
            FAILED[key] = []
            login_user(u)
            audit("LOGIN", "User", u.id)
            db.session.commit()
            return redirect(url_for("dashboard"))
        FAILED[key].append(nowt)
        flash("Credenciais inválidas.", "danger")
    return render_template("login.html", form=form)


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    audit("LOGOUT", "User", current_user.id)
    db.session.commit()
    logout_user()
    return redirect(url_for("login_view"))


@app.route("/")
@login_required
def dashboard():
    stats = {
        s: c
        for s, c in db.session.query(ServiceOrder.status, func.count(ServiceOrder.id))
        .group_by(ServiceOrder.status)
        .all()
    }
    total = db.session.query(func.coalesce(func.sum(ServiceOrder.value), 0)).scalar()
    latest = ServiceOrder.query.order_by(ServiceOrder.updated_at.desc()).limit(8).all()
    hoje = hoje_brasilia()
    atrasadas = sum(
        1 for o in ServiceOrder.query.filter_by(status="emitida") if esta_atrasada(o, hoje)
    )
    return render_template(
        "dashboard.html", stats=stats, total=total, latest=latest, atrasadas=atrasadas
    )


@app.route("/contracts")
@login_required
@roles(*PAPEIS_INTERNOS)
def contracts():
    linhas = [(c, comprometido(c), saldo(c)) for c in Contract.query.order_by(Contract.number)]
    return render_template("contracts.html", linhas=linhas)


@app.route("/contracts/new", methods=["GET", "POST"])
@login_required
@roles("admin", "gestor_contrato")
def contract_new():
    f = ContractForm()
    if f.validate_on_submit():
        if numero_em_uso(Contract, f.number.data):
            f.number.errors.append("Já existe um contrato com este número.")
        else:
            x = Contract()
            f.populate_obj(x)
            db.session.add(x)
            db.session.flush()
            audit("CREATE", "Contract", x.id, x.number)
            db.session.commit()
            flash("Contrato cadastrado.", "success")
            return redirect(url_for("contracts"))
    return render_template("form.html", form=f, title="Novo contrato")


@app.route("/contracts/<int:id>/edit", methods=["GET", "POST"])
@login_required
@roles("admin", "gestor_contrato")
def contract_edit(id):
    x = db.get_or_404(Contract, id)
    f = ContractForm(obj=x)
    if f.validate_on_submit():
        erros = validar_edicao_contrato(x, f.total_value.data, f.end_date.data)
        numero_repetido = numero_em_uso(Contract, f.number.data, ignorar_id=x.id)
        if numero_repetido:
            f.number.errors.append("Já existe um contrato com este número.")
        for erro in erros:
            flash(erro, "danger")
        if not numero_repetido and not erros:
            f.populate_obj(x)
            audit("UPDATE", "Contract", x.id, x.number)
            db.session.commit()
            flash("Contrato atualizado.", "success")
            return redirect(url_for("contracts"))
    return render_template("form.html", form=f, title="Editar contrato")


@app.route("/orders")
@login_required
def orders():
    q = ServiceOrder.query
    term = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    if term:
        q = q.filter(
            or_(ServiceOrder.number.ilike(f"%{term}%"), ServiceOrder.description.ilike(f"%{term}%"))
        )
    if status:
        q = q.filter_by(status=status)
    items = q.order_by(ServiceOrder.updated_at.desc()).all()
    so_atrasadas = request.args.get("atrasadas") == "1"
    if so_atrasadas:  # F3: filtro "Só atrasadas"
        hoje = hoje_brasilia()
        items = [o for o in items if esta_atrasada(o, hoje)]
    return render_template(
        "orders.html",
        items=items,
        term=term,
        status=status,
        statuses=TODOS_OS_STATUS,
        so_atrasadas=so_atrasadas,
    )


@app.route("/pendencias")
@login_required
def pendencias():
    """F2: Minhas pendências. Para o admin, que pode agir em tudo, vira "Todas em aberto"."""
    ordens = pendencias_do_papel(current_user.role)
    hoje = hoje_brasilia()
    # As atrasadas vêm primeiro (F3); depois, a do prazo mais próximo.
    ordens.sort(key=lambda o: (not esta_atrasada(o, hoje), o.due_date is None, o.due_date))
    linhas = [(o, acoes_permitidas(o.status, current_user.role)) for o in ordens]
    titulo = "Todas em aberto" if current_user.role == "admin" else "Minhas pendências"
    return render_template("pendencias.html", linhas=linhas, titulo=titulo)


@app.route("/orders/new", methods=["GET", "POST"])
@login_required
@roles("admin", "gestor_contrato")
def order_new():
    f = OrderForm()
    f.contract_id.choices = [
        (c.id, f"{c.number} · {c.supplier} · saldo {brl(saldo(c))}")
        for c in Contract.query.order_by(Contract.number)
    ]
    if not f.contract_id.choices:
        flash("Cadastre um contrato antes da OS/OFB.", "warning")
        return redirect(url_for("contract_new"))
    if f.validate_on_submit():
        contrato = db.session.get(Contract, f.contract_id.data)
        erros = validar_emissao(contrato, f.value.data, f.due_date.data, hoje_brasilia())
        numero_repetido = numero_em_uso(ServiceOrder, f.number.data)
        if numero_repetido:
            f.number.errors.append("Já existe uma OS/OFB com este número.")
        for erro in erros:
            flash(erro, "danger")
        if numero_repetido or erros:
            return render_template("form.html", form=f, title="Emitir OS/OFB")
        x = ServiceOrder(
            number=f.number.data,
            contract_id=contrato.id,
            kind=f.kind.data,
            description=f.description.data,
            value=f.value.data,
            due_date=f.due_date.data,
            created_by=current_user.id,
        )
        db.session.add(x)
        db.session.flush()
        db.session.add(
            WorkflowEvent(
                order_id=x.id,
                action="emitir",
                to_status="emitida",
                notes="OS/OFB emitida",
                actor_id=current_user.id,
            )
        )
        audit("CREATE", "ServiceOrder", x.id, x.number)
        db.session.commit()
        flash("OS/OFB emitida.", "success")
        return redirect(url_for("order_detail", id=x.id))
    return render_template("form.html", form=f, title="Emitir OS/OFB")


@app.route("/orders/<int:id>")
@login_required
def order_detail(id):
    x = db.get_or_404(ServiceOrder, id)
    f = TransitionForm()
    choices = [
        (codigo, rotulo) for codigo, rotulo, _ in acoes_permitidas(x.status, current_user.role)
    ]
    f.action.choices = choices
    return render_template("order_detail.html", o=x, form=f, choices=choices)


@app.route("/orders/<int:id>/transition", methods=["POST"])
@login_required
def transition(id):
    x = db.get_or_404(ServiceOrder, id)
    f = TransitionForm()
    acoes = acoes_permitidas(x.status, current_user.role)
    f.action.choices = [(codigo, rotulo) for codigo, rotulo, _ in acoes]
    if not f.validate_on_submit():
        flash("Etapa inválida ou evidência insuficiente.", "danger")
        return redirect(url_for("order_detail", id=id))
    match = next((a for a in acoes if a[0] == f.action.data), None)
    if not match:
        abort(403)
    old = x.status
    x.status = match[2]
    db.session.add(
        WorkflowEvent(
            order_id=x.id,
            action=match[0],
            from_status=old,
            to_status=x.status,
            notes=f.notes.data.strip(),
            actor_id=current_user.id,
        )
    )
    audit("TRANSITION", "ServiceOrder", x.id, f"{old} -> {x.status}")
    db.session.commit()
    flash("Etapa registrada com trilha de auditoria.", "success")
    return redirect(url_for("order_detail", id=id))


@app.route("/reports")
@login_required
@roles(*PAPEIS_INTERNOS)
def reports():
    rows = (
        db.session.query(
            ServiceOrder.status,
            func.count(ServiceOrder.id),
            func.coalesce(func.sum(ServiceOrder.value), 0),
        )
        .group_by(ServiceOrder.status)
        .all()
    )
    return render_template("reports.html", rows=rows)


@app.route("/reports/orders.csv")
@login_required
@roles(*PAPEIS_INTERNOS)
def report_csv():
    # D12: ponto e vírgula e vírgula decimal, como o Excel em português espera.
    # D16: textos passam por celula_segura para não virarem fórmula.
    out = io.StringIO()
    w = csv.writer(out, delimiter=";")
    w.writerow(["Número", "Tipo", "Contrato", "Descrição", "Valor", "Status", "Prazo"])
    for o in ServiceOrder.query.order_by(ServiceOrder.number):
        w.writerow(
            [
                celula_segura(o.number),
                o.kind,
                celula_segura(o.contract.number),
                celula_segura(o.description),
                str(dinheiro(o.value)).replace(".", ","),
                rotulo_status(o.status),
                o.due_date.strftime("%d/%m/%Y") if o.due_date else "",
            ]
        )
    audit("EXPORT", "ServiceOrder", detail="CSV")
    db.session.commit()
    return Response(
        "\ufeff" + out.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=relatorio_os_ofb.csv"},
    )


@app.route("/audit")
@login_required
@roles("admin", "gestor_contrato")
def audit_view():
    return render_template(
        "audit.html", items=AuditLog.query.order_by(AuditLog.created_at.desc()).limit(200).all()
    )


@app.errorhandler(403)
def e403(e):
    return render_template(
        "error.html", code=403, msg="Acesso não autorizado para este perfil."
    ), 403


@app.errorhandler(404)
def e404(e):
    return render_template("error.html", code=404, msg="Registro não encontrado."), 404


@app.errorhandler(429)
def e429(e):
    return render_template(
        "error.html", code=429, msg="Muitas tentativas. Tente novamente após alguns minutos."
    ), 429


@app.errorhandler(CSRFError)
def erro_formulario_expirado(e):
    """D14: antes aparecia uma página crua, em inglês."""
    return render_template(
        "error.html",
        code=400,
        msg="O formulário expirou. Volte, recarregue a página e tente de novo.",
    ), 400


@app.errorhandler(500)
def erro_interno(e):
    """D14: erro inesperado mostra a tela do sistema. O rollback libera o banco para a tela."""
    db.session.rollback()
    return render_template(
        "error.html", code=500, msg="Algo deu errado. Tente de novo em instantes."
    ), 500


def seed(demo=False):
    """Cria as tabelas e os usuários. Com demo=True, cria também o cenário da apresentação."""
    db.create_all()
    if not User.query.first():
        for name, user, email, role, pwd in [
            ("Administrador", "admin", "admin@aula.local", "admin", "Admin@123"),
            ("Gestor do Contrato", "gestor", "gestor@aula.local", "gestor_contrato", "Gestor@123"),
            ("Fiscal Técnico", "fiscaltec", "fiscaltec@aula.local", "fiscal_tecnico", "Fiscal@123"),
            (
                "Fiscal Requisitante",
                "fiscalreq",
                "fiscalreq@aula.local",
                "fiscal_requisitante",
                "Fiscal@123",
            ),
            (
                "Fiscal Administrativo",
                "fiscaladm",
                "fiscaladm@aula.local",
                "fiscal_administrativo",
                "Fiscal@123",
            ),
            ("Contratada", "contratada", "contratada@aula.local", "contratada", "Empresa@123"),
        ]:
            u = User(name=name, username=user, email=email, role=role)
            u.set_password(pwd)
            db.session.add(u)
        db.session.commit()
    if not Contract.query.first():
        c = Contract(
            number="CT-001/2026",
            supplier="Fornecedor Demonstração Ltda.",
            object="Prestação de serviços de TIC para demonstração acadêmica.",
            total_value=Decimal("250000.00"),
            start_date=date(2026, 1, 1),
            end_date=date(2026, 12, 31),
        )
        db.session.add(c)
        db.session.commit()
    if demo:
        criar_dados_demo(hoje_brasilia())


@app.cli.command("seed")
def seed_command():
    """Cria as tabelas e os dados de demonstração: flask --app app seed."""
    seed(demo=True)
    print("Banco pronto: tabelas e dados de demonstração criados.")


if __name__ == "__main__":
    # Mantém o roteiro do README: `python app.py` prepara o banco e sobe o sistema.
    # Importar o app (testes, servidor WSGI) não toca mais no banco (D02).
    with app.app_context():
        seed(demo=True)
    app.run(host="127.0.0.1", port=5000, debug=False)

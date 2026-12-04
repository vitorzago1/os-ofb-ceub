"""Defeitos corrigidos na Release 2.0. Cada teste falhava antes da correção."""

from datetime import datetime, timedelta, timezone

import pytest
from conftest import status_da_ordem

from app import ROLES, app, db
from models import Contract, ServiceOrder, User, WorkflowEvent
from services import celula_segura, data_hora, hoje_brasilia
from workflow import ROTULOS_ACOES, ROTULOS_PAPEIS, ROTULOS_STATUS, TRANSITIONS, rotulo_status


def dados_da_ordem(contrato_id, valor="100.00", numero="OS-D"):
    return {
        "number": numero,
        "contract_id": contrato_id,
        "kind": "OS",
        "description": "Ordem do teste de defeito.",
        "value": valor,
        "due_date": (hoje_brasilia() + timedelta(days=5)).isoformat(),
    }


# D04 (issue #4): valores inválidos não gravam nem derrubam a página.
@pytest.mark.parametrize("valor", ["Infinity", "sNaN", "NaN", "1.234", "0", "-5", "1e30"])
def test_d04_valor_invalido_e_recusado_sem_erro_500(logar, contrato, valor):
    r = logar("gestor").post("/orders/new", data=dados_da_ordem(contrato, valor=valor))
    assert r.status_code == 200
    with app.app_context():
        assert ServiceOrder.query.filter_by(number="OS-D").first() is None


def test_d04_um_centavo_e_aceito(logar, contrato):
    r = logar("gestor").post("/orders/new", data=dados_da_ordem(contrato, valor="0.01"))
    assert r.status_code == 302


# D05 (issue #5): a edição valida como o cadastro.
def dados_do_contrato(c, **mudancas):
    dados = {
        "number": c.number,
        "supplier": c.supplier,
        "object": c.object,
        "total_value": str(c.total_value),
        "start_date": c.start_date.isoformat(),
        "end_date": c.end_date.isoformat(),
    }
    dados.update(mudancas)
    return dados


def test_d05_edicao_com_fim_antes_do_inicio_e_recusada(logar, contrato):
    with app.app_context():
        c = db.session.get(Contract, contrato)
        dados = dados_do_contrato(c, end_date=(c.start_date - timedelta(days=1)).isoformat())
    r = logar("gestor").post(f"/contracts/{contrato}/edit", data=dados)
    assert "A data final deve ser igual ou posterior à inicial." in r.get_data(as_text=True)


def test_d05_edicao_tira_os_espacos_do_numero(logar, contrato):
    with app.app_context():
        dados = dados_do_contrato(db.session.get(Contract, contrato), number="  CT-ESPACO  ")
    logar("gestor").post(f"/contracts/{contrato}/edit", data=dados)
    with app.app_context():
        assert db.session.get(Contract, contrato).number == "CT-ESPACO"


# D06 (issue #6): número repetido mostra aviso em vez de erro 500.
def test_d06_contrato_com_numero_repetido_mostra_aviso(logar):
    hoje = hoje_brasilia()
    r = logar("gestor").post(
        "/contracts/new",
        data={
            "number": "CT-001/2026",  # já existe no seed
            "supplier": "Outra empresa",
            "object": "Outro objeto",
            "total_value": "10.00",
            "start_date": hoje.isoformat(),
            "end_date": (hoje + timedelta(days=30)).isoformat(),
        },
    )
    assert r.status_code == 200
    assert "Já existe um contrato com este número." in r.get_data(as_text=True)


def test_d06_ordem_com_numero_repetido_mostra_aviso(logar, contrato, criar_ordem):
    criar_ordem()  # cria a OS-T001
    r = logar("gestor").post("/orders/new", data=dados_da_ordem(contrato, numero="OS-T001"))
    assert r.status_code == 200
    assert "Já existe uma OS/OFB com este número." in r.get_data(as_text=True)


# D13 (issue #13): evidência feita só de espaços não conta como texto.
def test_d13_evidencia_com_espacos_nao_registra_a_etapa(logar, criar_ordem):
    ordem_id = criar_ordem(status="emitida")
    logar("contratada").post(
        f"/orders/{ordem_id}/transition", data={"action": "entregar", "notes": "     x     "}
    )
    assert status_da_ordem(ordem_id) == "emitida"


# D11 (issue #11): a trilha e a auditoria mostram o horário de Brasília, não o UTC.
def test_d11_hora_em_utc_aparece_no_horario_de_brasilia():
    # 02:30 de 05/12 em UTC são 23:30 de 04/12 em Brasília. O SQLite devolve a hora sem fuso.
    assert data_hora(datetime(2026, 12, 5, 2, 30)) == "04/12/2026 23:30"
    assert data_hora(datetime(2026, 12, 5, 2, 30, tzinfo=timezone.utc)) == "04/12/2026 23:30"


def test_d11_trilha_da_ordem_mostra_o_horario_de_brasilia(logar, criar_ordem):
    ordem = criar_ordem()
    with app.app_context():
        gestor = User.query.filter_by(username="gestor").one()
        db.session.add(
            WorkflowEvent(
                order_id=ordem,
                action="emitir",
                to_status="emitida",
                actor_id=gestor.id,
                created_at=datetime(2026, 12, 5, 2, 30, tzinfo=timezone.utc),
            )
        )
        db.session.commit()
    pagina = logar("gestor").get(f"/orders/{ordem}").get_data(as_text=True)
    assert "04/12/2026 23:30" in pagina
    assert "05/12/2026 02:30" not in pagina


# Achado ao preparar a demonstração: o seed grava as etapas quase no mesmo instante,
# e a trilha precisa continuar na ordem em que elas foram registradas.
def test_trilha_fica_em_ordem_quando_duas_etapas_tem_a_mesma_hora(logar, criar_ordem):
    ordem = criar_ordem()
    mesma_hora = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    with app.app_context():
        gestor = User.query.filter_by(username="gestor").one()
        for acao, destino in [
            ("emitir", "emitida"),
            ("entregar", "recebimento_provisorio"),
            ("receber_provisorio", "avaliacao_qualidade"),
        ]:
            db.session.add(
                WorkflowEvent(
                    order_id=ordem,
                    action=acao,
                    to_status=destino,
                    actor_id=gestor.id,
                    created_at=mesma_hora,
                )
            )
        db.session.commit()
    pagina = logar("gestor").get(f"/orders/{ordem}").get_data(as_text=True)
    mais_nova = pagina.index("<strong>Recebimento provisório</strong>")
    do_meio = pagina.index("<strong>Objeto entregue</strong>")
    mais_antiga = pagina.index("<strong>OS/OFB emitida</strong>")
    assert mais_nova < do_meio < mais_antiga


# D12 (issue #12): status por extenso nas telas e CSV que o Excel em português abre em colunas.
def test_d12_todo_status_papel_e_acao_tem_nome_por_extenso():
    assert set(ROTULOS_STATUS) == set(TRANSITIONS) | {"paga"}
    assert set(ROTULOS_PAPEIS) == ROLES
    codigos = {codigo for acoes in TRANSITIONS.values() for codigo, *_ in acoes}
    assert codigos <= set(ROTULOS_ACOES)
    assert rotulo_status("status_novo") == "status novo"


def test_d12_status_aparece_por_extenso_na_lista(logar, criar_ordem):
    criar_ordem(status="avaliacao_qualidade")
    pagina = logar("gestor").get("/orders").get_data(as_text=True)
    assert "Avaliação de qualidade" in pagina
    assert "avaliacao qualidade" not in pagina


def test_d12_csv_usa_ponto_e_virgula_e_virgula_decimal(logar, criar_ordem):
    criar_ordem(valor="1234.50")
    linhas = logar("gestor").get("/reports/orders.csv").get_data(as_text=True).splitlines()
    assert linhas[0] == "\ufeffNúmero;Tipo;Contrato;Descrição;Valor;Status;Prazo"
    assert linhas[1].startswith("OS-T001;OS;CT-TESTE;")
    assert ";1234,50;Emitida;" in linhas[1]


# D14 (issue #14): formulário expirado e erro inesperado usam a tela de erro do sistema.
def test_d14_formulario_sem_token_mostra_a_tela_de_erro():
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=True)
    r = app.test_client().post("/login", data={"username": "gestor", "password": "x"})
    assert r.status_code == 400
    assert "O formulário expirou" in r.get_data(as_text=True)


def test_d14_erro_inesperado_mostra_a_tela_de_erro(logar, monkeypatch):
    navegador = logar("gestor")
    app.config["PROPAGATE_EXCEPTIONS"] = False

    def tela_quebrada():
        raise RuntimeError("falha simulada")

    monkeypatch.setitem(app.view_functions, "reports", tela_quebrada)
    r = navegador.get("/reports")
    assert r.status_code == 500
    assert "Algo deu errado" in r.get_data(as_text=True)


# D16 (issue #16): texto que começa com =, +, - ou @ não vira fórmula no CSV.
@pytest.mark.parametrize("texto", ["=1+1", "+55 61", "-2", "@SOMA(A1)"])
def test_d16_celula_que_viraria_formula_ganha_apostrofo(texto):
    assert celula_segura(texto) == "'" + texto


def test_d16_texto_comum_fica_igual():
    assert celula_segura("Manutenção de 40 estações.") == "Manutenção de 40 estações."


def test_d16_csv_neutraliza_formula_na_descricao(logar, criar_ordem):
    ordem = criar_ordem()
    with app.app_context():
        db.session.get(ServiceOrder, ordem).description = "=1+1"
        db.session.commit()
    texto = logar("gestor").get("/reports/orders.csv").get_data(as_text=True)
    assert ";'=1+1;" in texto

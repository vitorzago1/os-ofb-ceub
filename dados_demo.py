"""Dados da demonstração, sempre relativos à data de hoje.

Assim a tela do dia da apresentação mostra o mesmo cenário das capturas do Plano B:
um contrato quase sem saldo, uma OS atrasada há 3 dias e ordens em vários status.
Rode com: flask --app app seed
"""

from datetime import timedelta
from decimal import Decimal

from models import Contract, ServiceOrder, User, WorkflowEvent, db
from workflow import TRANSITIONS

# Caminho feliz da esteira, na ordem.
CAMINHO = [
    "entregar",
    "receber_provisorio",
    "conforme",
    "aderente",
    "receber_definitivo",
    "verificar",
    "autorizar",
    "emitir_nf",
    "regular",
    "pagar",
]

# (número, tipo, descrição, valor, prazo em dias a partir de hoje, status final)
ORDENS = [
    ("OS-2026-001", "OS", "Manutenção preventiva de 40 estações.", "20000.00", -3, "emitida"),
    ("OS-2026-002", "OS", "Instalação de rede no bloco B.", "30000.00", 5, "avaliacao_qualidade"),
    (
        "OFB-2026-003",
        "OFB",
        "Fornecimento de 10 monitores.",
        "15000.00",
        10,
        "recebimento_provisorio",
    ),
    ("OS-2026-004", "OS", "Suporte remoto de novembro.", "20000.00", -10, "faturamento"),
    ("OS-2026-005", "OS", "Treinamento da equipe de TI.", "10000.00", -20, "paga"),
]


def _usuario_que_pode(papeis, usuarios):
    """Escolhe quem executa a etapa: o primeiro papel permitido que não seja o admin."""
    return next(u for u in usuarios if u.role in papeis and u.role != "admin")


def criar_dados_demo(hoje):
    if ServiceOrder.query.first():
        return  # já existem ordens: não mexe em nada
    usuarios = User.query.order_by(User.id).all()
    gestor = next(u for u in usuarios if u.role == "gestor_contrato")

    contrato = Contract(
        number="CT-002/2026",
        supplier="TechServ Soluções Ltda.",
        object="Suporte técnico e manutenção de estações de trabalho.",
        total_value=Decimal("100000.00"),
        start_date=hoje - timedelta(days=60),
        end_date=hoje + timedelta(days=120),
    )
    db.session.add(contrato)
    db.session.flush()

    for numero, tipo, descricao, valor, dias, status_final in ORDENS:
        ordem = ServiceOrder(
            number=numero,
            contract_id=contrato.id,
            kind=tipo,
            description=descricao,
            value=Decimal(valor),
            due_date=hoje + timedelta(days=dias),
            created_by=gestor.id,
        )
        db.session.add(ordem)
        db.session.flush()
        db.session.add(
            WorkflowEvent(
                order_id=ordem.id,
                action="emitir",
                to_status="emitida",
                notes="OS/OFB emitida (dados de demonstração).",
                actor_id=gestor.id,
            )
        )
        for acao in CAMINHO:
            if ordem.status == status_final:
                break
            codigo, _, destino, papeis = next(t for t in TRANSITIONS[ordem.status] if t[0] == acao)
            ator = _usuario_que_pode(papeis, usuarios)
            db.session.add(
                WorkflowEvent(
                    order_id=ordem.id,
                    action=codigo,
                    from_status=ordem.status,
                    to_status=destino,
                    notes="Etapa registrada nos dados de demonstração.",
                    actor_id=ator.id,
                )
            )
            ordem.status = destino
    db.session.commit()

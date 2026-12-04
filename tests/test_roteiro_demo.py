"""Executa, passo a passo, o roteiro da demonstração da apresentação de 07/12.

Se este teste passa, a demo funciona com os dados gerados pelo comando de seed.
"""

import re
from datetime import timedelta

from app import app, db, seed
from models import Contract, ServiceOrder
from services import hoje_brasilia


def contador(pagina, rotulo):
    achado = re.search(rf"{rotulo} <span[^>]*>(\d+)</span>", pagina)
    return int(achado.group(1))


def test_roteiro_demo(logar):
    with app.app_context():
        seed(demo=True)
        ct002 = Contract.query.filter_by(number="CT-002/2026").one()
        os002 = ServiceOrder.query.filter_by(number="OS-2026-002").one().id
        contrato_id, fim = ct002.id, ct002.end_date

    gestor = logar("gestor")

    # 1. Contratos: o contrato da demo mostra Comprometido e Saldo.
    pagina = gestor.get("/contracts").get_data(as_text=True)
    assert "CT-002/2026" in pagina and "R$ 95.000,00" in pagina and "R$ 5.000,00" in pagina

    # 2. OS acima do saldo: bloqueada.
    dados = {
        "number": "OS-DEMO",
        "contract_id": contrato_id,
        "kind": "OS",
        "description": "Tentativa da demonstração.",
        "value": "6000.00",
        "due_date": (hoje_brasilia() + timedelta(days=5)).isoformat(),
    }
    pagina = gestor.post("/orders/new", data=dados).get_data(as_text=True)
    assert "Valor excede o saldo de R$ 5.000,00." in pagina

    # 3. OS com prazo depois do fim do contrato: bloqueada.
    dados.update(value="1000.00", due_date=(fim + timedelta(days=1)).isoformat())
    pagina = gestor.post("/orders/new", data=dados).get_data(as_text=True)
    assert "passa do fim da vigência" in pagina
    with app.app_context():
        assert ServiceOrder.query.filter_by(number="OS-DEMO").first() is None

    # 4. Painel: 1 atrasada; a lista filtrada mostra a OS-2026-001 atrasada há 3 dias.
    pagina = gestor.get("/").get_data(as_text=True)
    assert re.search(r"<small>Atrasadas</small><strong[^>]*>1</strong>", pagina)
    pagina = gestor.get("/orders?atrasadas=1").get_data(as_text=True)
    assert "OS-2026-001" in pagina and "Atrasada há 3 dias" in pagina

    # 5. Fiscal técnico: Minhas pendências, registra "Avaliação conforme" e o contador cai.
    fiscal = logar("fiscaltec")
    pagina = fiscal.get("/pendencias").get_data(as_text=True)
    antes = contador(pagina, "Minhas pendências")
    assert "OS-2026-002" in pagina
    fiscal.post(
        f"/orders/{os002}/transition",
        data={"action": "conforme", "notes": "Rede testada em todas as salas do bloco B."},
    )
    pagina = fiscal.get("/pendencias").get_data(as_text=True)
    assert "OS-2026-002" not in pagina
    assert contador(pagina, "Minhas pendências") == antes - 1
    with app.app_context():
        assert db.session.get(ServiceOrder, os002).status == "avaliacao_aderencia"
    assert "OS-2026-002" in logar("fiscaladm").get("/pendencias").get_data(as_text=True)

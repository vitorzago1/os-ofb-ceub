"""Defeitos corrigidos na Release 2.0. Cada teste falhava antes da correção."""

from datetime import timedelta

import pytest
from conftest import status_da_ordem

from app import app, db
from models import Contract, ServiceOrder
from services import hoje_brasilia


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

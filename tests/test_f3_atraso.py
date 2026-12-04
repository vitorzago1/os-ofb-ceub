"""F3 · Alerta de atraso (issue #27), regra RN-05, e D18 (issue #18)."""

import re
from datetime import date, timedelta
from types import SimpleNamespace

import pytest

from services import dias_de_atraso, esta_atrasada

HOJE = date(2026, 12, 4)


def ordem(status, prazo):
    return SimpleNamespace(status=status, due_date=prazo)


def test_rn05_emitida_vencida_esta_atrasada():
    ontem = HOJE - timedelta(days=1)
    assert esta_atrasada(ordem("emitida", ontem), HOJE)
    assert dias_de_atraso(ordem("emitida", ontem), HOJE) == 1


def test_rn05_prazo_hoje_ainda_nao_esta_atrasada():
    assert not esta_atrasada(ordem("emitida", HOJE), HOJE)


@pytest.mark.parametrize("status", ["recebimento_provisorio", "demanda_correcao", "paga"])
def test_rn05_entregue_nao_esta_atrasada(status):
    """Depois que a contratada entregou, o prazo original não conta mais."""
    assert not esta_atrasada(ordem(status, HOJE - timedelta(days=1)), HOJE)


def test_rn05_ordem_sem_prazo_nao_esta_atrasada():
    assert not esta_atrasada(ordem("emitida", None), HOJE)


def test_rn05_lista_mostra_atrasada_ha_1_dia(logar, criar_ordem):
    criar_ordem(status="emitida", prazo_em_dias=-1)
    pagina = logar("gestor").get("/orders").get_data(as_text=True)
    assert "Atrasada há 1 dia<" in pagina


def test_rn05_painel_conta_as_atrasadas(logar, criar_ordem):
    criar_ordem(status="emitida", prazo_em_dias=-2)
    criar_ordem(status="emitida", prazo_em_dias=3)
    criar_ordem(status="recebimento_provisorio", prazo_em_dias=-5)
    pagina = logar("gestor").get("/").get_data(as_text=True)
    contador = re.search(r"<small>Atrasadas</small><strong[^>]*>(\d+)</strong>", pagina)
    assert contador and contador.group(1) == "1"


def test_rn05_filtro_so_atrasadas(logar, criar_ordem):
    criar_ordem(status="emitida", prazo_em_dias=-2)  # OS-T001, atrasada
    criar_ordem(status="emitida", prazo_em_dias=3)  # OS-T002, no prazo
    pagina = logar("gestor").get("/orders?atrasadas=1").get_data(as_text=True)
    assert "OS-T001" in pagina
    assert "OS-T002" not in pagina


def test_rn05_atrasadas_vem_primeiro_nas_pendencias(logar, criar_ordem):
    criar_ordem(status="nota_fiscal", prazo_em_dias=-10)  # OS-T001: prazo mais antigo
    criar_ordem(status="emitida", prazo_em_dias=-1)  # OS-T002: atrasada
    pagina = logar("contratada").get("/pendencias").get_data(as_text=True)
    assert pagina.index("OS-T002") < pagina.index("OS-T001")


def test_d18_ordem_sem_prazo_nao_derruba_as_telas(logar, criar_ordem):
    ordem_id = criar_ordem(sem_prazo=True)
    gestor = logar("gestor")
    lista = gestor.get("/orders")
    assert lista.status_code == 200
    assert "sem prazo" in lista.get_data(as_text=True)
    assert gestor.get(f"/orders/{ordem_id}").status_code == 200

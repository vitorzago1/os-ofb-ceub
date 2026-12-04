"""F2 · Minhas pendências (issue #26), regra RN-04, e D08 parcial (issue #8)."""

import re

import pytest
from test_caracterizacao import ESPERADO_POR_PAPEL

from workflow import TODOS_OS_STATUS

USUARIO_DO_PAPEL = {
    "contratada": "contratada",
    "fiscal_tecnico": "fiscaltec",
    "fiscal_requisitante": "fiscalreq",
    "fiscal_administrativo": "fiscaladm",
    "gestor_contrato": "gestor",
    "admin": "admin",
}


@pytest.fixture
def uma_ordem_em_cada_status(criar_ordem):
    """Cria 12 ordens, uma em cada status, e devolve {status: número da ordem}."""
    numeros = {}
    for i, status in enumerate(TODOS_OS_STATUS, start=1):
        criar_ordem(status=status)
        numeros[status] = f"OS-T{i:03d}"
    return numeros


@pytest.mark.parametrize("papel", sorted(USUARIO_DO_PAPEL))
def test_rn04_pendencias_por_papel(logar, uma_ordem_em_cada_status, papel):
    pagina = logar(USUARIO_DO_PAPEL[papel]).get("/pendencias").get_data(as_text=True)
    for status, numero in uma_ordem_em_cada_status.items():
        deve_aparecer = status in ESPERADO_POR_PAPEL[papel]
        assert (numero in pagina) == deve_aparecer, f"{papel} × {status}"


def test_rn04_contratada_ve_a_acao_objeto_entregue(logar, criar_ordem):
    criar_ordem(status="emitida")
    pagina = logar("contratada").get("/pendencias").get_data(as_text=True)
    assert "OS-T001" in pagina
    assert "Objeto entregue" in pagina


def test_rn04_recebimento_provisorio_aparece_so_para_o_fiscal_tecnico(logar, criar_ordem):
    criar_ordem(status="recebimento_provisorio")
    assert "OS-T001" in logar("fiscaltec").get("/pendencias").get_data(as_text=True)
    assert "OS-T001" not in logar("contratada").get("/pendencias").get_data(as_text=True)


def test_rn04_menu_mostra_o_total_de_pendencias(logar, uma_ordem_em_cada_status):
    pagina = logar("fiscaltec").get("/pendencias").get_data(as_text=True)
    contador = re.search(r"Minhas pendências <span[^>]*>(\d+)</span>", pagina)
    assert contador and int(contador.group(1)) == 3


def test_rn04_admin_ve_todas_em_aberto(logar, uma_ordem_em_cada_status):
    pagina = logar("admin").get("/pendencias").get_data(as_text=True)
    assert "<h1>Todas em aberto</h1>" in pagina
    assert uma_ordem_em_cada_status["paga"] not in pagina


def test_rn04_ordenacao_pelo_prazo_mais_proximo(logar, criar_ordem):
    criar_ordem(status="emitida", prazo_em_dias=20)  # OS-T001
    criar_ordem(status="emitida", prazo_em_dias=2)  # OS-T002
    pagina = logar("contratada").get("/pendencias").get_data(as_text=True)
    assert pagina.index("OS-T002") < pagina.index("OS-T001")


@pytest.mark.parametrize("rota", ["/contracts", "/reports", "/reports/orders.csv"])
def test_d08_contratada_nao_acessa_contratos_nem_relatorios(logar, rota):
    assert logar("contratada").get(rota).status_code == 403
    assert logar("gestor").get(rota).status_code == 200


def test_d08_menu_da_contratada_esconde_contratos_e_relatorios(logar):
    pagina = logar("contratada").get("/").get_data(as_text=True)
    assert "Relatórios" not in pagina
    assert ">Contratos<" not in pagina

"""Testes de caracterização: registram como a esteira de fiscalização funciona hoje.

Eles foram escritos antes de mexer no app.py. Se uma mudança quebrar algo que já
funcionava, um destes testes fica vermelho (Feathers, 2004; Sommerville, cap. 8).
"""

from datetime import timedelta

import pytest
from conftest import status_da_ordem

from app import app, db
from models import ServiceOrder
from services import hoje_brasilia
from workflow import TODOS_OS_STATUS, TRANSITIONS, acoes_permitidas

# Caminho feliz, da emissão ao pagamento: (ação, usuário que executa).
CAMINHO_FELIZ = [
    ("entregar", "contratada"),
    ("receber_provisorio", "fiscaltec"),
    ("conforme", "fiscaltec"),
    ("aderente", "fiscaladm"),
    ("receber_definitivo", "fiscalreq"),
    ("verificar", "gestor"),
    ("autorizar", "gestor"),
    ("emitir_nf", "contratada"),
    ("regular", "fiscaladm"),
    ("pagar", "fiscaladm"),
]


def registrar(navegador, ordem_id, acao):
    return navegador.post(
        f"/orders/{ordem_id}/transition",
        data={"action": acao, "notes": "Evidência registrada pelo teste."},
    )


def test_fluxo_completo_de_emitida_ate_paga(logar, contrato):
    gestor = logar("gestor")
    r = gestor.post(
        "/orders/new",
        data={
            "number": "OS-100",
            "contract_id": contrato,
            "kind": "OS",
            "description": "Ordem do fluxo completo.",
            "value": "1000.00",
            "due_date": (hoje_brasilia() + timedelta(days=10)).isoformat(),
        },
    )
    assert r.status_code == 302
    with app.app_context():
        ordem_id = ServiceOrder.query.filter_by(number="OS-100").one().id

    navegadores = {}
    for acao, usuario in CAMINHO_FELIZ:
        navegador = navegadores.setdefault(usuario, logar(usuario))
        assert registrar(navegador, ordem_id, acao).status_code == 302

    with app.app_context():
        ordem = db.session.get(ServiceOrder, ordem_id)
        assert ordem.status == "paga"
        # emissão + 10 etapas, cada uma com seu registro na trilha
        assert len(ordem.events) == 11


@pytest.mark.parametrize(
    ("status_inicial", "acao", "usuario", "status_final"),
    [
        ("avaliacao_qualidade", "nao_conforme", "fiscaltec", "demanda_correcao"),
        ("avaliacao_aderencia", "nao_aderente", "fiscaladm", "demanda_correcao"),
        ("demanda_correcao", "corrigido", "contratada", "recebimento_provisorio"),
        ("regularidades", "irregular", "fiscaladm", "regularidades"),
    ],
)
def test_as_tres_voltas_da_esteira(
    logar, criar_ordem, status_inicial, acao, usuario, status_final
):
    ordem_id = criar_ordem(status=status_inicial)
    registrar(logar(usuario), ordem_id, acao)
    assert status_da_ordem(ordem_id) == status_final


def test_papel_sem_permissao_recebe_aviso_e_a_ordem_nao_muda(logar, criar_ordem):
    """Comportamento de hoje: aviso e redirecionamento (302), não erro 403."""
    ordem_id = criar_ordem(status="recebimento_provisorio")
    contratada = logar("contratada")
    r = registrar(contratada, ordem_id, "receber_provisorio")
    assert r.status_code == 302
    assert status_da_ordem(ordem_id) == "recebimento_provisorio"
    pagina = contratada.get(f"/orders/{ordem_id}").get_data(as_text=True)
    assert "Etapa inválida ou evidência insuficiente." in pagina


def test_evidencia_curta_nao_registra_a_etapa(logar, criar_ordem):
    ordem_id = criar_ordem(status="emitida")
    logar("contratada").post(
        f"/orders/{ordem_id}/transition", data={"action": "entregar", "notes": "ok"}
    )
    assert status_da_ordem(ordem_id) == "emitida"


# Status em que cada papel tem alguma ação, tirado do TRANSITIONS (tabela da F2 no plano).
ESPERADO_POR_PAPEL = {
    "contratada": {"emitida", "demanda_correcao", "nota_fiscal"},
    "fiscal_tecnico": {"recebimento_provisorio", "avaliacao_qualidade", "recebimento_definitivo"},
    "fiscal_requisitante": {"avaliacao_qualidade", "recebimento_definitivo"},
    "fiscal_administrativo": {
        "avaliacao_aderencia",
        "glosa_sancao",
        "regularidades",
        "liquidacao",
    },
    "gestor_contrato": {"glosa_sancao", "faturamento"},
    "admin": set(TRANSITIONS),
}


@pytest.mark.parametrize("papel", sorted(ESPERADO_POR_PAPEL))
def test_matriz_papel_status_acao(papel):
    com_acao = {s for s in TODOS_OS_STATUS if acoes_permitidas(s, papel)}
    assert com_acao == ESPERADO_POR_PAPEL[papel]


def test_ordem_paga_nao_tem_acao_para_ninguem():
    for papel in ESPERADO_POR_PAPEL:
        assert acoes_permitidas("paga", papel) == []

"""F1 · Saldo e vigência na emissão (issue #25): RN-01, RN-02 e RN-03.

Os testes de regra usam uma data fixa como "hoje", então não dependem do relógio.
"""

from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from types import SimpleNamespace

from app import app, db
from models import Contract, ServiceOrder
from services import brl, hoje_brasilia, saldo, validar_edicao_contrato, validar_emissao

HOJE = date(2026, 12, 4)


def contrato_de_teste(total="250000.00", emitidas=(), inicio=None, fim=None, prazos=()):
    """Contrato só na memória, sem banco, para testar a regra sozinha."""
    ordens = [SimpleNamespace(value=Decimal(v), due_date=None) for v in emitidas]
    ordens += [SimpleNamespace(value=Decimal("0"), due_date=p) for p in prazos]
    return SimpleNamespace(
        total_value=Decimal(total),
        orders=ordens,
        start_date=inicio or HOJE - timedelta(days=30),
        end_date=fim or date(2026, 12, 31),
    )


# ---------- RN-01: valor dentro do saldo ----------


def test_rn01_valor_igual_ao_saldo_passa():
    contrato = contrato_de_teste(emitidas=["200000.00"])
    assert validar_emissao(contrato, Decimal("50000.00"), HOJE, HOJE) == []


def test_rn01_valor_acima_do_saldo_e_bloqueado():
    contrato = contrato_de_teste(emitidas=["200000.00"])
    erros = validar_emissao(contrato, Decimal("50000.01"), HOJE, HOJE)
    assert erros == ["Valor excede o saldo de R$ 50.000,00."]


def test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento():
    # Em ponto flutuante, 0,10 + 0,20 dá 0,30000000000000004. Com Decimal, dá 0,30.
    contrato = contrato_de_teste(total="1.00", emitidas=["0.10", "0.20", "0.70"])
    assert saldo(contrato) == Decimal("0.00")


# ---------- RN-02: prazo dentro da vigência ----------


def test_rn02_prazo_igual_a_hoje_passa_e_ontem_bloqueia():
    contrato = contrato_de_teste()
    assert validar_emissao(contrato, Decimal("1.00"), HOJE, HOJE) == []
    erros = validar_emissao(contrato, Decimal("1.00"), HOJE - timedelta(days=1), HOJE)
    assert erros == ["O prazo não pode ser antes de 04/12/2026."]


def test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia():
    contrato = contrato_de_teste(fim=date(2026, 12, 31))
    assert validar_emissao(contrato, Decimal("1.00"), date(2026, 12, 31), HOJE) == []
    erros = validar_emissao(contrato, Decimal("1.00"), date(2027, 1, 15), HOJE)
    assert erros == ["O prazo passa do fim da vigência do contrato (31/12/2026)."]


def test_rn02_prazo_antes_do_inicio_da_vigencia_e_bloqueado():
    contrato = contrato_de_teste(inicio=date(2027, 1, 1), fim=date(2027, 12, 31))
    erros = validar_emissao(contrato, Decimal("1.00"), date(2026, 12, 20), HOJE)
    assert erros == ["O prazo não pode ser antes de 01/01/2027."]


def test_rn02_contrato_vencido_nao_recebe_ordem():
    contrato = contrato_de_teste(inicio=date(2025, 1, 1), fim=date(2025, 12, 31))
    erros = validar_emissao(contrato, Decimal("1.00"), HOJE, HOJE)
    assert erros == ["Contrato vencido em 31/12/2025: não pode receber ordem nova."]


# ---------- RN-03: edição do contrato ----------


def test_rn03_reducao_abaixo_do_comprometido_e_bloqueada():
    contrato = contrato_de_teste(emitidas=["200000.00"])
    erros = validar_edicao_contrato(contrato, Decimal("199999.99"), date(2026, 12, 31))
    assert erros == ["O valor total não pode ficar abaixo do já comprometido (R$ 200.000,00)."]
    assert validar_edicao_contrato(contrato, Decimal("200000.00"), date(2026, 12, 31)) == []


def test_rn03_vigencia_antes_do_maior_prazo_e_bloqueada():
    contrato = contrato_de_teste(prazos=[date(2026, 12, 20)])
    erros = validar_edicao_contrato(contrato, Decimal("250000.00"), date(2026, 12, 19))
    assert erros == ["A vigência não pode terminar antes do maior prazo já emitido (20/12/2026)."]


# ---------- apoio ----------


def test_brl_formata_no_padrao_brasileiro():
    assert brl(Decimal("50000")) == "R$ 50.000,00"
    assert brl(Decimal("1234567.8")) == "R$ 1.234.567,80"
    assert brl(0) == "R$ 0,00"


def test_hoje_segue_o_horario_de_brasilia():
    # 23:30 em Brasília do dia 04 já é 02:30 do dia 05 em UTC.
    agora_utc = datetime(2026, 12, 5, 2, 30, tzinfo=timezone.utc)
    assert hoje_brasilia(agora_utc) == date(2026, 12, 4)


# ---------- telas (integração) ----------


def emitir(navegador, contrato_id, valor, prazo, numero="OS-NOVA"):
    return navegador.post(
        "/orders/new",
        data={
            "number": numero,
            "contract_id": contrato_id,
            "kind": "OS",
            "description": "Ordem emitida pelo teste.",
            "value": valor,
            "due_date": prazo.isoformat(),
        },
    )


def test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso(logar, contrato, criar_ordem):
    criar_ordem(valor="99000.00")  # contrato de R$ 100.000: sobram R$ 1.000,00
    r = emitir(logar("gestor"), contrato, "1000.01", hoje_brasilia() + timedelta(days=5))
    assert r.status_code == 200
    assert "Valor excede o saldo de R$ 1.000,00." in r.get_data(as_text=True)
    with app.app_context():
        assert ServiceOrder.query.filter_by(number="OS-NOVA").first() is None


def test_rn01_emissao_dentro_do_saldo_grava(logar, contrato, criar_ordem):
    criar_ordem(valor="99000.00")
    r = emitir(logar("gestor"), contrato, "1000.00", hoje_brasilia() + timedelta(days=5))
    assert r.status_code == 302
    with app.app_context():
        assert saldo(db.session.get(Contract, contrato)) == Decimal("0.00")


def test_rn02_emissao_com_prazo_vencido_nao_grava(logar, contrato):
    r = emitir(logar("gestor"), contrato, "10.00", hoje_brasilia() - timedelta(days=1))
    assert r.status_code == 200
    with app.app_context():
        assert ServiceOrder.query.filter_by(number="OS-NOVA").first() is None


def test_rn03_edicao_abaixo_do_comprometido_nao_grava(logar, contrato, criar_ordem):
    criar_ordem(valor="60000.00")
    with app.app_context():
        c = db.session.get(Contract, contrato)
        dados = {
            "number": c.number,
            "supplier": c.supplier,
            "object": c.object,
            "total_value": "59999.99",
            "start_date": c.start_date.isoformat(),
            "end_date": c.end_date.isoformat(),
        }
    r = logar("gestor").post(f"/contracts/{contrato}/edit", data=dados)
    assert "abaixo do já comprometido (R$ 60.000,00)" in r.get_data(as_text=True)
    with app.app_context():
        assert db.session.get(Contract, contrato).total_value == Decimal("100000.00")


def test_lista_de_contratos_mostra_comprometido_e_saldo(logar, contrato, criar_ordem):
    criar_ordem(valor="25000.50")
    pagina = logar("gestor").get("/contracts").get_data(as_text=True)
    assert "Comprometido" in pagina and "Saldo" in pagina
    assert "R$ 25.000,50" in pagina
    assert "R$ 74.999,50" in pagina


def test_valores_em_reais_no_padrao_brasileiro_em_todas_as_telas(logar, criar_ordem):
    ordem = criar_ordem(valor="12345.60")
    navegador = logar("gestor")
    for endereco in ["/", f"/orders/{ordem}", "/reports"]:
        pagina = navegador.get(endereco).get_data(as_text=True)
        assert "R$ 12.345,60" in pagina, endereco
        assert "12345.60" not in pagina, endereco

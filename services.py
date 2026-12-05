"""Regras de negócio da Release 2.0, separadas das rotas para poderem ser testadas sozinhas.

Cada função cita a regra (RN) que implementa. A ligação entre regra, código e teste
fica na matriz de rastreabilidade (docs/01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).
"""

from datetime import datetime, timedelta, timezone
from decimal import Decimal

CENTAVO = Decimal("0.01")

# Horário de Brasília: UTC−3, sem horário de verão desde 2019. Um fuso fixo evita
# depender do pacote tzdata no Windows.
FUSO_BRASILIA = timezone(timedelta(hours=-3))


def hora_brasilia(momento):
    """D11: o banco guarda a hora em UTC; para mostrar, converte para Brasília.

    O SQLite devolve a hora sem fuso. Nesse caso ela é tratada como UTC, que é como foi gravada.
    """
    if momento.tzinfo is None:
        momento = momento.replace(tzinfo=timezone.utc)
    return momento.astimezone(FUSO_BRASILIA)


def hoje_brasilia(agora=None):
    """Data de hoje no horário de Brasília. `agora` serve para os testes fixarem a hora."""
    return hora_brasilia(agora or datetime.now(timezone.utc)).date()


def data_hora(momento):
    """Data e hora de Brasília para as telas: "04/12/2026 23:30"."""
    return hora_brasilia(momento).strftime("%d/%m/%Y %H:%M")


def dinheiro(valor):
    """Converte para Decimal com 2 casas. O SQLite guarda número com vírgula flutuante,
    então somar direto poderia gerar erro de arredondamento (ADR-003)."""
    return Decimal(str(valor)).quantize(CENTAVO)


def brl(valor):
    """Formata no padrão brasileiro: 50000 vira "R$ 50.000,00"."""
    texto = f"{dinheiro(valor):,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def celula_segura(texto):
    """D16: no Excel, uma célula que começa com =, +, - ou @ vira fórmula.
    Um apóstrofo na frente faz a planilha tratar a célula como texto."""
    texto = str(texto)
    return "'" + texto if texto[:1] in ("=", "+", "-", "@", "\t", "\r") else texto


def comprometido(contrato):
    """Soma das OS/OFB já emitidas no contrato."""
    return sum((dinheiro(o.value) for o in contrato.orders), Decimal("0.00"))


def saldo(contrato):
    """RN-01: saldo = valor total do contrato − soma das OS/OFB já emitidas."""
    return dinheiro(contrato.total_value) - comprometido(contrato)


def validar_emissao(contrato, valor, prazo, hoje):
    """RN-01 e RN-02: devolve a lista de erros. Lista vazia quer dizer que pode emitir."""
    if contrato.end_date < hoje:
        return [f"Contrato vencido em {contrato.end_date:%d/%m/%Y}: não pode receber ordem nova."]

    erros = []
    disponivel = saldo(contrato)
    if dinheiro(valor) > disponivel:
        erros.append(f"Valor excede o saldo de {brl(disponivel)}.")

    primeiro_dia = max(hoje, contrato.start_date)
    if prazo < primeiro_dia:
        erros.append(f"O prazo não pode ser antes de {primeiro_dia:%d/%m/%Y}.")
    elif prazo > contrato.end_date:
        erros.append(
            f"O prazo passa do fim da vigência do contrato ({contrato.end_date:%d/%m/%Y})."
        )
    return erros


def validar_edicao_contrato(contrato, novo_total, novo_fim):
    """RN-03: o contrato não pode encolher abaixo do que já foi emitido nele."""
    erros = []
    usado = comprometido(contrato)
    if dinheiro(novo_total) < usado:
        erros.append(f"O valor total não pode ficar abaixo do já comprometido ({brl(usado)}).")

    prazos = [o.due_date for o in contrato.orders if o.due_date]
    if prazos and novo_fim < max(prazos):
        erros.append(
            "A vigência não pode terminar antes do maior prazo já emitido "
            f"({max(prazos):%d/%m/%Y})."
        )
    return erros


def esta_atrasada(ordem, hoje):
    """RN-05: atrasada = prazo vencido e a contratada ainda não entregou (status "emitida").

    Ordem em correção não conta pelo prazo original, porque a contratada já entregou.
    """
    return ordem.status == "emitida" and ordem.due_date is not None and hoje > ordem.due_date


def dias_de_atraso(ordem, hoje):
    """Quantos dias a ordem passou do prazo (0 se não está atrasada)."""
    return (hoje - ordem.due_date).days if esta_atrasada(ordem, hoje) else 0

"""Esteira de fiscalização da OS/OFB: quem pode fazer o quê em cada status.

Antes, essa regra estava repetida em duas rotas do app.py. Agora fica num lugar só
e pode ser testada sem abrir o navegador (ADR-002).
"""

# Para cada status: (código da ação, rótulo na tela, próximo status, papéis que podem agir).
TRANSITIONS = {
    "emitida": [("entregar", "Objeto entregue", "recebimento_provisorio", {"contratada", "admin"})],
    "recebimento_provisorio": [
        (
            "receber_provisorio",
            "Recebimento provisório",
            "avaliacao_qualidade",
            {"fiscal_tecnico", "admin"},
        )
    ],
    "avaliacao_qualidade": [
        (
            "conforme",
            "Avaliação conforme",
            "avaliacao_aderencia",
            {"fiscal_tecnico", "fiscal_requisitante", "admin"},
        ),
        (
            "nao_conforme",
            "Não conformidade",
            "demanda_correcao",
            {"fiscal_tecnico", "fiscal_requisitante", "admin"},
        ),
    ],
    "avaliacao_aderencia": [
        ("aderente", "Aderente", "recebimento_definitivo", {"fiscal_administrativo", "admin"}),
        ("nao_aderente", "Não aderente", "demanda_correcao", {"fiscal_administrativo", "admin"}),
    ],
    "demanda_correcao": [
        ("corrigido", "Correção entregue", "recebimento_provisorio", {"contratada", "admin"})
    ],
    "recebimento_definitivo": [
        (
            "receber_definitivo",
            "Recebimento definitivo",
            "glosa_sancao",
            {"fiscal_tecnico", "fiscal_requisitante", "admin"},
        )
    ],
    "glosa_sancao": [
        (
            "verificar",
            "Glosa/sanção verificada",
            "faturamento",
            {"gestor_contrato", "fiscal_administrativo", "admin"},
        )
    ],
    "faturamento": [
        ("autorizar", "Faturamento autorizado", "nota_fiscal", {"gestor_contrato", "admin"})
    ],
    "nota_fiscal": [
        ("emitir_nf", "Nota fiscal registrada", "regularidades", {"contratada", "admin"})
    ],
    "regularidades": [
        ("regular", "Regularidades comprovadas", "liquidacao", {"fiscal_administrativo", "admin"}),
        ("irregular", "Pendência documental", "regularidades", {"fiscal_administrativo", "admin"}),
    ],
    "liquidacao": [("pagar", "Pagamento registrado", "paga", {"fiscal_administrativo", "admin"})],
}

# Todos os status possíveis: os 11 que têm ação mais o final, "paga".
TODOS_OS_STATUS = sorted(TRANSITIONS.keys() | {"paga"})


def acoes_permitidas(status, papel):
    """Ações que o papel pode executar numa ordem com este status.

    Devolve uma lista de (código, rótulo, próximo status). Lista vazia quer dizer que o
    papel não tem nada a fazer nessa ordem agora.
    """
    return [
        (codigo, rotulo, destino)
        for codigo, rotulo, destino, papeis in TRANSITIONS.get(status, [])
        if papel in papeis
    ]

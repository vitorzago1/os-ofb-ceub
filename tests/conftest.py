import os
import sys
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

import pytest

# O config.py lê as variáveis de ambiente quando é importado. Por isso o banco em
# memória e a chave dos testes são definidos antes de importar o app.
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "chave-apenas-para-testes"

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import FAILED, app, db, seed  # noqa: E402
from models import Contract, ServiceOrder, User  # noqa: E402
from services import hoje_brasilia  # noqa: E402

# Senhas dos usuários de demonstração criados pelo seed().
SENHAS = {
    "admin": "Admin@123",
    "gestor": "Gestor@123",
    "fiscaltec": "Fiscal@123",
    "fiscalreq": "Fiscal@123",
    "fiscaladm": "Fiscal@123",
    "contratada": "Empresa@123",
}


@pytest.fixture(autouse=True)
def ambiente_isolado():
    """Cada teste começa com banco limpo, dados de demonstração e nenhum bloqueio de login."""
    config_original = dict(app.config)
    with app.app_context():
        db.drop_all()
        seed()
    FAILED.clear()
    yield
    FAILED.clear()
    app.config.clear()
    app.config.update(config_original)


@pytest.fixture
def logar():
    """Devolve uma função que abre um navegador de teste já logado com o usuário pedido.

    Cada chamada cria um navegador separado, como se fossem pessoas diferentes.
    """
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)

    def _logar(usuario):
        navegador = app.test_client()
        r = navegador.post("/login", data={"username": usuario, "password": SENHAS[usuario]})
        assert r.status_code == 302, f"o login de {usuario} falhou"
        return navegador

    return _logar


@pytest.fixture
def contrato():
    """Contrato próprio dos testes, com vigência relativa a hoje, para não vencer com o calendário."""
    hoje = hoje_brasilia()
    with app.app_context():
        c = Contract(
            number="CT-TESTE",
            supplier="Empresa de Teste Ltda.",
            object="Serviço usado nos testes automatizados.",
            total_value=Decimal("100000.00"),
            start_date=hoje - timedelta(days=30),
            end_date=hoje + timedelta(days=365),
        )
        db.session.add(c)
        db.session.commit()
        return c.id


@pytest.fixture
def criar_ordem(contrato):
    """Devolve uma função que grava uma OS direto no banco, no status pedido."""

    def _criar(
        status="emitida", valor="1000.00", prazo_em_dias=10, contrato_id=None, sem_prazo=False
    ):
        with app.app_context():
            gestor = User.query.filter_by(username="gestor").one()
            numero = f"OS-T{ServiceOrder.query.count() + 1:03d}"
            o = ServiceOrder(
                number=numero,
                contract_id=contrato_id or contrato,
                kind="OS",
                description="Ordem criada pelo teste.",
                value=Decimal(valor),
                status=status,
                due_date=None if sem_prazo else hoje_brasilia() + timedelta(days=prazo_em_dias),
                created_by=gestor.id,
            )
            db.session.add(o)
            db.session.commit()
            return o.id

    return _criar


def status_da_ordem(ordem_id):
    with app.app_context():
        return db.session.get(ServiceOrder, ordem_id).status

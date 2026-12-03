import os
import sys
from pathlib import Path

import pytest

# O config.py lê as variáveis de ambiente quando é importado. Por isso o banco em
# memória e a chave dos testes são definidos antes de importar o app.
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "chave-apenas-para-testes"

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import FAILED, app, db, seed  # noqa: E402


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

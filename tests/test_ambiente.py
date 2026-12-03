import hashlib

from app import app, db, seed
from models import User


def test_python_tem_scrypt_para_o_hash_de_senha():
    """D01: o Werkzeug usa scrypt por padrão; o Python 3.9 do macOS (LibreSSL) não tem."""
    assert hasattr(hashlib, "scrypt"), "Use Python 3.12, como indica o README"


def test_senha_nao_fica_em_texto_puro():
    """RF-01, exemplo da Ficha 3: a senha é guardada só como hash."""
    u = User(username="teste")
    u.set_password("Segredo@123")
    assert u.password_hash != "Segredo@123"
    assert u.check_password("Segredo@123")


def test_testes_usam_banco_em_memoria():
    """D02: os testes não tocam no os_ofb.db de desenvolvimento."""
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"


def test_seed_pode_rodar_de_novo_sem_duplicar_usuarios():
    with app.app_context():
        seed()
        assert db.session.query(User).count() == 6


def test_comando_seed_prepara_o_banco():
    """D02: o seed virou o comando `flask --app app seed`."""
    with app.app_context():
        db.drop_all()
    resultado = app.test_cli_runner().invoke(args=["seed"])
    assert resultado.exit_code == 0, resultado.output
    with app.app_context():
        assert db.session.query(User).count() == 6

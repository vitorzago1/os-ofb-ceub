from decimal import Decimal

from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    DecimalField,
    PasswordField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, InputRequired, Length, StopValidation, ValidationError


def tirar_espacos(texto):
    """Tira os espaços do começo e do fim antes de validar e gravar (D05 e D13)."""
    return texto.strip() if isinstance(texto, str) else texto


def valor_em_reais(form, field):
    """D04: aceita só números finitos, com até 2 casas, de R$ 0,01 a R$ 999.999.999.999,99."""
    valor = field.data
    if valor is None:  # texto que não é número: o próprio campo já avisou
        raise StopValidation()
    if not valor.is_finite():
        raise StopValidation("Informe um número válido.")
    if valor >= Decimal("1000000000000"):
        raise StopValidation("Valor grande demais.")
    if valor != valor.quantize(Decimal("0.01")):
        raise StopValidation("Use no máximo 2 casas decimais.")
    if valor < Decimal("0.01"):
        raise StopValidation("O valor mínimo é R$ 0,01.")


class LoginForm(FlaskForm):
    username = StringField("Usuário", validators=[DataRequired(), Length(max=80)])
    password = PasswordField("Senha", validators=[DataRequired(), Length(max=128)])
    submit = SubmitField("Entrar")


class ContractForm(FlaskForm):
    number = StringField(
        "Número", filters=[tirar_espacos], validators=[DataRequired(), Length(max=50)]
    )
    supplier = StringField(
        "Contratada", filters=[tirar_espacos], validators=[DataRequired(), Length(max=160)]
    )
    object = TextAreaField(
        "Objeto", filters=[tirar_espacos], validators=[DataRequired(), Length(max=4000)]
    )
    total_value = DecimalField(
        "Valor total",
        validators=[InputRequired(message="Informe o valor."), valor_em_reais],
        places=2,
    )
    start_date = DateField("Início", validators=[DataRequired()])
    end_date = DateField("Fim", validators=[DataRequired()])
    submit = SubmitField("Salvar contrato")

    def validate_end_date(self, field):
        """D05: a mesma regra de datas vale no cadastro e na edição."""
        if self.start_date.data and field.data and field.data < self.start_date.data:
            raise ValidationError("A data final deve ser igual ou posterior à inicial.")


class OrderForm(FlaskForm):
    number = StringField(
        "Número", filters=[tirar_espacos], validators=[DataRequired(), Length(max=50)]
    )
    contract_id = SelectField("Contrato", coerce=int, validators=[DataRequired()])
    kind = SelectField(
        "Tipo", choices=[("OS", "Ordem de Serviço"), ("OFB", "Ordem de Fornecimento de Bens")]
    )
    description = TextAreaField(
        "Descrição", filters=[tirar_espacos], validators=[DataRequired(), Length(max=4000)]
    )
    value = DecimalField(
        "Valor", validators=[InputRequired(message="Informe o valor."), valor_em_reais], places=2
    )
    due_date = DateField("Prazo", validators=[DataRequired()])
    submit = SubmitField("Emitir OS/OFB")


class TransitionForm(FlaskForm):
    action = SelectField("Ação", validators=[DataRequired()])
    notes = TextAreaField(
        "Evidência / observações",
        filters=[tirar_espacos],
        validators=[DataRequired(), Length(min=5, max=4000)],
    )
    submit = SubmitField("Registrar etapa")

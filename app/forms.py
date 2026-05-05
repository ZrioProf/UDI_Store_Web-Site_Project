from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import BooleanField, EmailField, IntegerField, PasswordField, SelectField, StringField, SubmitField, \
    TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Optional


class RegisterForm(FlaskForm):
    username = StringField(
        "Имя пользователя",
        validators=[DataRequired(), Length(min=2, max=80)],
    )
    email = EmailField(
        "Email",
        validators=[DataRequired(), Email()],
    )
    password = PasswordField(
        "Пароль",
        validators=[DataRequired(), Length(min=6)],
    )
    password_repeat = PasswordField(
        "Повторите пароль",
        validators=[DataRequired(), EqualTo("password", message="Пароли должны совпадать.")],
    )
    submit = SubmitField("Создать аккаунт")


class LoginForm(FlaskForm):
    email = EmailField(
        "Email",
        validators=[DataRequired(), Email()],
    )
    password = PasswordField(
        "Пароль",
        validators=[DataRequired()],
    )
    submit = SubmitField("Войти")


class ProductForm(FlaskForm):
    name = StringField(
        "Название товара",
        validators=[DataRequired(), Length(min=2, max=120)],
    )

    brand = StringField(
        "Бренд",
        validators=[DataRequired(), Length(min=2, max=80)],
        default="UDI",
    )

    price = IntegerField(
        "Цена",
        validators=[DataRequired(), NumberRange(min=1)],
    )

    short_description = StringField(
        "Краткое описание",
        validators=[DataRequired(), Length(min=5, max=255)],
    )

    description = TextAreaField(
        "Полное описание",
        validators=[DataRequired(), Length(min=10)],
    )

    specifications = TextAreaField(
        "Характеристики",
        validators=[DataRequired()],
    )

    stock = IntegerField(
        "Количество на складе",
        validators=[DataRequired(), NumberRange(min=0)],
        default=0,
    )

    category_id = SelectField(
        "Категория",
        coerce=int,
        validators=[DataRequired()],
    )

    is_featured = BooleanField("Показывать на главной странице")

    image = FileField(
        "Изображение товара",
        validators=[
            Optional(),
            FileAllowed(["jpg", "jpeg", "png", "webp", "svg"], "Можно загружать только изображения."),
        ],
    )

    submit = SubmitField("Сохранить товар")

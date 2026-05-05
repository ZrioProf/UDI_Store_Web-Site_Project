from datetime import datetime
from functools import wraps

from flask import Blueprint, current_app, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from werkzeug.utils import secure_filename

from app import db
from app.forms import ProductForm
from app.models import Category, Product


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(func):
    """Проверяет, что пользователь вошёл в аккаунт и является администратором."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated:
            flash("Сначала войдите в аккаунт.", "warning")
            return redirect(url_for("auth.login"))

        if not current_user.is_admin:
            flash("У вас нет доступа к админ-панели.", "danger")
            return redirect(url_for("main.index"))

        return func(*args, **kwargs)

    return wrapper


def save_product_image(file):
    """Сохраняет изображение товара в static/uploads и возвращает путь для БД."""
    if not file or not file.filename:
        return None

    original_filename = secure_filename(file.filename)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{timestamp}_{original_filename}"

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    upload_folder.mkdir(parents=True, exist_ok=True)

    file_path = upload_folder / filename
    file.save(file_path)

    return f"uploads/{filename}"


def fill_category_choices(form):
    """Заполняет список категорий в форме товара."""
    categories = Category.query.order_by(Category.name).all()
    form.category_id.choices = [(category.id, category.name) for category in categories]


@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    products_count = Product.query.count()
    categories_count = Category.query.count()

    return render_template(
        "admin/dashboard.html",
        products_count=products_count,
        categories_count=categories_count,
    )


@admin_bp.route("/products")
@login_required
@admin_required
def products():
    products_list = Product.query.order_by(Product.created_at.desc()).all()
    return render_template("admin/products.html", products=products_list)


@admin_bp.route("/products/create", methods=["GET", "POST"])
@login_required
@admin_required
def create_product():
    form = ProductForm()
    fill_category_choices(form)

    if form.validate_on_submit():
        image_filename = "drone-placeholder.svg"

        uploaded_image = save_product_image(form.image.data)
        if uploaded_image:
            image_filename = uploaded_image

        product = Product(
            name=form.name.data,
            brand=form.brand.data,
            price=form.price.data,
            short_description=form.short_description.data,
            description=form.description.data,
            specifications=form.specifications.data,
            stock=form.stock.data,
            category_id=form.category_id.data,
            is_featured=form.is_featured.data,
            image_filename=image_filename,
        )

        db.session.add(product)
        db.session.commit()

        flash("Товар успешно добавлен.", "success")
        return redirect(url_for("admin.products"))

    return render_template(
        "admin/product_form.html",
        form=form,
        title="Добавить товар",
    )


@admin_bp.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
@login_required
@admin_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)

    form = ProductForm(obj=product)
    fill_category_choices(form)

    if form.validate_on_submit():
        product.name = form.name.data
        product.brand = form.brand.data
        product.price = form.price.data
        product.short_description = form.short_description.data
        product.description = form.description.data
        product.specifications = form.specifications.data
        product.stock = form.stock.data
        product.category_id = form.category_id.data
        product.is_featured = form.is_featured.data

        uploaded_image = save_product_image(form.image.data)
        if uploaded_image:
            product.image_filename = uploaded_image

        db.session.commit()

        flash("Товар успешно обновлён.", "success")
        return redirect(url_for("admin.products"))

    return render_template(
        "admin/product_form.html",
        form=form,
        title="Редактировать товар",
        product=product,
    )


@admin_bp.route("/products/<int:product_id>/delete", methods=["POST"])
@login_required
@admin_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)

    db.session.delete(product)
    db.session.commit()

    flash("Товар удалён.", "info")
    return redirect(url_for("admin.products"))

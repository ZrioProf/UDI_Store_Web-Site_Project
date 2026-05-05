from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.models import Category, Order, Product

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    featured_products = Product.query.filter_by(is_featured=True).limit(3).all()
    return render_template("index.html", featured_products=featured_products)


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/catalog")
def catalog():
    category_slug = request.args.get("category", "")
    search_query = request.args.get("q", "").strip()
    sort = request.args.get("sort", "newest")
    stock_filter = request.args.get("stock", "")

    categories = Category.query.order_by(Category.name).all()

    query = Product.query

    if category_slug:
        query = query.filter(Product.category.has(Category.slug == category_slug))

    if search_query:
        query = query.filter(
            or_(
                Product.name.ilike(f"%{search_query}%"),
                Product.brand.ilike(f"%{search_query}%"),
                Product.short_description.ilike(f"%{search_query}%"),
            )
        )

    if stock_filter == "in_stock":
        query = query.filter(Product.stock > 0)

    if sort == "price_asc":
        query = query.order_by(Product.price.asc())
    elif sort == "price_desc":
        query = query.order_by(Product.price.desc())
    elif sort == "name_asc":
        query = query.order_by(Product.name.asc())
    elif sort == "stock_desc":
        query = query.order_by(Product.stock.desc())
    else:
        query = query.order_by(Product.created_at.desc())

    products = query.all()

    return render_template(
        "catalog.html",
        products=products,
        categories=categories,
        active_category=category_slug,
        search_query=search_query,
        sort=sort,
        stock_filter=stock_filter,
    )


@main_bp.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("product.html", product=product)


@main_bp.route("/profile")
@login_required
def profile():
    orders = Order.query.filter_by(
        user_id=current_user.id
    ).order_by(Order.created_at.desc()).all()

    return render_template(
        "profile.html",
        user=current_user,
        orders=orders,
    )


@main_bp.route("/orders/<int:order_id>")
@login_required
def order_detail(order_id):
    order = Order.query.get_or_404(order_id)

    if order.user_id != current_user.id:
        flash("Нет доступа к этому заказу.", "danger")
        return redirect(url_for("main.profile"))

    return render_template("order_detail.html", order=order)


@main_bp.route("/selector")
def selector():
    purpose = request.args.get("purpose")
    products = []

    # Простая логика подбора дрона под задачу.
    if purpose == "travel":
        products = Product.query.join(Category).filter(Category.slug.in_(["mini", "air"])).all()
    elif purpose == "video":
        products = Product.query.join(Category).filter(Category.slug.in_(["air", "mavic"])).all()
    elif purpose == "beginner":
        products = Product.query.join(Category).filter(Category.slug == "mini").all()
    elif purpose == "pro":
        products = Product.query.join(Category).filter(Category.slug == "mavic").all()
    elif purpose == "speed":
        products = Product.query.join(Category).filter(Category.slug == "fpv").all()

    return render_template("selector.html", purpose=purpose, products=products)

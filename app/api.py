from flask import Blueprint, jsonify

from app.models import Category, Product


api_bp = Blueprint("api", __name__)


@api_bp.route("/products")
def products_api():
    products = Product.query.order_by(Product.id).all()

    return jsonify([
        {
            "id": product.id,
            "name": product.name,
            "brand": product.brand,
            "price": product.price,
            "category": product.category.name,
            "short_description": product.short_description,
            "stock": product.stock,
            "is_featured": product.is_featured,
        }
        for product in products
    ])


@api_bp.route("/products/<int:product_id>")
def product_detail_api(product_id):
    product = Product.query.get_or_404(product_id)

    return jsonify({
        "id": product.id,
        "name": product.name,
        "brand": product.brand,
        "price": product.price,
        "category": product.category.name,
        "description": product.description,
        "specifications": product.specs_list(),
        "stock": product.stock,
    })


@api_bp.route("/categories")
def categories_api():
    categories = Category.query.order_by(Category.name).all()

    return jsonify([
        {
            "id": category.id,
            "name": category.name,
            "slug": category.slug,
        }
        for category in categories
    ])

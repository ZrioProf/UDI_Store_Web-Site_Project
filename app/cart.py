from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app import db
from app.models import CartItem, Order, OrderItem, Product

cart_bp = Blueprint("cart", __name__, url_prefix="/cart")


@cart_bp.route("/")
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total_price = sum(item.product.price * item.quantity for item in cart_items)

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total_price=total_price,
    )


@cart_bp.route("/add/<int:product_id>", methods=["POST"])
@login_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)

    if product.stock <= 0:
        flash("К сожалению, этого товара сейчас нет в наличии.", "warning")
        return redirect(url_for("main.product_detail", product_id=product.id))

    cart_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=product.id,
    ).first()

    if cart_item:
        if cart_item.quantity >= product.stock:
            flash("Нельзя добавить больше товаров, чем есть на складе.", "warning")
            return redirect(url_for("cart.cart"))

        cart_item.quantity += 1
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=product.id,
            quantity=1,
        )
        db.session.add(cart_item)

    db.session.commit()
    flash(f"Товар «{product.name}» добавлен в корзину.", "success")
    return redirect(url_for("cart.cart"))


@cart_bp.route("/increase/<int:item_id>", methods=["POST"])
@login_required
def increase_quantity(item_id):
    item = CartItem.query.get_or_404(item_id)

    if item.user_id != current_user.id:
        flash("Нет доступа к этой позиции корзины.", "danger")
        return redirect(url_for("cart.cart"))

    if item.quantity >= item.product.stock:
        flash("Нельзя добавить больше товаров, чем есть на складе.", "warning")
        return redirect(url_for("cart.cart"))

    item.quantity += 1
    db.session.commit()

    return redirect(url_for("cart.cart"))


@cart_bp.route("/decrease/<int:item_id>", methods=["POST"])
@login_required
def decrease_quantity(item_id):
    item = CartItem.query.get_or_404(item_id)

    if item.user_id != current_user.id:
        flash("Нет доступа к этой позиции корзины.", "danger")
        return redirect(url_for("cart.cart"))

    item.quantity -= 1

    if item.quantity <= 0:
        db.session.delete(item)

    db.session.commit()

    return redirect(url_for("cart.cart"))


@cart_bp.route("/remove/<int:item_id>", methods=["POST"])
@login_required
def remove_from_cart(item_id):
    item = CartItem.query.get_or_404(item_id)

    if item.user_id != current_user.id:
        flash("Нет доступа к этой позиции корзины.", "danger")
        return redirect(url_for("cart.cart"))

    db.session.delete(item)
    db.session.commit()

    flash("Товар удалён из корзины.", "info")
    return redirect(url_for("cart.cart"))


@cart_bp.route("/checkout", methods=["POST"])
@login_required
def checkout():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()

    if not cart_items:
        flash("Корзина пуста.", "warning")
        return redirect(url_for("cart.cart"))

    for item in cart_items:
        if item.product.stock < item.quantity:
            flash(
                f"Товара «{item.product.name}» недостаточно на складе. "
                f"Доступно: {item.product.stock}.",
                "warning",
            )
            return redirect(url_for("cart.cart"))

    total_price = sum(item.product.price * item.quantity for item in cart_items)

    order = Order(
        user_id=current_user.id,
        total_price=total_price,
        status="Оформлен",
    )

    db.session.add(order)
    db.session.flush()

    for item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price_at_purchase=item.product.price,
        )

        item.product.stock -= item.quantity

        db.session.add(order_item)
        db.session.delete(item)

    db.session.commit()

    return redirect(url_for("cart.order_success", order_id=order.id))


@cart_bp.route("/success/<int:order_id>")
@login_required
def order_success(order_id):
    order = Order.query.get_or_404(order_id)

    if order.user_id != current_user.id:
        flash("Нет доступа к этому заказу.", "danger")
        return redirect(url_for("main.index"))

    return render_template("order_success.html", order=order)

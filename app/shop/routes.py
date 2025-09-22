from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from flask_login import login_required, current_user
from ..extenshions import db
from ..models import Product, Order, OrderItem


shop = Blueprint("shop", __name__)



@shop.route("/")
def index():
    products = Product.query.all()
    return render_template("index.html", products=products)


@shop.route("/product/<int:id>")
def product_detail(id):
    product = Product.query.get_or_404(id)
    return render_template("product_detail.html", product=product)


@shop.route("/cart")
def cart():
    cart_items = session.get("cart", {})
    products = []
    total = 0
    for product_id, qty in cart_items.items():
        product = Product.query.get(product_id)
        subtotal = product.price * qty
        total += subtotal
        products.append({"product": product, "qty": qty, "subtotal": subtotal})
    return render_template("cart.html", products=products, total=total)


@shop.route("/add_to_cart/<int:id>")
def add_to_cart(id):
    cart = session.get("cart", {})
    cart[str(id)] = cart.get(str(id), 0) + 1
    session["cart"] = cart
    flash("Product added to cart!", "success")
    return redirect(url_for("shop.cart"))


@shop.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():
    cart = session.get("cart", {})
    if request.method == "POST":
        if not cart:
            flash("Cart is empty!", "warning")
            return redirect(url_for("shop.index"))
        total = 0
        order = Order(user_id=current_user.id, total=0)
        db.session.add(order)
        db.session.commit()
        for product_id, qty in cart.items():
            product = Product.query.get(product_id)
            subtotal = product.price * qty
            total += subtotal
            order_item = OrderItem(order_id=order.id, product_id=product.id, quantity=qty, price=product.price)
            db.session.add(order_item)
        order.total = total
        db.session.commit()
        session["cart"] = {}
        flash("Order placed successfully!", "success")
        return redirect(url_for("shop.orders"))
    return render_template("checkout.html")


@shop.route("/orders")
@login_required
def orders():
    orders = Order.query.filter_by(user_id=current_user.id).all()
    return render_template("orders.html", orders=orders)





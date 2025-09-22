from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..extenshions import db
from ..models import Product

admin = Blueprint("admin", __name__)




@admin.route("/")
@login_required
def dashboard():
    if not current_user.is_admin:
        flash("Unauthorized access!", "danger")
        return redirect(url_for("shop.index"))
    products = Product.query.all()
    return render_template("dashboard.html", products=products)



@admin.route("/add", methods=["GET", "POST"])
@login_required
def add_product():
    if not current_user.is_admin:
        return redirect(url_for("shop.index"))
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        price = float(request.form["price"])
        category = request.form["category"]
        stock = int(request.form["stock"])
        product = Product(name=name, description=description, price=price, category=category, stock=stock)
        db.session.add(product)
        db.session.commit()
        flash("Product added successfully!", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("add_product.html")




@admin.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_product(id):
    if not current_user.is_admin:
        flash("Unauthorized access!", "danger")
        return redirect(url_for("shop.index"))

    product = Product.query.get_or_404(id)

    if request.method == "POST":
        product.name = request.form["name"]
        product.description = request.form["description"]
        product.price = float(request.form["price"])
        product.category = request.form["category"]
        product.stock = int(request.form["stock"])
        db.session.commit()
        flash("Product updated successfully!", "success")
        return redirect(url_for("admin.dashboard"))

    return render_template("edit_product.html", product=product)




@admin.route("/delete/<int:id>")
def delete_product(id):
    if not current_user.is_admin:
        flash("Unauthorized access!", "danger")
        return redirect(url_for("shop.index"))

    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash("Product deleted successfully!", "success")
    return redirect(url_for("admin.dashboard"))
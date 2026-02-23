
from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    return sqlite3.connect("store.db")

@app.route("/")
def home():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()
    return render_template("index.html", products=products)

@app.route("/add_to_cart/<int:pid>")
def add_to_cart(pid):
    cart = session.get("cart", [])
    cart.append(pid)
    session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    db = get_db()
    cart = session.get("cart", [])
    items = []
    total = 0
    for pid in cart:
        product = db.execute("SELECT * FROM products WHERE id=?", (pid,)).fetchone()
        if product:
            items.append(product)
            total += product[3]
    return render_template("cart.html", items=items, total=total)

@app.route("/checkout")
def checkout():
    session.pop("cart", None)
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)

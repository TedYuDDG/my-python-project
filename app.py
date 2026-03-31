import sqlite3
from flask import Flask, render_template, request,redirect, url_for

app = Flask(__name__)

@app.get("/")
def login_Page():
    return render_template("login.html")

@app.post("/login")
def login():
    username = request.form["username"]
    password = request.form["password"]
    # 连接数据库
    conn = sqlite3.connect("users.db")
    # 创建游标（cursor）
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return redirect(url_for("show_products"))
    else:
        return "oops"

@app.get("/register")
def show_register():
    return render_template("register.html")

@app.post("/register")
def register():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    conn.commit()
    conn.close()

    return "register success"

@app.route("/products")
def show_products():
    keyword = request.args.get("keyword")  # 👈 获取搜索词

    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    if keyword:
        cursor.execute(
            "SELECT id, name, price FROM products WHERE name LIKE ?",
            ("%" + keyword + "%",)
        )
    else:
        cursor.execute("SELECT id, name, price FROM products")

    products = cursor.fetchall()
    conn.close()

    return render_template("products.html", products=products)

# 添加产品
@app.route("/add_product", methods=["POST"])
def add_product():
    name = request.form["name"]
    price = request.form["price"]

    # 👇 直接在这里操作数据库
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (name, price)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("show_products"))
@app.route("/delete_product/<int:product_id>", methods=["POST"])
def delete_product(product_id):

    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (product_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("show_products"))

# 改产品信息
@app.route("/edit_product/<int:product_id>")
def edit_product(product_id):
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, price FROM products WHERE id=?",
        (product_id,)
    )

    product = cursor.fetchone()
    conn.close()

    return render_template("edit_product.html", product=product)

# 更新产品信息
@app.route("/update_product/<int:product_id>", methods=["POST"])
def update_product(product_id):
    name = request.form["name"]
    price = request.form["price"]

    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE products SET name=?, price=? WHERE id=?",
        (name, price, product_id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("show_products"))

if __name__ == "__main__":
    app.run()
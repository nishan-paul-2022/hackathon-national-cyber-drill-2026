import sqlite3
from flask import Flask, request, Response

app = Flask(__name__)
DB = "/tmp/shop.db"
FLAG = "NCD2026{un10n_b4s3d_sql1_dump}"


def init_db():
    c = sqlite3.connect(DB)
    c.executescript(
        """
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS secrets;
        CREATE TABLE products(id INTEGER, name TEXT, price TEXT);
        INSERT INTO products VALUES (1,'Widget','9.99'),(2,'Gadget','14.50'),(3,'Sprocket','3.25');
        CREATE TABLE secrets(id INTEGER, flag TEXT);
        INSERT INTO secrets VALUES (1, ?);
        """.replace("?", "'%s'" % FLAG)
    )
    c.commit()
    c.close()


@app.route("/")
def home():
    return '<h1>Acme Shop</h1><p>Browse a product: <a href="/product?id=1">/product?id=1</a></p>'


@app.route("/product")
def product():
    pid = request.args.get("id", "1")
    con = sqlite3.connect(DB)
    cur = con.cursor()
    q = "SELECT name, price FROM products WHERE id = %s" % pid
    try:
        rows = cur.execute(q).fetchall()
    except Exception as e:
        return Response("SQL error: %s" % e, status=500)
    finally:
        con.close()
    if not rows:
        return "<p>No such product.</p>"
    out = "".join("<li>%s - $%s</li>" % (n, p) for n, p in rows)
    return "<h1>Product</h1><ul>%s</ul>" % out


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, threaded=True)

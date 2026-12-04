from flask import Flask, request, Response

app = Flask(__name__)
FLAG = "NCD2026{brut3_f0rc3d_w3b_l0g1n}"

VALID_USERS = {"admin": "autumn2026!"}

FORM = """<!doctype html><html><head><title>Acme Ops Login</title></head>
<body><h1>Acme Ops Portal</h1>
<form method="POST" action="/login">
  <input name="username" placeholder="username">
  <input name="password" type="password" placeholder="password">
  <button>Sign in</button>
</form></body></html>"""


@app.route("/")
def home():
    return '<h1>Acme Ops</h1><p>Staff login: <a href="/login">/login</a></p>'


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return FORM
    user = request.form.get("username", "")
    pw = request.form.get("password", "")
    if user not in VALID_USERS:
        return Response("Unknown user", status=401)
    if pw != VALID_USERS[user]:
        return Response("Invalid password", status=401)
    return "<h1>Welcome, %s</h1><p>Ops token: <pre>%s</pre></p>" % (user, FLAG)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, threaded=True)

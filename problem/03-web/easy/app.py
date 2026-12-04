from flask import Flask, Response

app = Flask(__name__)

FLAG = "NCD2026{d1r_brut3_f0und_th3_4dm1n}"

HOME = """<!doctype html>
<html><head><title>Acme Intranet Portal</title></head>
<body><h1>Acme Corp Intranet</h1>
<p>Welcome. Authorised staff only.</p></body></html>"""

ADMIN = """<!doctype html>
<html><head><title>Admin Console</title></head>
<body><h1>Admin Console</h1>
<p>Restricted area. Maintenance token:</p>
<pre>%s</pre></body></html>""" % FLAG


@app.after_request
def banner(resp):
    resp.headers["Server"] = "AcmeHTTP/2.4.7"
    resp.headers["X-Powered-By"] = "AcmeFramework/1.2"
    return resp


@app.route("/")
def home():
    return HOME


@app.route("/robots.txt")
def robots():
    return Response("User-agent: *\nDisallow: /uploads/\n", mimetype="text/plain")


@app.route("/uploads/")
def uploads():
    return Response("Index forbidden", status=403)


@app.route("/admin")
def admin():
    return ADMIN


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

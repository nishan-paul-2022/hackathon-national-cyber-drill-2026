import subprocess
from flask import Flask, request, Response

app = Flask(__name__)


@app.route("/")
def home():
    return '<h1>Acme DNS Tools</h1><p>Try: <a href="/lookup?host=localhost">/lookup?host=localhost</a></p>'


@app.route("/lookup")
def lookup():
    host = request.args.get("host", "localhost")
    out = subprocess.run("host " + host, shell=True,
                         capture_output=True, text=True)
    return Response("<pre>%s%s</pre>" % (out.stdout, out.stderr), mimetype="text/html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

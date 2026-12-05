#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer

TARGET = "acme_sysadmin"
FLAG = "NCD2026{sh3rl0ck_f0und_th3_h4ndl3}"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _status(self):
        name = self.path.rstrip("/").split("/")[-1]
        return 200 if name == TARGET else 404

    def do_HEAD(self):
        self.send_response(self._status())
        self.end_headers()

    def do_GET(self):
        if self._status() == 200:
            body = (
                "<html><body><h1>@%s</h1>"
                "<p>Acme Corp sysadmin &mdash; internal profile.</p>"
                "<p>private note to self: %s</p></body></html>" % (TARGET, FLAG)
            ).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8899), Handler).serve_forever()

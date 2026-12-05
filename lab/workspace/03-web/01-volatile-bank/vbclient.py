import sys, json, base64, hashlib, os, urllib.request, http.cookiejar
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

class VB:
    def __init__(self, base):
        self.base = base.rstrip('/')
        self.cj = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
        self.k = None
        self.s = None
        self.st = None

    def _raw(self, method, path, data=None, ctype=None):
        url = self.base + '/api/' + path
        headers = {}
        body = None
        if data is not None:
            body = data if isinstance(data, bytes) else data.encode()
            if ctype:
                headers['Content-Type'] = ctype
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            with self.op.open(req, timeout=20) as r:
                return r.status, r.read().decode(errors='replace')
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode(errors='replace')

    def handshake(self):
        _, t = self._raw('GET', 'handshake')
        j = json.loads(t)
        self.st = j
        if j.get('enc') and j.get('cfg'):
            self.s = 1
            cfg = j['cfg']
            parts = sorted(cfg['k'], key=lambda x: x[0])
            passphrase = ''.join(base64.b64decode(x[1]).decode()[::-1] for x in parts)
            salt = base64.b64decode(cfg['s'])
            self.k = hashlib.pbkdf2_hmac('sha256', passphrase.encode(), salt, cfg['n'], dklen=32)
        else:
            self.k = None
            self.s = None
        return j

    def _pad_spaces(self, s):
        n = len(s.encode())
        t = max(256, ((n + 255) // 256) * 256)
        return s + ' ' * (t - n)

    def seal(self, o):
        iv = os.urandom(16)
        pt = self._pad_spaces(json.dumps(o)).encode()
        padlen = 16 - (len(pt) % 16)
        pt += bytes([padlen]) * padlen
        enc = Cipher(algorithms.AES(self.k), modes.CBC(iv)).encryptor()
        ct = enc.update(pt) + enc.finalize()
        blob = bytes([self.s]) + iv + ct
        return base64.b64encode(blob).decode()

    def open(self, b):
        raw = base64.b64decode(b.strip())
        assert raw[0] == self.s, 'fmt'
        iv = raw[1:17]
        ct = raw[17:]
        dec = Cipher(algorithms.AES(self.k), modes.CBC(iv)).decryptor()
        pt = dec.update(ct) + dec.finalize()
        padlen = pt[-1]
        pt = pt[:-padlen]
        return json.loads(pt.decode(errors='replace'))

    def call(self, method, path, body=None):
        if self.k is None:
            self.handshake()
        if body is not None:
            status, t = self._raw(method, path, self.seal(body), 'text/plain')
        else:
            status, t = self._raw(method, path)
        try:
            j = self.open(t) if (self.k and t[:1] != '{') else json.loads(t)
        except Exception:
            j = {'ok': False, 'error': 'BAD_ENVELOPE', 'raw': t[:200]}
        if isinstance(j, dict):
            j['_status'] = status
        return j

    def get(self, p):
        return self.call('GET', p)

    def post(self, p, b=None):
        return self.call('POST', p, b if b is not None else {})


if __name__ == '__main__':
    base = sys.argv[1]
    vb = VB(base)
    print('HS:', json.dumps(vb.handshake()))
    # quick register+login smoke
    import random
    u = 'sayf%d' % random.randint(1000, 9999)
    email = u + '@test.local'
    pw = 'Passw0rd123!'
    print('REG:', json.dumps(vb.post('register', {'username': u, 'email': email, 'mobile': '0170000000', 'password': pw})))
    print('LOGIN:', json.dumps(vb.post('login', {'email': email, 'password': pw})))
    print('PROFILE:', json.dumps(vb.get('profile')))

import sys, re, random, urllib.request, urllib.parse, http.cookiejar

B = "http://114.130.119.18:10011"

class NS:
    def __init__(self):
        self.cj = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
    def req(self, path, data=None, headers=None):
        url = B + path
        d = urllib.parse.urlencode(data).encode() if data is not None else None
        r = urllib.request.Request(url, data=d, headers=headers or {})
        try:
            with self.op.open(r, timeout=15) as resp:
                return resp.getcode(), resp.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode('utf-8', 'replace')

def strip(h):
    t = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    t = re.sub(r'<[^>]*>', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

def openmail(ns, name):
    ns.req("/mail")
    return ns.req("/mail/open", {"email": name})

def readmail(ns, name):
    ns.req("/mail")
    c, h = ns.req("/mail/open", {"email": name})
    return h

if __name__ == "__main__":
    ns = NS()
    u = "sayf%d" % random.randint(10000,99999)
    email = u
    # open mailbox
    c,h = openmail(ns, email)
    print("open mail:", c)
    # register
    c,h = ns.req("/register", {"username":u, "email":u+"@mail.northstar.test", "password":"Passw0rd1!"})
    print("register:", c)
    print("  reg body:", strip(h)[:400])
    # read OTP from mailbox (new session for reading is fine but reuse)
    mh = readmail(ns, email)
    codes = re.findall(r'\b(\d{6})\b', mh)
    print("  mail codes:", codes)
    print("  mail snippet:", strip(mh)[:500])

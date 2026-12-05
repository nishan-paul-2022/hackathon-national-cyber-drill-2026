import sys, json, random
from vbclient import VB
base = sys.argv[1]
def mk():
    vb = VB(base); vb.handshake()
    u = 'sayf%d' % random.randint(100000, 999999)
    mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
    vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
    vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
    return vb, vb.get('profile')['profile']

vb, me = mk()
payees = vb.get('payees').get('payees', [])
print('payees:', json.dumps(payees))
targets = [p['account_no'] for p in payees]
for acc in targets:
    v2, _ = mk()  # fresh session to avoid lock
    x = v2.post('balance/check', {'account_no': acc})
    print('CHECK', acc, '->', json.dumps(x)[:300])

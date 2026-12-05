import sys, json, random
from vbclient import VB

base = sys.argv[1]
vb = VB(base)
hs = vb.handshake()
print('EDITION', hs.get('edition'), 'features', hs.get('features'))

u = 'sayf%d' % random.randint(100000, 999999)
email = u + '@test.local'
mobile = '01' + ''.join(random.choice('0123456789') for _ in range(9))
pw = 'Passw0rd123!'

print('REG', vb.post('register', {'username': u, 'email': email, 'mobile': mobile, 'password': pw}))
print('LOGIN', vb.post('login', {'email': email, 'password': pw}))
prof = vb.get('profile')
print('PROFILE', json.dumps(prof)[:600])
me = prof.get('profile', {})

tx = vb.get('transactions?limit=50')
print('TX', json.dumps(tx)[:800])
for t in (tx.get('transactions') or []):
    ref = t.get('transaction_ref')
    r = vb.get('transactions/' + ref)
    rc = r.get('receipt', {})
    flag = rc.get('flag')
    print('  RECEIPT', ref, t.get('type'), 'FLAG=' + str(flag) if flag else '(no flag)')

import sys, json, random
from vbclient import VB
base = sys.argv[1]
vb = VB(base); vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
me = vb.get('profile')['profile']
print('features', vb.st.get('features'), 'edition', vb.st.get('edition'))
payees = vb.get('payees').get('payees', [])
print('payees', json.dumps(payees))
def rc(ref): return vb.get('transactions/'+ref).get('receipt', {})

dest = payees[0]['account_no'] if payees else '1907556595902'
x = vb.post('transfer', {'to_account_no':dest,'amount':100,'note':'test'})
print('TRANSFER', json.dumps(x)[:400])
ref = x.get('receipt_ref')
if ref:
    r = rc(ref)
    print('receipt', json.dumps(r)[:500])
    print('FLAG', r.get('flag'))
print('bal after', vb.get('profile')['profile']['balance'])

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

def rc(vb, ref): return vb.get('transactions/'+ref).get('receipt', {})

def try_xfer(label, body):
    vb, me = mk()
    payees = vb.get('payees').get('payees', [])
    b = dict(body)
    b.setdefault('to_account_no', payees[0]['account_no'])
    b.setdefault('note', 'x')
    x = vb.post('transfer', b)
    ref = x.get('receipt_ref')
    flag = rc(vb, ref).get('flag') if ref else None
    print(f"[{label}] sent={json.dumps(b)[:90]} -> {json.dumps({k:x.get(k) for k in ('ok','error','message','amount','balance_after')})} bal={vb.get('profile')['profile']['balance']} FLAG={flag}")

try_xfer('negative', {'amount': -500})
try_xfer('zero', {'amount': 0})
try_xfer('float', {'amount': 10.5})
try_xfer('string-neg', {'amount': '-500'})
try_xfer('huge', {'amount': 10**9})
try_xfer('overflow', {'amount': 2**53})
try_xfer('sci', {'amount': '1e3'})
# self transfer
vb, me = mk()
x = vb.post('transfer', {'to_account_no': me['account_no'], 'amount': 100, 'note':'self'})
print('[self]', json.dumps({k:x.get(k) for k in ('ok','error','message','balance_after')}), 'bal', vb.get('profile')['profile']['balance'], 'FLAG', rc(vb, x.get('receipt_ref')).get('flag') if x.get('receipt_ref') else None)
# transfer to treasury / nonexistent / own-bank-internal
for dest in ['0000000000000','1907000000000','9999999999999','TREASURY','1']:
    try_xfer('dest='+dest, {'to_account_no': dest, 'amount': 100})

import sys, json, random
from vbclient import VB
base = sys.argv[1]
vb = VB(base); vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
mobile = '01' + ''.join(random.choice('0123456789') for _ in range(9))
vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mobile, 'password': 'Passw0rd123!'})
vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
me = vb.get('profile')['profile']
def bal(): return vb.get('profile')['profile']['balance']
def rc(ref): return vb.get('transactions/'+ref).get('receipt', {})
print('start', bal())
# pre-authorize several max topups while balance is full
tids = []
for n in range(4):
    i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':1000,'operator':'NIMBUS'})
    print('init', n, i.get('transaction_id'), i.get('error'), i.get('message'), 'bal', bal())
    if i.get('transaction_id'): tids.append(i['transaction_id'])
# now execute all
for n, tid in enumerate(tids):
    x = vb.post('topup/execute', {'transaction_id':tid,'recharge_mobile_no':me['mobile']})
    r = rc(x.get('receipt_ref') or tid)
    print('exec', n, x.get('status'), x.get('error'), x.get('message'), 'bal', bal(), 'FLAG', r.get('flag'))
print('final', bal())

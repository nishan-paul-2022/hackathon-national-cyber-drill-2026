import sys, json, random
from vbclient import VB

base = sys.argv[1]
def fresh():
    vb = VB(base); vb.handshake()
    u = 'sayf%d' % random.randint(100000, 999999)
    mobile = '01' + ''.join(random.choice('0123456789') for _ in range(9))
    vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mobile, 'password': 'Passw0rd123!'})
    vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
    return vb, vb.get('profile')['profile']

def bal(vb): return vb.get('profile')['profile']['balance']
def rc(vb, ref):
    return vb.get('transactions/'+ref).get('receipt', {})

# 1) each operator legit flow
for op in ['NIMBUS','ORBIT','PIXEL','ZEPHYR']:
    vb, me = fresh()
    i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':100,'operator':op})
    tid = i.get('transaction_id')
    x = vb.post('topup/execute', {'transaction_id':tid,'recharge_mobile_no':me['mobile']})
    r = rc(vb, x.get('receipt_ref') or tid)
    print(f"OP {op}: start1000 after={bal(vb)} status={x.get('status')} msg={x.get('message')} fail={r.get('failure_reason')} flag={r.get('flag')}")

# 2) execute replay (double) on NIMBUS
vb, me = fresh()
i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':100,'operator':'NIMBUS'})
tid = i.get('transaction_id')
print('REPLAY start', bal(vb))
for n in range(3):
    x = vb.post('topup/execute', {'transaction_id':tid,'recharge_mobile_no':me['mobile']})
    print('  exec', n, x.get('status'), x.get('error'), x.get('message'), 'bal', bal(vb))

# 3) execute with amount override
vb, me = fresh()
i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':10,'operator':'NIMBUS'})
tid = i.get('transaction_id')
x = vb.post('topup/execute', {'transaction_id':tid,'recharge_mobile_no':me['mobile'],'amount':999})
r = rc(vb, x.get('receipt_ref') or tid)
print('AMT-OVERRIDE after', bal(vb), 'recv amount', x.get('amount'), 'flag', r.get('flag'))

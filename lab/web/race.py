import sys, json, random, threading
from vbclient import VB
base = sys.argv[1]

vb = VB(base); vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
me = vb.get('profile')['profile']
print('edition', vb.st.get('edition'), 'start bal', me['balance'])

# pre-authorize N max topups (init does not debit)
N = 8
tids = []
for _ in range(N):
    i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':1000,'operator':'NIMBUS'})
    if i.get('transaction_id'): tids.append(i['transaction_id'])
print('preauthorized', len(tids), 'bal', vb.get('profile')['profile']['balance'])

results = {}
def worker(tid):
    c = VB(base)
    c.cj = vb.cj  # share session cookies
    c.k = vb.k; c.s = vb.s; c.st = vb.st
    x = c.post('topup/execute', {'transaction_id':tid,'recharge_mobile_no':me['mobile']})
    results[tid] = (x.get('status'), x.get('error'))

ts = [threading.Thread(target=worker, args=(t,)) for t in tids]
for t in ts: t.start()
for t in ts: t.join()
ok = sum(1 for v in results.values() if v[0]=='COMPLETED' and not v[1])
print('parallel results', json.dumps(results))
print('successful executes', ok, 'final bal', vb.get('profile')['profile']['balance'])
# look for flags on all tx
for t in vb.get('transactions?limit=50').get('transactions', []):
    r = vb.get('transactions/'+t['transaction_ref']).get('receipt', {})
    if r.get('flag'): print('FLAG', t['transaction_ref'], r['flag'])

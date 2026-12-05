import sys, json, random, threading, urllib.request
from vbclient import VB
base = sys.argv[1].rstrip('/')

vb = VB(base); vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
me = vb.get('profile')['profile']
print('edition', vb.st.get('edition'), 'start bal', me['balance'])

# build Cookie header from jar
cookie_hdr = '; '.join('%s=%s' % (c.name, c.value) for c in vb.cj)

N = 10
tids = []
for _ in range(N):
    i = vb.post('topup/initialize', {'account_no':me['account_no'],'account_id':me['account_id'],'mobile_no':me['mobile'],'amount':1000,'operator':'NIMBUS'})
    if i.get('transaction_id'): tids.append(i['transaction_id'])
print('preauthorized', len(tids))

results = {}
barrier = threading.Barrier(len(tids))
def worker(tid):
    body = vb.seal({'transaction_id':tid,'recharge_mobile_no':me['mobile']}).encode()
    req = urllib.request.Request(base+'/api/topup/execute', data=body, method='POST',
          headers={'Content-Type':'text/plain','Cookie':cookie_hdr})
    barrier.wait()
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            t = r.read().decode()
    except urllib.error.HTTPError as e:
        t = e.read().decode()
    try:
        j = vb.open(t) if t[:1] != '{' else json.loads(t)
    except Exception:
        j = {'raw': t[:80]}
    results[tid] = (j.get('status'), j.get('error'))

ts = [threading.Thread(target=worker, args=(t,)) for t in tids]
for t in ts: t.start()
for t in ts: t.join()
ok = sum(1 for v in results.values() if v[0]=='COMPLETED' and not v[1])
print('results', json.dumps(results))
print('successful', ok, 'final bal', vb.get('profile')['profile']['balance'])
for t in vb.get('transactions?limit=50').get('transactions', []):
    r = vb.get('transactions/'+t['transaction_ref']).get('receipt', {})
    if r.get('flag'): print('FLAG', r['flag'])

import sys, json, random
from vbclient import VB
base = sys.argv[1]
def mk(extra=None):
    vb = VB(base); vb.handshake()
    u = 'sayf%d' % random.randint(100000, 999999)
    mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
    body = {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'}
    if extra: body.update(extra)
    reg = vb.post('register', body)
    vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
    return vb, vb.get('profile').get('profile', {}), reg

print('=== balance/check full response ===')
vb, me, _ = mk()
for n in range(3):
    x = vb.post('balance/check', {'account_no': me['account_no']})
    print(n, json.dumps(x)[:300])
# try tampering account_no at balance/check
print('tamper acct=treasury:', json.dumps(vb.post('balance/check', {'account_no': '0000000000000'}))[:200])

print('=== v3 register reward fields ===')
for extra in [
    {'promo':'LASER'}, {'promo_code':'LASER'}, {'referral':'ADMIN'}, {'referral_code':'VB'},
    {'reward':True}, {'bonus':True}, {'role':'admin'}, {'is_admin':True}, {'account_type':'premium'},
    {'welcome_credit':1000000}, {'balance':999999}, {'coupon':'REWARD'},
]:
    vb, me, reg = mk(extra)
    bal = me.get('balance')
    # check tx for flag
    flag=None
    for t in vb.get('transactions?limit=50').get('transactions', []):
        r = vb.get('transactions/'+t['transaction_ref']).get('receipt', {})
        if r.get('flag'): flag=r['flag']
    print(json.dumps(extra), '-> reg', reg.get('ok'), reg.get('message'), 'bal', bal, 'FLAG', flag)

import sys, json, random
from vbclient import VB

base = sys.argv[1]
vb = VB(base)
vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
email = u + '@test.local'
mobile = '01' + ''.join(random.choice('0123456789') for _ in range(9))
pw = 'Passw0rd123!'
vb.post('register', {'username': u, 'email': email, 'mobile': mobile, 'password': pw})
vb.post('login', {'email': email, 'password': pw})
me = vb.get('profile')['profile']
print('START balance', me['balance'], 'acct', me['account_no'], 'id', me['account_id'])

def bal():
    return vb.get('profile')['profile']['balance']

def rcpt(ref):
    r = vb.get('transactions/' + ref)
    return r.get('receipt', {})

def topup(amount, operator='NIMBUS', **over):
    init_body = {'account_no': me['account_no'], 'account_id': me['account_id'],
                 'mobile_no': me['mobile'], 'amount': amount, 'operator': operator}
    init_body.update(over.get('init', {}))
    i = vb.post('topup/initialize', init_body)
    print('  init', json.dumps(i)[:300])
    tid = i.get('transaction_id')
    if not tid:
        return
    exec_body = {'transaction_id': tid, 'recharge_mobile_no': me['mobile']}
    exec_body.update(over.get('exec', {}))
    x = vb.post('topup/execute', exec_body)
    print('  exec', json.dumps(x)[:400])
    ref = x.get('receipt_ref') or x.get('transaction_id') or tid
    rc = rcpt(ref)
    if rc.get('flag'):
        print('  *** FLAG', rc['flag'])
    print('  balance now', bal())

for amt in [50, -500, 0, 100000]:
    print('=== topup amount', amt, '===')
    topup(amt)

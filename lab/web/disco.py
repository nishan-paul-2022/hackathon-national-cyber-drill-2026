import sys, json, random
from vbclient import VB
base = sys.argv[1]
vb = VB(base); vb.handshake()
u = 'sayf%d' % random.randint(100000, 999999)
mob = '01' + ''.join(random.choice('0123456789') for _ in range(9))
vb.post('register', {'username': u, 'email': u+'@t.local', 'mobile': mob, 'password': 'Passw0rd123!'})
vb.post('login', {'email': u+'@t.local', 'password': 'Passw0rd123!'})

paths = ['profile','balance','balance/check','payees','transactions','transfer','topup','topup/initialize','topup/execute',
 'flag','flags','admin','admin/flag','reward','rewards','promo','referral','voucher','feedback','review','support',
 'account','accounts','users','user','me','settings','statement','statements','notifications','messages','inbox',
 'kyc','compliance','audit','limits','features','config','debug','whoami','session','cards','beneficiaries','bills',
 'rewards/claim','reward/claim','claim','bonus','cashback','loan','interest','treasury','ledger']
for p in paths:
    g = vb.get(p)
    st = g.get('_status') if isinstance(g, dict) else '?'
    if st not in (404,):
        s = json.dumps(g)
        print(f'GET {p:24} -> {st}  {s[:160]}')

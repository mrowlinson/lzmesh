import subprocess, random, sys, os, json
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from hufx import extract
import battery as B
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
os.makedirs(C, exist_ok=True)
FN = C + '/_in.bin'

def enc_oracle(data):
    r = subprocess.run([P + '/oracle_probe', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    return r.stdout

def enc_port(data):
    r = subprocess.run([P + '/port_cli', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    return r.stdout

def dump(tag, data):
    ob = enc_oracle(data)
    pb = enc_port(data)
    if not ob or ob[0] != 0x01 or not pb or pb[0] != 0x01:
        return None
    e = extract(ob)
    if 'err' in e:
        return None
    open(FN, 'wb').write(data)
    r = subprocess.run([P + '/probe-r4/probe_qx', FN], capture_output=True,
                       text=True, timeout=120)
    open(C + '/%s.qx' % tag, 'w').write(r.stdout)
    open(C + '/%s.bin' % tag, 'wb').write(data)
    info = {'tag': tag, 'n': len(data), 'oblen': len(ob), 'pblen': len(pb),
            'ident': ob == pb,
            'olens': {str(s): l for s, l in enumerate(e['lens']) if l},
            'omlens': {str(s): l for s, l in enumerate(e['mlens']) if l}}
    open(C + '/%s.json' % tag, 'w').write(json.dumps(info))
    return info

# crafted corpus (R4 60 + m30-E + analogs)
random.seed(99)
cfgs = []
for t in range(60):
    n = random.choice([60, 100, 150, 250, 400, 700, 1200])
    k = random.choice([3, 4, 5, 6, 8, 10, 14, 20])
    alpha = random.sample(range(256), k)
    cfgs.append((n, k, alpha))
cells = [('m30-E', b'A' * 300 + b'B' * 12 + b'XYZ')]
for t in range(60):
    n, k, alpha = cfgs[t]
    r = random.Random(5000 + t)
    w = [r.random() ** 2 for _ in range(k)]
    tot = sum(w); w = [x / tot for x in w]
    cells.append(('t%d' % t, bytes(r.choices(alpha, weights=w, k=n))))
kept = 0
for tag, data in cells:
    i = dump('c-' + tag, data)
    if i is not None:
        kept += 1
print('crafted kept:', kept)
# battery-exact A4 candidates: seeds 0..11, e00-size<=16393, A4 patterns
nbat = 0
for seed in range(12):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if len(data) > 16393 or len(data) < 4:
            continue
        pat = iid.rsplit('-', 1)[1]
        if pat not in ('textlike', 'sparse', 'alphabet', 'period'):
            continue
        ob = enc_oracle(data)
        pb = enc_port(data)
        if not ob or ob[0] != 0x01 or not pb or pb[0] != 0x01:
            continue
        if ob == pb:
            continue
        i = dump('b-%s' % iid, data)
        if i is not None:
            nbat += 1
            if nbat >= 60:
                break
    if nbat >= 60:
        break
print('battery kept:', nbat)

import subprocess, json, glob, re, sys, os
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from hufx import extract
import battery as B
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
R = P + '/results'
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache2'
os.makedirs(C, exist_ok=True)

def failset(tag):
    s = set()
    for f in sorted(glob.glob(R + '/encbatt-%s/shard*/findings.jsonl' % tag)):
        for line in open(f):
            d = json.loads(line)
            s.add((d.get('selector'), d.get('input')))
    return s

r5 = failset('r5')
r6 = failset('r6')
fixed = sorted(r5 - r6)
reg = sorted(r6 - r5)
print('fixed=%d reg=%d' % (len(fixed), len(reg)))

def get_input(iid):
    m = re.match(r's(\d+)-n(\d+)-(\w+)', iid)
    if not m:
        return None
    seed = int(m.group(1))
    for i, d in B.corpus_for_seed(seed, 'full'):
        if i == iid:
            return d
    return None

def enc(exe, sel, data):
    r = subprocess.run([P + '/' + exe, 'enc', sel], input=data,
                       capture_output=True, timeout=120)
    return r.stdout

n = 0
for sel, iid in fixed + reg:
    if sel != '0xe00':
        continue
    data = get_input(iid)
    if data is None or len(data) > 16393 or len(data) < 4:
        continue
    ob = enc('oracle_probe', 'e00', data)
    pb = enc('port_cli', 'e00', data)
    if not ob or ob[0] != 0x01 or not pb or pb[0] != 0x01:
        continue
    e = extract(ob)
    if 'err' in e:
        continue
    tag = ('f-' if (sel, iid) in fixed else 'r-') + iid
    open(C + '/_in.bin', 'wb').write(data)
    r = subprocess.run([P + '/probe-r4/probe_qx', C + '/_in.bin'],
                       capture_output=True, text=True, timeout=120)
    open(C + '/%s.qx' % tag, 'w').write(r.stdout)
    open(C + '/%s.bin' % tag, 'wb').write(data)
    info = {'tag': tag, 'n': len(data), 'oblen': len(ob), 'pblen': len(pb),
            'ident': ob == pb,
            'olens': {str(s): l for s, l in enumerate(e['lens']) if l},
            'omlens': {str(s): l for s, l in enumerate(e['mlens']) if l}}
    open(C + '/%s.json' % tag, 'w').write(json.dumps(info))
    n += 1
    if n % 20 == 0:
        print('dumped', n)
print('total dumped', n)

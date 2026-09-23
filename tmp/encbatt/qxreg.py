import subprocess, json, sys, re
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from hufx import extract
import battery as B
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'

def get_input(iid):
    m = re.match(r's(\d+)-n(\d+)-(\w+)', iid)
    seed = int(m.group(1))
    for i, d in B.corpus_for_seed(seed, 'full'):
        if i == iid:
            return d
    return None

def enc(exe, sel, data):
    r = subprocess.run([P + '/' + exe, 'enc', sel], input=data,
                       capture_output=True, timeout=120)
    return r.stdout

for iid_sel in sys.argv[1:]:
    sel, iid = iid_sel.split(':', 1)
    data = get_input(iid)
    if data is None or len(data) > 16393:
        print(iid, 'SKIP-multi/absent', len(data) if data else 0)
        continue
    ob = enc('oracle_probe', 'e00', data)
    pb = enc('port_cli', 'e00', data)
    if not ob or ob[0] != 0x01 or not pb or pb[0] != 0x01:
        print(iid, 'NONCOMP', len(ob) if ob else 0, len(pb) if pb else 0)
        continue
    eo = extract(ob)
    ep = extract(pb)
    if 'err' in eo or 'err' in ep:
        print(iid, 'XERR'); continue
    ol = {s: l for s, l in enumerate(eo['lens']) if l}
    pl = {s: l for s, l in enumerate(ep['lens']) if l}
    oml = {s: l for s, l in enumerate(eo['mlens']) if l}
    pml = {s: l for s, l in enumerate(ep['mlens']) if l}
    print('%s ob=%d pb=%d sym_match=%s meta_match=%s omax=%d pmax=%d' % (
        iid, len(ob), len(pb), ol == pl, oml == pml,
        max(ol.values()), max(pl.values())))
    if ol != pl:
        diff = [(s, ol.get(s), pl.get(s)) for s in sorted(set(ol) | set(pl)) if ol.get(s) != pl.get(s)]
        print('  symdiff(n=%d): %s' % (len(diff), diff[:12]))
    if oml != pml:
        print('  oml=%s pml=%s' % (sorted(oml.items()), sorted(pml.items())))

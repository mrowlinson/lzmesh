#!/usr/bin/env python3
"""R10 force5: normal vs force-qm5 port lens on 42 gap2 singles."""
import pickle, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
import battery as B
PR = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/'
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'

singles = pickle.load(open(W + 'gap2singles.pkl', 'rb'))
want = set(t for t, *_ in singles)
inp = {}
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if iid in want:
            inp[iid] = data
print(f'inputs={len(inp)}/{len(singles)}')

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

for tag, bs, up, olen, plen in singles:
    data = inp[tag]
    pn = run(PR + 'port_cli', data)  # NOTE: port_cli currently = force5 build!
    pf = run(W + 'port_force5', data)
    print(f'{"UP" if up else "DN"} {tag} bs={bs} oracle={olen} port4={plen} force5={len(pf)} d={len(pf)-plen} byteq_oracle={pf == run(PR + "oracle_probe", data)}')

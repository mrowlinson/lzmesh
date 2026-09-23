#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
from search3 import trial
# D8 mixed Ls
for Ls in [[8,12,12,12],[6,12,12,12],[8,12,12,16],[12,12,12,12]]:
    for pre in [b"", b"\x9a"]:
        r=trial(8,[8,20,24,32],4,100,Ls,0x99,pre)
        if "toks" not in r: print(f"Ls={Ls} pre={len(pre)} {r}"); continue
        print(f"Ls={Ls} pre={len(pre)} toks={' '.join(f'{x:02x}' for x in r['toks'])} dists={r['dists']} setup_ok={r['setup_ok']} test={r['test_tok']} {r['kind']} D={r['testD']} rb={r['rb']} slot={r['slot']}")
    print()
# also try different orders with D8 oldest but different companions
for order in [[8,28,24,32],[8,20,28,32],[8,32,24,20]]:
    r=trial(8,order,4,100,[8,12,12,12],0x99,b"")
    if "toks" not in r: print(f"order={order} {r}"); continue
    print(f"order={order} toks={' '.join(f'{x:02x}' for x in r['toks'])} dists={r['dists']} setup_ok={r['setup_ok']} test={r['test_tok']} {r['kind']} D={r['testD']} rb={r['rb']} slot={r['slot']}")

"""audit_spot — R walk + U4 match spot-check."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C
# R walks
for P,S in [(2000,41),(2000,47),(1994,47)]:
    buf = C.base_input(P,S)
    r = C.encode(buf, 0xE05, tag="audit")
    v = C.verdict(r["enc"])
    blks, ok, err = C.walk(r["lz"])
    print(f"P{P} S{S} v={v} enc={r['enc']} walk_ok={ok} nblk={len(blks)} tags={[b['tag'] for b in blks]} ds={[b.get('ds') for b in blks]} match={r['match']}")
# U4 match spot: T3, R, T2
for P,S in [(1994,47),(1982,47),(2000,47),(1978,43),(2006,51)]:
    buf = C.base_input(P,S)
    for algo in (0xE05, 0xE01):
        r = C.encode(buf, algo, tag="audit")
        v = C.verdict(r["enc"])
        blks, ok, err = C.walk(r["lz"])
        print(f"P{P} S{S} 0x{algo:X} v={v} enc={r['enc']} walk={ok}/{len(blks)} match={r['match']} sha8={r['sha8']}")

#!/usr/bin/env python3
# u34 cert diagnosis: which u35 cert leg fails on h2/j3 (mirror of the
# two static legs in lzmesh_enc.c: no_triple O(n^2) + no_rep_take).
import sys

U34 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34"


def diag(nm):
    s = open(f"{U34}/vec_{nm}.bin", "rb").read()
    n = len(s)
    # leg1: repeated triple anywhere
    seen = {}
    trips = []
    for i in range(n - 2):
        t = s[i:i + 3]
        if t in seen:
            trips.append((seen[t], i, t.hex()))
        else:
            seen[t] = i
    # leg2: 3-run heads (s[p-1]==s[p]==s[p+1]) at P<=257
    runs = [p for p in range(1, n - 1)
            if s[p - 1] == s[p] == s[p + 1]]
    early = [p for p in runs if p <= 257]
    print(f"{nm}: n={n} triples={len(trips)} "
          f"{trips[:6] if trips else ''}")
    print(f"  3-runs={len(runs)} early(P<=257)={len(early)} "
          f"{early[:10] if early else ''} {runs[:10] if runs else ''}")
    # max exact-match length anywhere (ml ceiling hint)
    print(f"  cert-mirror: leg1-triple={'FAIL' if trips else 'pass'} "
          f"leg2-reptake={'FAIL' if early else 'pass'}")


for a in sys.argv[1:]:
    diag(a)

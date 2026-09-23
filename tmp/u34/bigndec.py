#!/usr/bin/env python3
# u34 bign validity: decode own large-n emits, compare vs input.
import struct, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34")
from hufdec import decode

U34 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34"
for nm in sys.argv[1:]:
    full = open(f"{U34}/gold_{nm}.bin", "rb").read()
    want_in = open(f"{U34}/vec_{nm}.bin", "rb").read()
    ds, bo, fo = struct.unpack_from("<IHH", full, 1)
    modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", full, fo)
    v = dict(ds=ds, bo=bo, fo=fo, modes=modes, tc=tc, lc=lc, litc=litc,
             dc=dc, out=len(full), n=ds, full=full, mstate="2100",
             ib=full[bo:fo][-1] >> 3, tag=1)
    try:
        r = decode("big", v)  # name not in WANT_LIT -> tc=1 path
    except Exception as e:
        print(f"{nm}: DECODE-FAIL {e}")
        continue
    print(f"{nm}: n={ds} out={len(full)} roundtrip="
          f"{'OK' if r['syms'] == want_in else 'MISMATCH'} "
          f"lanes={r['lanes_len']} totbits={r['tot']} pads0="
          f"{all(p[4] == 0 for p in r['pads'])}")

#!/usr/bin/env python3
"""R13: 3-leg closure on bandext kept-COMP rows (bandext.py runs legs only on
flips; the 40 newly-kept E2b-term COMPs need independent leg proof).
Specs = kept-COMP specs from e2c-bandext.jsonl, runs() A..F convention, e05.
POST=R13 frozen, ORACLE live. Expect: ident 64/64 re-verified, 4 legs 64/64."""
import json, os, subprocess

POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=60):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                           env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")

RUNB = [b"A", b"B", b"C", b"D", b"E", b"F"]
def runs(spec):
    return b"".join(RUNB[i] * k for i, k in enumerate(spec))

rows = [json.loads(l) for l in open(os.path.join(OUT, "e2c-bandext.jsonl"))]
kept = [r for r in rows if r["post"] == "COMP"]
L = []
ok = 0
for r in kept:
    spec = tuple(r["spec"])
    data = runs(spec)
    n = len(data)
    slack = n + 1024
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    ident = (qrc == 0 and orc == 0 and post == oenc)
    drc, dout = run_cli(POST, "dec", "e05", post, slack)
    xrc, xout = run_cli(ORACLE, "dec", "e05", post, slack)
    yrc, yout = run_cli(POST, "dec", "e05", oenc, slack)
    zrc, zout = run_cli(ORACLE, "dec", "e05", oenc, slack)
    legs = {"self": (drc == 0 and dout == data),
            "o_dec_p": (xrc == 0 and xout == data),
            "p_dec_o": (yrc == 0 and yout == data),
            "o_self": (zrc == 0 and zout == data)}
    allok = ident and all(legs.values())
    ok += allok
    if not allok:
        L.append(f"BAD spec={spec} ident={ident} legs={legs}")
L.append(f"KEPTLEGS n={len(kept)} allok={ok}/{len(kept)} (ident + self + o_dec_p + p_dec_o + o_self)")
open(os.path.join(OUT, "KEPTLEGS.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))

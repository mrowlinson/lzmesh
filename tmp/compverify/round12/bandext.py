#!/usr/bin/env python3
"""R11 E2c band-extension: n33..37 rlast<10 flips (beyond 2132-sweep range).
PRE=R10, POST=R11, ORACLE live. Expect: every pre-COMP rlast<10 cell flips
to RAW ident with oracle; kept COMPs rlast>=10."""
import json, os, subprocess
PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round10/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round12/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))
def run_cli(cli, op, sel, data, dec_size=None, timeout=60):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True, env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")
def tag_of(enc, rc):
    if rc != 0:
        return f"exit-{rc}"
    if not enc:
        return "EMPTY"
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(enc[0], f"TAG-{enc[0]:02x}")
RUNB = [b"A", b"B", b"C", b"D", b"E", b"F"]
def runs(spec):
    return b"".join(RUNB[i] * k for i, k in enumerate(spec))
specs = []
for a in range(21, 29):
    for b in range(3, 13):
        specs.append((a, b))
for a in (12, 15, 18, 20):
    for b in (3, 6, 10):
        for c in (3, 6, 9):
            specs.append((a, b, c))
rows = []
for spec in specs:
    data = runs(spec)
    n = len(data)
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    pre_t, post_t, o_t = tag_of(pre, prc), tag_of(post, qrc), tag_of(oenc, orc)
    flip = (pre_t != post_t)
    ident = (qrc == 0 and orc == 0 and post == oenc)
    r = {"spec": spec, "n": n, "rlast": spec[-1], "pre": pre_t, "post": post_t,
         "ora": o_t, "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1, "flip": flip, "ident": ident}
    if flip or not ident:
        slack = n + 1024
        drc, dout = run_cli(POST, "dec", "e05", post, slack)
        xrc, xout = run_cli(ORACLE, "dec", "e05", post, slack)
        yrc, yout = run_cli(POST, "dec", "e05", oenc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    rows.append(r)
with open(os.path.join(OUT, "e2c-bandext.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
def cnt(pred):
    return sum(1 for r in rows if pred(r))
flips = [r for r in rows if r["flip"]]
kept = [r for r in rows if r["post"] == "COMP"]
L = []
L.append(f"EXT cells={len(rows)} preCOMP={cnt(lambda r: r['pre'] == 'COMP')} flips={len(flips)}")
if flips:
    L.append(f"FLIP nmin={min(r['n'] for r in flips)} nmax={max(r['n'] for r in flips)} "
             f"rlastmax={max(r['rlast'] for r in flips)} oraRAW={cnt(lambda r: r['flip'] and r['ora'] == 'RAW')}/{len(flips)} "
             f"ident={cnt(lambda r: r['flip'] and r['ident'])}/{len(flips)} "
             f"legs={cnt(lambda r: r['flip'] and r.get('self') == 'PASS' and r.get('o_dec_p') == 'PASS' and r.get('p_dec_o') == 'PASS')}/{len(flips)}")
if kept:
    L.append(f"KEPT n={len(kept)} minrlast={min(r['rlast'] for r in kept)} badkept={cnt(lambda r: r['post'] == 'COMP' and r['rlast'] < 10)} ident={cnt(lambda r: r['post'] == 'COMP' and r['ident'])}/{len(kept)}")
for r in flips:
    if not (r["rlast"] < 10 and r["ora"] == "RAW" and r["ident"]):
        L.append(f"ODDFLIP spec={r['spec']} n={r['n']} post={r['post']}/{r['plen']} ora={r['ora']}/{r['olen']} ident={r['ident']}")
for r in kept:
    if r["rlast"] < 10 or not r["ident"]:
        L.append(f"ODDKEPT spec={r['spec']} n={r['n']} rlast={r['rlast']} post={r['post']}/{r['plen']} ora={r['ora']}/{r['olen']} ident={r['ident']}")
open(os.path.join(OUT, "E2C-BANDEXT.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))

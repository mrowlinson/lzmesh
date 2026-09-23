#!/usr/bin/env python3
"""R13 follow-up: u28-style 2-run R-sweep (32,R) R=3..9 e05. Black-box stdio only.
Direct check of GAPLOG-u28 Task-3 claim (litc=1+R, term len R-3, COMP all 7).
PRE=R12 frozen, POST=R13 frozen, ORACLE live. Expect: post COMP all 7,
ident vs oracle measured, 3 legs + o_self pass all."""
import json, os, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round12/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round13/bin-freeze/port_cli"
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

def tag_of(enc, rc):
    if rc != 0:
        return f"exit-{rc}"
    if not enc:
        return "EMPTY"
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(enc[0], f"TAG-{enc[0]:02x}")

def legs(sel, data, penc, oenc):
    slack = len(data) + 1024
    d = {}
    drc, dout = run_cli(POST, "dec", sel, penc, slack)
    d["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
    xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
    d["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
    yrc, yout = run_cli(POST, "dec", sel, oenc, slack)
    d["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    zrc, zout = run_cli(ORACLE, "dec", sel, oenc, slack)
    d["o_self"] = "PASS" if (zrc == 0 and zout == data) else f"exit-{zrc}"
    return d

rows = []
for R in range(3, 10):
    data = b"A" * 32 + b"B" * R
    n = len(data)
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    r = {"id": f"r2-R{R}", "sel": "e05", "n": n, "R": R,
         "pre_tag": tag_of(pre, prc), "ptag": tag_of(post, qrc),
         "otag": tag_of(oenc, orc),
         "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "flip": (tag_of(pre, prc) != tag_of(post, qrc)),
         "ident": (qrc == 0 and orc == 0 and post == oenc)}
    r.update(legs("e05", data, post, oenc))
    rows.append(r)

with open(os.path.join(OUT, "rsw2.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = [f"R2 {r['id']} n={r['n']} pre={r['pre_tag']} post={r['ptag']}/{r['plen']} "
     f"ora={r['otag']}/{r['olen']} flip={r['flip']} ident={r['ident']} "
     f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} o_self={r['o_self']}"
     for r in rows]
L.append(f"R2 comp={sum(1 for r in rows if r['ptag'] == 'COMP')}/7 "
         f"ident={sum(1 for r in rows if r['ident'])}/7 "
         f"legs3={sum(1 for r in rows if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/7")
open(os.path.join(OUT, "RSW2.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))

#!/usr/bin/env python3
"""R5 black-box probe: M22 snapshot vs oracle, small matrix (CLI only)."""
import os, subprocess, hashlib, glob
R5 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/round5"
ORA = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/oracle_probe"
_CAND = sorted(glob.glob(R5 + "/bin-port-r5-*"))
assert len(_CAND) == 1, _CAND
PORT = _CAND[0]

def run(cli, op, sel, data, dec_size=0):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run([cli, op, format(sel, "x")], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash%d" % p.returncode, p.stderr[:80])

def sha(b): return hashlib.sha256(b).hexdigest()[:12]

def text1000():
    words = [b"the ", b"quick ", b"brown ", b"fox ", b"jumps ", b"over ",
             b"lazy ", b"dog. ", b"lorem ", b"ipsum "]
    out = b""
    i = 0
    while len(out) < 1000:
        out += words[i % len(words)]; i += 1
    return out[:1000]

import random
rnd = random.Random(42)
inputs = {
    "empty": b"",
    "A1": b"A",
    "r21": b"A" * 21,
    "r22": b"A" * 22,
    "run4k": b"\x7b" * 4096,
    "period100": bytes(range(100)) * 10,
    "text1000": text1000(),
    "rand1k": bytes(rnd.randrange(256) for _ in range(1000)),
    "zeros1k": b"\x00" * 1000,
}
print("PORT:", PORT)
for name, data in inputs.items():
    for sel in (0xe00, 0xe01, 0xe05, 0xe09):
        lv = format(sel, "x")
        ost, ob = run(ORA, "enc", sel, data)
        pst, pb = run(PORT, "enc", sel, data)
        enc = "IDENT" if (ost, ob) == (pst, pb) else \
            ("st(%s/%s)" % (ost, pst) if ost != pst or ost != "ok"
             else "DIFF o%d/%s p%d/%s" % (len(ob), sha(ob), len(pb), sha(pb)))
        da = db = "-"
        if ost == "ok":
            st1, b1 = run(PORT, "dec", sel, ob, len(data))
            da = "ok+" if st1 == "ok" and b1 == data else \
                 ("WRONG%d" % len(b1) if st1 == "ok" else st1)
        if pst == "ok":
            st2, b2 = run(ORA, "dec", sel, pb, len(data))
            db = "ok+" if st2 == "ok" and b2 == data else \
                 ("WRONG%d" % len(b2) if st2 == "ok" else st2)
        otag = ob[:1].hex() if ost == "ok" and ob else "."
        ptag = pb[:1].hex() if pst == "ok" and pb else "."
        print("%-8s %s enc=%-28s decA=%-8s orcOnP=%-8s tags=%s/%s" %
              (name, lv, enc, da, db, otag, ptag))

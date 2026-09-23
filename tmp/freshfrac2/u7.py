#!/usr/bin/env python3
"""u7.py — U7: short match vs block boundary. Iterative plant-align:
plant L-match (d=100) straddling blk0 end; encode; measure (ds0, spans);
replant at new boundary. Verdict: SPLIT/MOVED/COVERED + token bytes."""
import subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from ff2full import replay_full
from ff2parse import walk
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u7_raw.log", "w")

def base(n, seed=7):
    import random
    r = random.Random(seed)
    words = [b'the ', b'quick ', b'brown ', b'fox ', b'jumps ', b'over ',
             b'lazy ', b'dog. ', b'0123456789 ', b'abcdefghij ']
    b = bytearray()
    while len(b) < n: b += r.choice(words)
    return bytes(b[:n])

def enc(dt):
    open(f"{D}/u7b.bin", "wb").write(dt)
    subprocess.run([ENC, "enc", "0xE05", f"{D}/u7b.bin", f"{D}/u7b.enc"],
                   capture_output=True)
    return open(f"{D}/u7b.enc", "rb").read()

def boundary0(e):
    blocks, _ = walk(e)
    for b in blocks:
        if b.get("tag") == 1: return b["ds"]
        if b.get("tag") == 0: return b["ds"]
    return None

def spans_around(e, pos, lo=3):
    out, info = replay_full(e)
    res = []
    for x in info:
        if x[0] == "raw":
            res.append(("raw",)); continue
        _, toks, _ = x
        for t in toks:
            if "ti" not in t: continue
            a, z = t["out_lit0"], t.get("out_end", t["out_m0"] + t["match_len"])
            if a < pos + lo and z > pos - lo:
                res.append((t["ti"], t["tok"], 'n' if t["new"] else 'r' + str(t["rep"]),
                            t["dist"], a, t["out_m0"], t["match_len"]))
    return res

print("L round ds0 plant verdict tokens", flush=True)
for L in [3, 5, 8, 20]:
    N = 60000
    bb = base(N)
    e0 = enc(bb)
    ds0 = boundary0(e0)
    line0 = f"{L} ctrl ds0={ds0}"
    print(line0, flush=True); LOG.write(line0 + "\n")
    plant = ds0 - 2  # match [plant, plant+L) straddles ds0
    for rnd in range(6):
        dt = bytearray(base(N))
        for i in range(L): dt[plant + i] = dt[plant - 100 + i]
        # exactness: byte after differs (else extends)
        if dt[plant + L] == dt[plant - 100 + L]:
            dt[plant + L] ^= 0x01
        e = enc(bytes(dt))
        out, _ = replay_full(e)
        assert out == bytes(dt), (L, rnd)
        ds1 = boundary0(e)
        sp = spans_around(e, plant, max(3, L))
        if ds1 <= plant: v = "MOVED-BEFORE(match in blk1+)"
        elif ds1 >= plant + L: v = "MOVED-AFTER(match in blk0)"
        else: v = "SPLIT?!"
        line = f"{L} r{rnd} ds0={ds1} plant=[{plant},{plant+L}) {v}"
        print(line, flush=True); LOG.write(line + "\n")
        for t in sp:
            tl = f"    tok{t[0]}={t[1]}/{t[2]}/d{t[3]}/lit0={t[4]}/m{t[5]}+{t[6]}"
            print(tl, flush=True); LOG.write(tl + "\n")
        if v == "SPLIT?!": break
        plant = ds1 - 2
LOG.close()

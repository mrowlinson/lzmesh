#!/usr/bin/env python3
"""batch4: e00 seeds+bisect; A40 dense transitions; A38/39 possweeps; level split; determinism."""
import os, random, re, subprocess, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw_enc")
OUT = os.path.join(HERE, "logs4")
os.makedirs(OUT, exist_ok=True)
TOTAL = 8192
SEED = 0xC0FFEE

def rand_sea(n, seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

def place(sea, pos, isl):
    b = bytearray(sea); b[pos:pos+len(isl)] = isl; return bytes(b)

def run_cell(name, data, sel="e05"):
    inp = os.path.join(OUT, name + ".bin"); outp = os.path.join(OUT, name + ".lz")
    open(inp, "wb").write(data)
    p = subprocess.run([ENC, sel, inp, outp], capture_output=True, text=True, timeout=120)
    open(os.path.join(OUT, name + ".log"), "w").write(p.stdout + p.stderr)
    m_enc = re.search(r"in=(\d+) enc=(\d+)", p.stdout)
    m_dec = re.search(r"dec=(\d+) match=(\d)", p.stdout)
    m_walk = re.search(r"tags=(\S+) sum_ds=(\d+).*exact=(\d)", p.stdout)
    foot = re.search(r"footer flags=(0x[0-9a-f]+) tok=(\d+) len=(\d+) lit=(\d+) dist=(\d+)", p.stdout)
    enc = m_enc.group(2) if m_enc else "?"
    tags = m_walk.group(1) if m_walk else "?"
    verdict = {"RE": "RAW", "CE": "COMP"}.get(tags, "MIX:" + tags)
    fstr = ("%s t%s l%s L%s d%s" % foot.groups()) if foot else "-"
    sha = hashlib.sha256(open(outp, 'rb').read()).hexdigest()[:16] if enc != "0" else "-"
    return {"name": name, "sel": sel, "enc": enc, "tags": tags, "verdict": verdict,
            "match": m_dec.group(2) if m_dec else "?", "footer": fstr, "sha": sha}

rows = []
def emit(r, extra=""):
    rows.append(r)
    print("%-24s sel=%s enc=%s tags=%s verdict=%s match=%s %s | %s sha=%s" % (
        r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["match"], r["footer"], extra, r["sha"]), flush=True)

sea = rand_sea(TOTAL, SEED)
isl300 = b"A" * 300

print("== e00 300B seed sweep pos2000 ==")
for s in [1, 2, 3, 0xBEEF, 0x1234, SEED]:
    sd = rand_sea(TOTAL, s)
    emit(run_cell("t4_e00seed_%x" % s, place(sd, 2000, isl300), "e00"), "seed=%x" % s)

print("== e00 A-size bisect 251..300 pos2000 ==")
for sz in [251, 260, 270, 280, 290, 295, 300]:
    emit(run_cell("t4_e00bis_%03d" % sz, place(sea, 2000, b"A" * sz), "e00"), "sz=%d" % sz)

print("== e05 A40 dense (2000,2500) ==")
for pos in [2050, 2100, 2150, 2200, 2250, 2300, 2350, 2400, 2450]:
    emit(run_cell("t4_d1_%04d" % pos, place(sea, pos, b"A" * 40), "e05"), "pos=%d" % pos)
print("== e05 A40 dense (4000,5000) ==")
for pos in [4100, 4200, 4300, 4400, 4500, 4600, 4700, 4800, 4900]:
    emit(run_cell("t4_d2_%04d" % pos, place(sea, pos, b"A" * 40), "e05"), "pos=%d" % pos)
print("== e05 A40 dense (5000,6000) ==")
for pos in [5100, 5200, 5300, 5400, 5500, 5600, 5700, 5800, 5900]:
    emit(run_cell("t4_d3_%04d" % pos, place(sea, pos, b"A" * 40), "e05"), "pos=%d" % pos)

print("== e05 A38/A39 standard possweep ==")
for sz in [38, 39]:
    for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
        emit(run_cell("t4_a%d_%04d" % (sz, pos), place(sea, pos, b"A" * sz), "e05"), "sz=%d pos=%d" % (sz, pos))

print("== level split A40-pos2000 (e05 COMP 8192) ==")
d40 = place(sea, 2000, b"A" * 40)
for sel in ["e00", "e01", "e05", "e09"]:
    emit(run_cell("t4_lvl_%s" % sel, d40, sel), "A40@2000")

print("== determinism: re-encode A40@2000 e05 twice ==")
for i in [1, 2]:
    emit(run_cell("t4_determ_%d" % i, d40, "e05"), "rerun%d" % i)

with open(os.path.join(OUT, "MATRIX4.tsv"), "w") as f:
    f.write("name\tsel\tenc\ttags\tverdict\tmatch\tfooter\tsha\n")
    for r in rows:
        f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["match"], r["footer"], r["sha"]))
print("wrote MATRIX4.tsv %d rows" % len(rows))

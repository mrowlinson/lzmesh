#!/usr/bin/env python3
"""batch3: e00 TEXT/size; planted-match island; threshold-size pos sensitivity; exact bisect."""
import os, random, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw_enc")
OUT = os.path.join(HERE, "logs3")
os.makedirs(OUT, exist_ok=True)
TOTAL = 8192
SEED = 0xC0FFEE

def rand_sea(n, seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

TEXT = (b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. "
        b"How vexingly quick daft zebras jump! Sphinx of black quartz, judge my vow. ")
TEXT300 = (TEXT * 5)[:300]

def place(sea, pos, isl):
    b = bytearray(sea); b[pos:pos+len(isl)] = isl; return bytes(b)

def run_cell(name, data, sel="e05"):
    inp = os.path.join(OUT, name + ".bin"); outp = os.path.join(OUT, name + ".lz")
    open(inp, "wb").write(data)
    p = subprocess.run([ENC, sel, inp, outp], capture_output=True, text=True, timeout=120)
    open(os.path.join(OUT, name + ".log"), "w").write(p.stdout + p.stderr)
    m_enc = re.search(r"in=(\d+) enc=(\d+)", p.stdout)
    m_walk = re.search(r"tags=(\S+) sum_ds=(\d+).*exact=(\d)", p.stdout)
    m_blk = re.search(r"blk0 off=0 tag=(\S+) (?:raw ds=(\d+) blen=(\d+)|comp ds=(\d+) bo=(\d+) fo=(\d+) blen=(\d+))", p.stdout)
    foot = re.search(r"footer flags=(0x[0-9a-f]+) tok=(\d+) len=(\d+) lit=(\d+) dist=(\d+)", p.stdout)
    enc = m_enc.group(2) if m_enc else "?"
    tags = m_walk.group(1) if m_walk else "?"
    verdict = {"RE": "RAW", "CE": "COMP"}.get(tags, "MIX:" + tags)
    det = m_blk.group(0) if m_blk else "?"
    fstr = ("%s t%s l%s L%s d%s" % foot.groups()) if foot else "-"
    return {"name": name, "sel": sel, "enc": enc, "tags": tags, "verdict": verdict,
            "det": det, "footer": fstr}

rows = []
def emit(r, extra=""):
    rows.append(r)
    print("%-24s sel=%s enc=%s tags=%s verdict=%s %s | %s" % (
        r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["footer"], extra), flush=True)

sea = rand_sea(TOTAL, SEED)

print("== e00 TEXT300 possweep ==")
for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
    emit(run_cell("t3_e00txt_%04d" % pos, place(sea, pos, TEXT300), "e00"), "pos=%d" % pos)

print("== e00 A-size scan pos2000 ==")
for sz in [100, 150, 200, 250, 300]:
    emit(run_cell("t3_e00sz_%03d" % sz, place(sea, 2000, b"A" * sz), "e00"), "sz=%d" % sz)

print("== e05 planted-match island (R280+P20, P planted at sea[100:120]) ==")
P = bytes(random.Random(99).getrandbits(8) for _ in range(20))
R280 = bytes(random.Random(77).getrandbits(8) for _ in range(280))
seaP = place(sea, 100, P)
islM = R280 + P  # identical 300B island every cell; match distance = pos-100
for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
    if pos < 120:  # overlaps plant; shift plant-free variant: still run, note overlap
        pass
    emit(run_cell("t3_match_%04d" % pos, place(seaP, pos, islM), "e05"), "pos=%d dist~%d" % (pos, pos - 100))

print("== e05 A40 threshold pos sweep ==")
for pos in [0, 250, 500, 750, 1000, 1250, 1500, 1750, 2000, 2500, 3000, 4000, 5000, 6000, 7000, 7800]:
    emit(run_cell("t3_a40_%04d" % pos, place(sea, pos, b"A" * 40), "e05"), "pos=%d" % pos)

print("== e05 A-size bisect 31..40 pos2000 ==")
for sz in [31, 32, 33, 34, 35, 36, 37, 38, 39, 40]:
    emit(run_cell("t3_bis_%02d" % sz, place(sea, 2000, b"A" * sz), "e05"), "sz=%d" % sz)

with open(os.path.join(OUT, "MATRIX3.tsv"), "w") as f:
    f.write("name\tsel\tenc\ttags\tverdict\tfooter\tdetail\n")
    for r in rows:
        f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["footer"], r["det"]))
print("wrote MATRIX3.tsv %d rows" % len(rows))

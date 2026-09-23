#!/usr/bin/env python3
"""batch5: e00 exact bisect; threshold flicker; A38/A39 dense; sha-confirm levels; sea@threshold."""
import os, random, re, subprocess, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw_enc")
OUT = os.path.join(HERE, "logs5")
os.makedirs(OUT, exist_ok=True)
TOTAL = 8192
SEED = 0xC0FFEE

def rand_sea(n, seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

TEXT = (b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. "
        b"How vexingly quick daft zebras jump! Sphinx of black quartz, judge my vow. ")
def text_sea(n):
    return (TEXT * ((n // len(TEXT)) + 1))[:n]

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
    raw = open(outp, 'rb').read() if enc != "0" else b""
    sha = hashlib.sha256(raw).hexdigest()[:16] if raw else "-"
    head = raw[:16].hex(' ') if raw else "-"
    return {"name": name, "sel": sel, "enc": enc, "tags": tags, "verdict": verdict,
            "match": m_dec.group(2) if m_dec else "?", "footer": fstr, "sha": sha, "head": head}

rows = []
def emit(r, extra=""):
    rows.append(r)
    print("%-24s sel=%s enc=%s verdict=%s match=%s %s | %s sha=%s" % (
        r["name"], r["sel"], r["enc"], r["verdict"], r["match"], r["footer"], extra, r["sha"]), flush=True)

sea = rand_sea(TOTAL, SEED)

print("== e00 exact bisect 271..279 pos2000 ==")
for sz in [271, 272, 273, 274, 275, 276, 277, 278, 279]:
    emit(run_cell("t5_e00x_%03d" % sz, place(sea, 2000, b"A" * sz), "e00"), "sz=%d" % sz)

print("== e00 threshold-size seed flicker (sz=275) ==")
for s in [1, 2, 3, 0xBEEF, 0x1234, SEED, 42, 777]:
    sd = rand_sea(TOTAL, s)
    emit(run_cell("t5_e00f_%x" % s, place(sd, 2000, b"A" * 275), "e00"), "seed=%x" % s)

print("== e00 A280 standard possweep ==")
for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
    emit(run_cell("t5_e00p_%04d" % pos, place(sea, pos, b"A" * 280), "e00"), "pos=%d" % pos)

print("== A38 dense 1500..2500 step100 ==")
for pos in [1500, 1600, 1700, 1800, 1900, 2000, 2100, 2200, 2300, 2400, 2500]:
    emit(run_cell("t5_a38d_%04d" % pos, place(sea, pos, b"A" * 38), "e05"), "pos=%d" % pos)

print("== A39 dense 2000..3000 step100 ==")
for pos in [2000, 2100, 2200, 2300, 2400, 2500, 2600, 2700, 2800, 2900, 3000]:
    emit(run_cell("t5_a39d_%04d" % pos, place(sea, pos, b"A" * 39), "e05"), "pos=%d" % pos)

print("== (d) sha-confirm 300B@2000 levels ==")
d300 = place(sea, 2000, b"A" * 300)
for sel in ["e00", "e01", "e05", "e09"]:
    r = run_cell("t5_300_%s" % sel, d300, sel)
    emit(r, "300B@2000 head=" + r["head"])

print("== threshold sea effect A40@2000 zeros/text ==")
for nm, s in [("zeros", b"\x00" * TOTAL), ("text", text_sea(TOTAL))]:
    emit(run_cell("t5_sea40_%s" % nm, place(s, 2000, b"A" * 40), "e05"), "sea=" + nm)

print("== block-type byte specimens ==")
for nm in ["t5_300_e05", "t5_300_e00"]:
    r = [x for x in rows if x["name"] == nm][0]
    print("  %s head16: %s" % (nm, r["head"]))
r = run_cell("t5_rawspec", sea, "e05")
emit(r, "pure-random RAW specimen head=" + r["head"])

with open(os.path.join(OUT, "MATRIX5.tsv"), "w") as f:
    f.write("name\tsel\tenc\ttags\tverdict\tmatch\tfooter\tsha\thead16\n")
    for r in rows:
        f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["match"], r["footer"], r["sha"], r["head"]))
print("wrote MATRIX5.tsv %d rows" % len(rows))

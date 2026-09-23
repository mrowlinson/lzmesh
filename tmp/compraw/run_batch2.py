#!/usr/bin/env python3
"""batch2: find marginal regime. e00 possweep; seed sweep; small-size scan; weak islands."""
import os, random, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw_enc")
OUT = os.path.join(HERE, "logs2")
os.makedirs(OUT, exist_ok=True)
TOTAL = 8192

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
    m_walk = re.search(r"tags=(\S+) sum_ds=(\d+).*exact=(\d)", p.stdout)
    foot = re.search(r"footer flags=(0x[0-9a-f]+) tok=(\d+) len=(\d+) lit=(\d+) dist=(\d+)", p.stdout)
    enc = m_enc.group(2) if m_enc else "?"
    tags = m_walk.group(1) if m_walk else "?"
    verdict = {"RE": "RAW", "CE": "COMP"}.get(tags, "MIX:" + tags)
    fstr = ("%s t%s l%s L%s d%s" % foot.groups()) if foot else "-"
    # block detail line
    det = ";".join(re.findall(r"blk\d+ off=\d+ tag=\S+.*", p.stdout))
    return {"name": name, "sel": sel, "enc": enc, "tags": tags, "verdict": verdict,
            "footer": fstr, "det": det}

rows = []
def emit(r, extra=""):
    rows.append(r)
    print("%-22s sel=%s enc=%s tags=%s verdict=%s footer=%s %s" % (
        r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["footer"], extra), flush=True)

SEED = 0xC0FFEE
sea = rand_sea(TOTAL, SEED)
isl300 = b"A" * 300

print("== e00 position sweep (300B A-island) ==")
for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
    emit(run_cell("e00_pos%04d" % pos, place(sea, pos, isl300), "e00"), "pos=%d" % pos)

print("== seed sweep e05 pos2000 300B ==")
for s in [1, 2, 3, 0xBEEF, 0x1234, SEED]:
    sd = rand_sea(TOTAL, s)
    emit(run_cell("seed_%x" % s, place(sd, 2000, isl300), "e05"), "seed=%x" % s)

print("== small-size scan e05 pos2000 A-island ==")
for sz in [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]:
    isl = b"A" * sz if sz else b""
    emit(run_cell("szsmall_%03d" % sz, place(sea, 2000, isl), "e05"), "sz=%d" % sz)

print("== weak islands e05 pos2000 ==")
cands = {
    "AB300": (b"AB" * 150),
    "TEXT300": (TEXT * 5)[:300],
    "ABC300": bytes([65 + (i % 3) for i in range(300)]),
    "COPY300": sea[100:400],          # exact copy of earlier sea window
    "HALF150": b"A" * 150 + bytes(random.Random(7).getrandbits(8) for _ in range(150)),
}
for nm, isl in cands.items():
    emit(run_cell("weak_%s" % nm, place(sea, 2000, isl), "e05"))

with open(os.path.join(OUT, "MATRIX2.tsv"), "w") as f:
    f.write("name\tsel\tenc\ttags\tverdict\tfooter\tdetail\n")
    for r in rows:
        f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (r["name"], r["sel"], r["enc"], r["tags"], r["verdict"], r["footer"], r["det"]))
print("wrote MATRIX2.tsv %d rows" % len(rows))

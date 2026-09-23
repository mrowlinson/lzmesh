#!/usr/bin/env python3
"""compraw grid driver. gen island-in-sea inputs, run dlopen harness, log verdicts.
Usage: python3 run_grid.py [outdir]
Outputs per-cell .log + MATRIX.tsv. Deterministic seeds.
"""
import os, random, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw_enc")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "logs")
os.makedirs(OUT, exist_ok=True)

TOTAL = 8192
SEED = 0xC0FFEE

def rand_sea(n, seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

TEXT = (b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. "
        b"How vexingly quick daft zebras jump! Sphinx of black quartz, judge my vow. ")
def text_sea(n):
    rep = (TEXT * ((n // len(TEXT)) + 1))[:n]
    return rep

def zeros_sea(n):
    return b"\x00" * n

def island_bytes(n, kind="A"):
    if kind == "A":
        return b"A" * n
    if kind == "AB":
        return (b"AB" * ((n // 2) + 1))[:n]
    raise ValueError(kind)

def place(sea: bytes, pos: int, isl: bytes) -> bytes:
    b = bytearray(sea)
    b[pos:pos+len(isl)] = isl
    return bytes(b)

def run_cell(name, data: bytes, sel="e05"):
    inp = os.path.join(OUT, name + ".bin")
    outp = os.path.join(OUT, name + ".lz")
    with open(inp, "wb") as f:
        f.write(data)
    p = subprocess.run([ENC, sel, inp, outp], capture_output=True, text=True, timeout=120)
    log = "$ %s %s %s %s\n%s%s" % (ENC, sel, inp, outp, p.stdout, p.stderr)
    with open(os.path.join(OUT, name + ".log"), "w") as f:
        f.write(log)
    # parse
    m_enc = re.search(r"in=(\d+) enc=(\d+)", p.stdout)
    m_dec = re.search(r"dec=(\d+) match=(\d)", p.stdout)
    m_walk = re.search(r"walk blocks=(\d+) tags=(\S+) sum_ds=(\d+).*exact=(\d)", p.stdout)
    blks = re.findall(r"blk\d+ off=\d+ tag=(\S+)(.*)", p.stdout)
    foot = re.search(r"footer flags=(0x[0-9a-f]+) tok=(\d+) len=(\d+) lit=(\d+) dist=(\d+)", p.stdout)
    row = {
        "name": name, "sel": sel,
        "in": m_enc.group(1) if m_enc else "?",
        "enc": m_enc.group(2) if m_enc else "?",
        "dec": m_dec.group(1) if m_dec else "?",
        "match": m_dec.group(2) if m_dec else "?",
        "tags": m_walk.group(2) if m_walk else "?",
        "exact": m_walk.group(4) if m_walk else "?",
        "blks": ";".join(t + r for t, r in blks),
        "footer": ("%s tok%s len%s lit%s dist%s" % foot.groups()) if foot else "-",
        "verdict": "?",
    }
    tags = row["tags"]
    if tags == "RE":
        row["verdict"] = "RAW"
    elif tags == "CE":
        row["verdict"] = "COMP"
    elif tags != "?":
        row["verdict"] = "MIXED:" + tags
    return row, log

def main():
    rows = []
    sea_r = rand_sea(TOTAL, SEED)
    isl300 = island_bytes(300)

    # (a) position sweep, random sea, 300B, e05
    for pos in [0, 500, 1000, 1500, 2000, 3000, 4000, 6000]:
        data = place(sea_r, pos, isl300)
        r, _ = run_cell("a_pos%04d" % pos, data, "e05")
        r["pos"] = pos; r["size"] = 300; r["sea"] = "rand"
        rows.append(r)
        print("a pos=%d verdict=%s enc=%s tags=%s footer=%s" % (pos, r["verdict"], r["enc"], r["tags"], r["footer"]), flush=True)

    # (b) size sweep at pos2000
    for sz in [100, 200, 300, 500, 1000]:
        data = place(sea_r, 2000, island_bytes(sz))
        r, _ = run_cell("b_sz%04d" % sz, data, "e05")
        r["pos"] = 2000; r["size"] = sz; r["sea"] = "rand"
        rows.append(r)
        print("b sz=%d verdict=%s enc=%s tags=%s footer=%s" % (sz, r["verdict"], r["enc"], r["tags"], r["footer"]), flush=True)

    # (c) sea content: rand/zeros/text at pos2000 300B
    for sea_name, sea in [("rand", sea_r), ("zeros", zeros_sea(TOTAL)), ("text", text_sea(TOTAL))]:
        data = place(sea, 2000, isl300)
        r, _ = run_cell("c_sea_%s" % sea_name, data, "e05")
        r["pos"] = 2000; r["size"] = 300; r["sea"] = sea_name
        rows.append(r)
        print("c sea=%s verdict=%s enc=%s tags=%s footer=%s" % (sea_name, r["verdict"], r["enc"], r["tags"], r["footer"]), flush=True)

    # (d) level effect on pos2000-300B rand cell
    data = place(sea_r, 2000, isl300)
    for sel in ["e00", "e01", "e05", "e09"]:
        r, _ = run_cell("d_sel_%s" % sel, data, sel)
        r["pos"] = 2000; r["size"] = 300; r["sea"] = "rand"
        rows.append(r)
        print("d sel=%s verdict=%s enc=%s tags=%s footer=%s" % (sel, r["verdict"], r["enc"], r["tags"], r["footer"]), flush=True)

    # baselines: pure seas, pure island-position sanity
    for nm, data in [("base_rand", sea_r), ("base_zeros", zeros_sea(TOTAL)), ("base_text", text_sea(TOTAL))]:
        r, _ = run_cell(nm, data, "e05")
        r["pos"] = "-"; r["size"] = 0; r["sea"] = nm
        rows.append(r)
        print("base %s verdict=%s enc=%s tags=%s" % (nm, r["verdict"], r["enc"], r["tags"]), flush=True)

    with open(os.path.join(OUT, "MATRIX.tsv"), "w") as f:
        f.write("name\tpos\tsize\tsea\tsel\tin\tenc\tdec\tmatch\ttags\tverdict\texact\tfooter\n")
        for r in rows:
            f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (
                r["name"], r.get("pos", "?"), r.get("size", "?"), r.get("sea", "?"),
                r["sel"], r["in"], r["enc"], r["dec"], r["match"], r["tags"],
                r["verdict"], r["exact"], r["footer"]))
    print("wrote %s/MATRIX.tsv (%d rows)" % (OUT, len(rows)))

if __name__ == "__main__":
    main()

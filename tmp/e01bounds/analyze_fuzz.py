#!/usr/bin/env python3
"""analyze_fuzz.py — own fuzz analysis: steps + block counts per sweep.
reads enc_fuzz.log + blockdump_fuzz.log (own). writes fuzz_summary.log + prints.
"""
import os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__))

enc = {}
for ln in open(os.path.join(HERE, "enc_fuzz.log")):
    m = re.match(r"(\S+) (e0\d) in=(\d+) enc=(\d+) dec=(\d+) match=(\d+)", ln)
    if m:
        base, tag, n, e, d, ok = m.groups()
        enc[(base, tag)] = (int(n), int(e), int(d), int(ok))

# block counts from blockdump_fuzz.log: === base.tag === ... END pos=X blocks=N sumD=M ; also blk lines
blks = {}
cur = None
comp_raw = {}
for ln in open(os.path.join(HERE, "blockdump_fuzz.log")):
    m = re.match(r"=== (\S+)\.(e0\d) ===", ln)
    if m:
        cur = (m.group(1), m.group(2))
        comp_raw[cur] = []
        continue
    m = re.match(r"blk\d+ (RAW|COMP) pos=\d+ D=(\d+)", ln)
    if m and cur:
        comp_raw[cur].append((m.group(1), int(m.group(2))))
    m = re.match(r"END pos=\d+ blocks=(\d+) sumD=(\d+)", ln)
    if m and cur:
        blks[cur] = (int(m.group(1)), int(m.group(2)))

def sweep(prefix, tag):
    rows = []
    for (base, t), (n, e, d, ok) in sorted(enc.items()):
        if t == tag and base.startswith(prefix):
            b = blks.get((base, t), ("?", "?"))
            cr = comp_raw.get((base, t), [])
            rows.append((n, base, e, ok, b, cr))
    rows.sort()
    return rows

out = open(os.path.join(HERE, "fuzz_summary.log"), "w")

def report(prefix, title):
    for tag in ("e00", "e01"):
        rows = sweep(prefix, tag)
        out.write(f"## {title} {tag} ({len(rows)} pts)\n")
        print(f"## {title} {tag} ({len(rows)} pts)")
        prev_e, prev_b, prev_k = None, None, None
        for n, base, e, ok, b, cr in rows:
            nb = b[0] if isinstance(b, tuple) else "?"
            kinds = "+".join(k for k, dd in cr)
            crs = "+".join(f"{k}{dd}" for k, dd in cr)
            mark = ""
            if prev_e is not None:
                # flag only: kind change, block-count change, enc drop, or jump (dE>2)
                dE = e - prev_e
                if kinds != prev_k or nb != prev_b or dE < 0 or dE > 2:
                    mark = f"  <-- STEP from n={prev_n} e={prev_e} blk={prev_b} [{prev_k}] dE={e - prev_e}"
            line = f"n={n} e={e} blk={nb} [{crs}] mok={ok}{mark}"
            out.write(line + "\n")
            if mark or n in (rows[0][0], rows[-1][0]):
                print(line)
            prev_e, prev_b, prev_k, prev_n = e, nb, kinds, n
        out.write("\n")

report("J7_fuzz_", "J7 zeros 0..54")
report("J8_fuzz_", "J8 text 68..132")
report("C_fuzz_", "C text 8..43")
report("THR_fuzz_", "THR text 22..210")
report("BR2_", "BR2 binary-rand")
report("Z259_fuzz_", "Z259 zeros 250..270")
report("J3_fuzz_", "J3 text D1pm32")
report("J4_fuzz_", "J4 text 49153pm32")
report("J5_fuzz_", "J5 zeros 49153pm32")
report("J6_fuzz_", "J6 text 111601pm32")
out.close()
print("wrote fuzz_summary.log")

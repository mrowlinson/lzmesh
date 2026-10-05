#!/usr/bin/env python3
"""verify-flex6-fold: every R27 number in port/README.md vs RANKING.md truth.
usage: python3 tmp/r27flex6/verify-flex6-fold.py (from worktree root). exit 0 = all match."""
import re, subprocess, sys

R = subprocess.run(["git", "show", "lanes/r27-r27-matrix:tmp/matrix-r27/RANKING.md"],
                   capture_output=True, text=True).stdout
README = open("port/README.md").read()
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else " :: " + detail))
    if not cond:
        fails.append(name)

# 1. table cells: extract RANKING medians (port/apple) per cell, find "port / apple" in README
cells = {}
for m in re.finditer(r"\| (text|mixed|zeros) L(\d) (enc|dec) \| ([\d.]+) \([^)]*\) \| ([\d.]+) ", R):
    cells[(m.group(1), "L" + m.group(2), m.group(3))] = (m.group(4), m.group(5))
check("ranking-cells-parsed-24", len(cells) == 24, f"got {len(cells)}")
miss = [k for k, (p, a) in cells.items()
        if k[0] != "zeros" and f"{p} / {a}" not in README]
# zeros rows share medians across L1/L5/L9 dec etc; check presence per unique pair
zmiss = [k for k, (p, a) in cells.items()
         if k[0] == "zeros" and f"{p} / {a}" not in README]
check("readme-textmixed-cells-16", not miss, str(miss))
check("readme-zeros-cells-8", not zmiss, str(zmiss))

# 2. standings gaps
for g in ["−62.2%", "−61.3%", "−60.1%", "−59.4%", "−57.7%", "−57.0%",
          "−51.7%", "−46.4%", "−39.2%", "−62.2%"]:
    check(f"standings {g}", g in README)
for stale in ["−62.0%", "−59.9%", "−59.5%", "−56.9%", "−51.4%", "−46.5%", "−39.5%"]:
    check(f"stale-gone {stale}", stale not in README.split("## Clean-room")[0])

# 3. bands + cross-run + n
for s in ["485.44", "392.96–488.28", "823.22–1082.25", "482.63→485.44",
          "R26→R27", "n=64/70", "R12–R27"]:
    check(f"band/meta {s}", s in README)

# 4. PGO uplifts (README uses +x.x; RANKING same)
for u in ["+10.2/+4.8/+3.8", "+4.5/+5.4/+3.8", "+4.5/+9.2/+7.7",
          "+6.0/+10.0/+7.7", "6SEP/18OVER", "18th", "−1.4%", "−2.8%"]:
    check(f"pgo {u}", u in README)
# cross-check uplift values against RANKING std PGO table only (not drop-1)
RPGO = R.split("## PGO adjudication")[1].split("## PGO under extended-warmup")[0]
pgo = {}
for m in re.finditer(r"(text|mixed) L(\d) (enc|dec) \| [\d.]+ \([^)]*\) \| [\d.]+ \([^)]*\) \| ([+-][\d.]+)%", RPGO):
    pgo[(m.group(1), m.group(2), m.group(3))] = m.group(4)
expect = {("text", "1", "enc"): "+10.2", ("text", "5", "enc"): "+4.8",
          ("text", "9", "enc"): "+3.8", ("mixed", "1", "enc"): "+4.5",
          ("mixed", "5", "enc"): "+5.4", ("mixed", "9", "enc"): "+3.8",
          ("text", "1", "dec"): "+4.5", ("text", "5", "dec"): "+9.2",
          ("text", "9", "dec"): "+7.7", ("mixed", "1", "dec"): "+6.0",
          ("mixed", "5", "dec"): "+10.0", ("mixed", "9", "dec"): "+7.7",
          ("text", "0", "enc"): "-1.4", ("mixed", "0", "enc"): "-2.8"}
bad = [k for k, v in expect.items() if pgo.get(k) != v]
check("pgo-uplifts-vs-ranking-14", not bad, str([(k, pgo.get(k)) for k in bad]))

# 5. sources paths + gate loads
for s in ["tmp/matrix-r27/ev/cmp-matrix.txt", "tmp/matrix-r27/pgo/ev/cmp-pgo.txt",
          "matrix 1.01–1.27", "pgoab 1.34–1.37"]:
    check(f"sources {s}", s in README)
check("no-matrix-r26-left", "matrix-r26" not in README)

print(f"\n{len(fails)} FAILURES" if fails else "\nALL GREEN")
sys.exit(1 if fails else 0)

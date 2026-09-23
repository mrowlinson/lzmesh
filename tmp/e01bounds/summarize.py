#!/usr/bin/env python3
"""summarize.py — one-line verdict per outputs/*.bin using blockparse (fixed).
writes verdicts.log. reads only outputs/. no other reads.
"""
import os, glob, subprocess, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")

def walk(path):
    r = subprocess.run([sys.executable, os.path.join(HERE, "blockparse.py"), path],
                       capture_output=True, text=True)
    return r.stdout

files = sorted(glob.glob(os.path.join(OUT, "*.e00.bin")) + glob.glob(os.path.join(OUT, "*.e01.bin")))
# exclude .tmp files
files = [f for f in files if ".tmp" not in f]
out = open(os.path.join(HERE, "verdicts.log"), "w")
for fp in files:
    base = os.path.basename(fp)
    txt = walk(fp)
    # compact: join COMP/RAW/END/footer lines
    lines = []
    for ln in txt.splitlines():
        if ln.startswith("file=") or ln.startswith("blk") or "footer" in ln or ln.startswith("END") or "REJECT" in ln or "bitstream" in ln or "byteregion hex" in ln or "lane lens" in ln:
            lines.append(ln.strip())
    out.write(f"=== {base} ===\n" + "\n".join(lines) + "\n")
    print(f"=== {base} ===")
    for ln in lines:
        print("  " + ln)
out.close()

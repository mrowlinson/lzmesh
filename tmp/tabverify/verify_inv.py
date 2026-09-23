"""Independent re-derive: nm-parse + clamp. Uses sigs.table_sizes."""
import sys
sys.dont_write_bytecode = True
import re

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH/tmp/re/sigscripts")
import sigs

DYLIB = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tables/libcompression-ios270-sim.dylib"
OUTDIR = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tabverify"

# 1. parse own nm dump
nm_text = open(f"{OUTDIR}/nm-270-verify.txt").read()
# data syms: types s S d D b B per 03 s5 (also accept r? no. strictly data)
data_lines = []
for line in nm_text.splitlines():
    p = line.split()
    if len(p) < 3:
        continue
    if p[1] in ("s", "S", "d", "D", "b", "B"):
        data_lines.append(line.strip())
open(f"{OUTDIR}/data-syms-verify.txt", "w").write("\n".join(data_lines) + "\n")
print(f"data_syms={len(data_lines)}")

# type histogram (full nm)
from collections import Counter
c = Counter()
for line in nm_text.splitlines():
    p = line.split()
    if len(p) >= 3:
        c[p[1]] += 1
print("nm_types=" + " ".join(f"{k}:{v}" for k, v in sorted(c.items())))

# 2. naive sizes via sigs.table_sizes
rows = sigs.table_sizes("\n".join(data_lines))
print(f"sigs_rows={len(rows)}")
with open(f"{OUTDIR}/table-inventory-verify-naive.txt", "w") as f:
    for a, size, t, n in rows:
        f.write(f"{a:#012x} {size:9d} {t} {n}\n")

# 3. derive section bounds from otool -l (independent parse)
ot = open(f"{OUTDIR}/otool-l.txt").read()
# parse only inside Section blocks (LC_SEGMENT segname lines must not overwrite)
secs = []
cur = None
for line in ot.splitlines():
    s = line.strip()
    if s == "Section":
        if cur and cur.get("sectname"):
            secs.append(cur)
        cur = {}
        in_sec = True
        continue
    if s.startswith("Load command"):
        if cur and cur.get("sectname"):
            secs.append(cur)
        cur = None
        continue
    if cur is None:
        continue
    if s.startswith("sectname "):
        # new section without explicit Section header guard
        if cur.get("sectname"):
            secs.append(cur)
            cur = {}
        cur["sectname"] = s.split()[1]
    elif s.startswith("segname "):
        cur["segname"] = s.split()[1]
    elif s.startswith("addr "):
        cur["addr"] = int(s.split()[1], 16)
    elif s.startswith("size "):
        cur["size"] = int(s.split()[1], 16)
    elif s.startswith("offset "):
        cur["offset"] = int(s.split()[1])
# last
if cur and cur.get("sectname"):
    secs.append(cur)
for sc in secs:
    print(f"sec {sc.get('segname')}.{sc.get('sectname')} addr={sc.get('addr',0):#x} size={sc.get('size',0)} off={sc.get('offset','?')}")
# build clamp map for the 5 data sections
want = {("__TEXT", "__const"), ("__TEXT", "__cstring"), ("__DATA_CONST", "__const"), ("__DATA", "__data"), ("__DATA", "__common")}
bounds = {}
for sc in secs:
    key = (sc.get("segname"), sc.get("sectname"))
    if key in want:
        bounds[f"{key[0]}.{key[1]}"] = (sc["addr"], sc["size"], sc.get("offset"))

def find_section(addr):
    for name, (base, size, off) in bounds.items():
        if base <= addr < base + size:
            return name, base, size, off
    return None, None, None, None

# 4. clamped inventory (own logic, same rule: min(next_sym, sec_end) - addr)
with open(f"{OUTDIR}/table-inventory-verify-clamped.txt", "w") as f:
    f.write(f"# verify clamped inventory: {len(rows)} symbols\n")
    tot_n = tot_c = 0
    nclamp = 0
    for i, (a, size, t, n) in enumerate(rows):
        naive = size
        sec, base, ssize, off = find_section(a)
        if sec:
            sec_end = base + ssize
            nxt = rows[i+1][0] if i + 1 < len(rows) else sec_end
            clamped = min(nxt, sec_end) - a
        else:
            clamped = naive
            sec = "??OUTSIDE??"
        tot_n += naive
        tot_c += clamped
        flag = ""
        if clamped != naive:
            flag = "  <-- CLAMPED"
            nclamp += 1
        f.write(f"{a:#012x} {naive:9d} {clamped:9d} {t} {sec:<22} {n}{flag}\n")
    f.write(f"# total naive={tot_n} clamped={tot_c} nclamped={nclamp}\n")
    for name, (base, size, off) in sorted(bounds.items()):
        f.write(f"# section {name} base={base:#x} size={size} end={base+size:#x} fileoff={off}\n")
print(f"clamped done nclamp check in file")

# 5. Msh-only
print("--- Msh ---")
for a, size, t, n in rows:
    if "Msh" in n or "msh_" in n:
        sec, base, ssize, off = find_section(a)
        nxt_idx = rows.index((a, size, t, n))
        print(f"{a:#x} naive={size} sec={sec} {n}")

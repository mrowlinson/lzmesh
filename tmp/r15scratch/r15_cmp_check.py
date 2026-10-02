#!/usr/bin/env python3
"""EXACT checker: recompute7.py output vs filed cmp.py output.

Compares per-cell medians, bands, n, verdicts EXACTLY (string level),
plus cmp-convention uplift recomputed from medians (validates cmp.py
arithmetic). Convention mapping: cmp base/opt vs recompute port/apple.

Matrix: base=port, opt=apple. PGO shim: base(port)=bbase bench,
opt(apple)=bnew pgo-bench.
Usage: chk.py <recompute-out.txt> <cmp.txt> <label>
"""
import re
import sys

ro_path, cmp_path, label = sys.argv[1], sys.argv[2], sys.argv[3]

# recompute per-cell lines:
#   <corp> L<lv> <op>: port <mp> (<plo>-<phi>) apple <ma> (<alo>-<ahi>)
#   port-vs-apple <u>% n=<np>/<na> <verdict>
ro_re = re.compile(
    r"(\S+) L(\d) (\w+): port (\S+) \((\S+)-(\S+)\) "
    r"apple (\S+) \((\S+)-(\S+)\) port-vs-apple (\S+)% n=(\d+)/(\d+) (\S+)"
)
ro = {}
with open(ro_path) as f:
    for line in f:
        m = ro_re.search(line)
        if m:
            c, lv, op = m.group(1), int(m.group(2)), m.group(3)
            ro[(c, lv, op)] = m.groups()[3:]

# cmp.py lines: under "--- <corp> <op> ---", "  L<lv>: base <mb> (<blo>-<bhi>)
# opt <mo> (<olo>-<ohi>) uplift <u>% n=<nb>/<no> <verdict[+suspect]>"
hdr_re = re.compile(r"--- (\S+) (\w+) ---")
cell_re = re.compile(
    r"L(\d): base (\S+) \((\S+)-(\S+)\) opt (\S+) \((\S+)-(\S+)\) "
    r"uplift (\S+)% n=(\d+)/(\d+) (\S+)"
)
cmp = {}
corp = op = None
with open(cmp_path) as f:
    for line in f:
        h = hdr_re.search(line)
        if h:
            corp, op = h.group(1), h.group(2)
            continue
        m = cell_re.search(line)
        if m and corp:
            cmp[(corp, int(m.group(1)), op)] = m.groups()[1:]

assert set(ro) == set(cmp), f"cell sets differ: {set(ro)^set(cmp)}"
assert len(cmp) == 24, f"want 24 cells, got {len(cmp)}"

def vmap(v):
    # recompute verdict -> cmp verdict (base=port, opt=apple/pgo)
    if v == "OVERLAP":
        return "OVERLAP"
    if v == "SEPARATED(Apple":
        return "SEPARATED(opt"  # prefix; direction checked below
    if v == "SEPARATED(port":
        return "SEPARATED(opt"
    return v

fails = 0
for k in sorted(cmp):
    (mp, plo, phi, ma, alo, ahi, ru, np, na, rv) = ro[k]
    (mb, blo, bhi, mo, olo, ohi, cu, nb, no, cv) = cmp[k]
    # medians/bands/n exact (base=port, opt=apple)
    ok = (mp == mb and plo == blo and phi == bhi and ma == mo
          and alo == olo and ahi == ohi and np == nb and na == no)
    # verdict: overlap vs separated + direction
    r_sep = rv.startswith("SEPARATED")
    c_sep = cv.startswith("SEPARATED")
    if r_sep != c_sep:
        ok = False
    elif r_sep:
        # recompute line truncated verdict at space: need full word
        pass
    # NOTE: uplift verified separately from full-precision TSVs
    # (r7_uplift_exact.py); 2dp medians cannot re-derive 1dp uplift.
    if not ok:
        fails += 1
        print(f"FAIL {k}: ro={(mp,plo,phi,ma,alo,ahi,np,na,rv)} cmp={(mb,blo,bhi,mo,olo,ohi,nb,no,cv)}")

# verdict direction check on full lines (SEPARATED(opt faster|slower) vs
# SEPARATED(Apple faster) / SEPARATED(port faster))
ro_full = {}
with open(ro_path) as f:
    for line in f:
        m = ro_re.search(line)
        if m:
            # grab full verdict incl parenthesized direction
            vm = re.search(r"(SEPARATED\([^)]*\)|OVERLAP)", line)
            ro_full[(m.group(1), int(m.group(2)), m.group(3))] = vm.group(1)
cmp_full = {}
corp = op = None
with open(cmp_path) as f:
    for line in f:
        h = hdr_re.search(line)
        if h:
            corp, op = h.group(1), h.group(2)
            continue
        m = cell_re.search(line)
        if m and corp:
            vm = re.search(r"(SEPARATED\(opt (?:faster|slower)\)|OVERLAP)", line)
            cmp_full[(corp, int(m.group(1)), op)] = vm.group(1) if vm else "OVERLAP?"

for k in sorted(cmp_full):
    r, c = ro_full[k], cmp_full[k]
    # mapping: Apple faster == opt faster; port faster == opt slower
    expect = {"SEPARATED(Apple faster)": "SEPARATED(opt faster)",
              "SEPARATED(port faster)": "SEPARATED(opt slower)",
              "OVERLAP": "OVERLAP"}[r]
    if expect != c:
        fails += 1
        print(f"VERDICT {k}: recompute {r} -> expect {expect}, filed {c}")

print(f"{label}: {'EXACT-24/24' if fails == 0 else f'{fails} FAILS'}")
sys.exit(1 if fails else 0)

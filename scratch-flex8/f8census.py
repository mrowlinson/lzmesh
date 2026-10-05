#!/usr/bin/env python3
# flex8 own-class -S census (directional-only; class defs documented below).
# ld: ldr/ldp/ldur/ldaxr/ldar (+SIMD ldr q/d/s). st: str/stp/stur/stlur/stxr.
# cbr: b.<cond>/cbz/cbnz/tbz/tbnz. bl: bl/blr (calls). mov: mov/movz/movk/mvn + orr/add(s)-reg?
#   (mov class = data-move-ish: mov/movz/movk/mvn only; documented, own-class.)
import re, sys
LD = re.compile(r'^\s*(ldr|ldp|ldur|ldxr|ldaxr|ldar|ldtr)\b')
ST = re.compile(r'^\s*(str|stp|stur|stlur|stxr|stlxr|sttr)\b')
CBR = re.compile(r'^\s*(b\.(eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le)|cbz|cbnz|tbz|tbnz)\b')
BL = re.compile(r'^\s*bl?r?\b')  # refined below: bl / blr only
MOV = re.compile(r'^\s*(mov|movz|movk|mvn)\b')
SYM = re.compile(r'^(_lzmesh_[\w]+):')
want = sys.argv[2:] if len(sys.argv) > 2 else None
cur, rows = None, {}
for line in open(sys.argv[1]):
    m = SYM.match(line)
    if m:
        cur = m.group(1); rows.setdefault(cur, [0, 0, 0, 0, 0, 0]); continue
    if cur is None or (want and not any(w in cur for w in want)):
        # still need to skip counting but keep scanning for symbols
        if cur is not None and want and not any(w in cur for w in want):
            continue
        if cur is None:
            continue
    r = rows[cur]; r[0] += 1
    if LD.match(line): r[1] += 1
    elif ST.match(line): r[2] += 1
    elif CBR.match(line): r[3] += 1
    elif re.match(r'^\s*bl\b', line) or re.match(r'^\s*blr\b', line): r[4] += 1
    elif MOV.match(line): r[5] += 1
print("sym lines ld st cbr bl mov")
tot = [0]*6
for s in sorted(rows):
    if want and not any(w in s for w in want):
        continue
    r = rows[s]
    print(s, *r)
    for i in range(6): tot[i] += r[i]
print("TOTAL", *tot)

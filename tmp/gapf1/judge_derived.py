#!/usr/bin/env python3
"""F1 derived checks: determinism, size byte-compares, E05vE09, T3, terminator census. Own code."""
import os, sys, json, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "waves", "out")
IN = os.path.join(HERE, "waves", "inputs")

def first_block(b):
    # walk: tag ff->1B; 00->5+u32; 01->u16@7+10
    import struct
    if b[0] == 0xFF: return b[:1]
    if b[0] == 0x00:
        ds = struct.unpack_from('<I', b, 1)[0]; return b[:5 + ds]
    fo = struct.unpack_from('<H', b, 7)[0]; return b[:fo + 10]

def cmp_files(a, c):
    ba = open(a, 'rb').read(); bb = open(c, 'rb').read()
    if ba == bb: return "SAME(bytes=%d)" % len(ba)
    n = min(len(ba), len(bb))
    for i in range(n):
        if ba[i] != bb[i]:
            return f"DIFF(len {len(ba)}v{len(bb)}, first@{i}: {ba[i]:02x}v{bb[i]:02x})"
    return f"DIFF(prefix-same, len {len(ba)}v{len(bb)})"

lines = []
# F1-048 determinism: re-encode F1-045
enc = os.path.join(HERE, "gapf1_enc")
r = subprocess.run([enc, "e05", os.path.join(IN, "F1-045.bin"),
                    os.path.join(OUT, "F1-045.e05b.enc"), os.path.join(OUT, "tmp.dec")],
                   capture_output=True, text=True)
lines.append("F1-048 determinism F1-045 E05 rerun: " +
             cmp_files(os.path.join(OUT, "F1-045.e05.enc"), os.path.join(OUT, "F1-045.e05b.enc")))
# size pairs first-block compares
for sa, sb in [("1022", "1023"), ("1023", "1024"), ("1024", "1025"), ("1025", "1026"),
                ("2046", "2047"), ("2047", "2048")]:
    for sel in ["e05", "e09"]:
        fa = os.path.join(OUT, f"F1-060-S{sa}.{sel}.enc")
        fb = os.path.join(OUT, f"F1-060-S{sb}.{sel}.enc") if sb != "2046" else None
        if sb == "2046":
            continue
        fbb = os.path.join(OUT, f"F1-K32.{sel}.enc") if sb == "2047" and False else fb
        # K32 is S2046!
        if sa == "2046":
            fa = os.path.join(OUT, f"F1-K32.{sel}.enc")
        if not (os.path.exists(fa) and os.path.exists(fb)):
            lines.append(f"size {sa}v{sb}@{sel}: MISSING"); continue
        ba = first_block(open(fa, 'rb').read()); bb = first_block(open(fb, 'rb').read())
        tag = "SAME" if ba == bb else "DIFF"
        lines.append(f"size {sa}v{sb}@{sel}: blk1 {tag} (lens {len(ba)}v{len(bb)})")
# E05 v E09 per size + per paired cell
import fnmatch
_all = os.listdir(OUT)
for fn0 in sorted(f for f in _all if f.lower().endswith('.e05.enc')):
    fn = os.path.join(OUT, fn0)
    base = fn[:-len(".e05.enc")]
    f9u = base + ".E09.enc"
    f9 = f9u if os.path.exists(f9u) else base + ".e09.enc"
    if os.path.exists(f9):
        cell = os.path.basename(base)
        r = cmp_files(fn, f9)
        lines.append(f"E05vE09 {cell}: {r}")
# F1-073 terminator census over all E05 replays
sys.path.insert(0, HERE)
cov_term = cov_noterm = uncov_term = uncov_noterm = 0
examples = []
for jf in sorted(glob.glob(os.path.join(HERE, "waves", "*.json"))):
    if os.path.basename(jf).startswith("F1-"): continue
    try:
        rows = json.load(open(jf))
    except Exception:
        continue
    if not isinstance(rows, list): continue
    for r in rows:
        leg = (r.get("legs") or {}).get("E05", {})
        ap = leg.get("toks_abs")
        b0 = leg.get("b0", {})
        if not ap: continue
        ds = b0.get("ds")
        last = ap[-1]
        end = last[1] + last[3]
        is_term = (last[3] == 2 and last[5] == 0)
        covered = (end >= ds)
        if covered and is_term: cov_term += 1; examples.append((r["cell"], "cov+term"))
        elif covered and not is_term: cov_noterm += 1
        elif not covered and is_term: uncov_term += 1; examples.append((r["cell"], "uncov+term"))
        else: uncov_noterm += 1; examples.append((r["cell"], "uncov+noterm"))
lines.append(f"F1-073 census: covered+term={cov_term} covered+noterm={cov_noterm} "
             f"uncovered+term={uncov_term} uncovered+noterm={uncov_noterm}")
lines.append("F1-073 examples: " + str(examples[:12]))
open(os.path.join(HERE, "waves", "DERIVED.txt"), 'w').write("\n".join(lines) + "\n")
print("\n".join(lines))

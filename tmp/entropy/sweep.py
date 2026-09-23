#!/usr/bin/env python3
"""Stage 2 entropy-coder signature sweeps (03 S6.3-6.9). Static only."""
import struct, collections
from fractions import Fraction
from pathlib import Path
import numpy as np

RE = Path("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy")
T = RE / "out27" / "libcompression.dylib"
B = open(T, "rb").read()

# file-offset bounds (from otool -l on this extraction)
TC_OFF, TC_SZ = 398096, 486961          # __TEXT,__const
DC_OFF, DC_SZ = 888832, 4616            # __DATA_CONST,__const
DD_OFF, DD_SZ = 897024, 1152            # __DATA,__data
TC_BASE = 0x25D300310                    # vmaddr of __TEXT,__const
MSH_LO, MSH_HI = 398140, 398272         # file offs of Msh-owned span (0x33c..0x3c0)
OUT = []

def emit(s=""):
    OUT.append(s)
    print(s, flush=True)

def addr_of(off):
    return TC_BASE + (off - TC_OFF)

# symbol attribution: nearest data/code symbol at-or-before file offset
syms = []
for line in open(RE / "nm-270.txt"):
    p = line.split()
    if len(p) < 3:
        continue
    try:
        a = int(p[0], 16)
    except ValueError:
        continue
    # map vmaddr to file offset for __TEXT (text+const) only
    if 0x25D29F000 <= a < 0x25D29F000 + 888832:
        f = a - 0x25D29F000
    elif 0x26453F340 <= a < 0x26453F340 + 4616:
        f = a - 0x26453F340 + DC_OFF
    elif 0x268961900 <= a < 0x268961900 + 1152:
        f = a - 0x268961900 + DD_OFF
    else:
        continue
    syms.append((f, p[2]))
syms.sort()

def owner(off):
    import bisect
    i = bisect.bisect_right(syms, (off, chr(0x10FFFF))) - 1
    if i < 0:
        return f"NONE(+{off})"
    f, n = syms[i]
    return f"{n}+{off - f}"

emit("=== S6 prow sweep: libcompression ios270-sim extraction ===")
emit(f"file={T} size={len(B)}")
emit(f"__TEXT,__const fileoff={TC_OFF} size={TC_SZ} vmaddr={TC_BASE:#x}")
emit(f"Msh-owned file span: {MSH_LO}..{MSH_HI} (132 bytes)")
emit()

# ---------------- S6.4 bl_order needle (whole file) ----------------
emit("--- S6.4 bl_order needle (whole file) ---")
needle = bytes([16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15])
hits = []
i = -1
while True:
    i = B.find(needle, i + 1)
    if i < 0:
        break
    hits.append(i)
emit(f"deflate bl_order hits: {len(hits)}")
for h in hits:
    emit(f"  fileoff={h} ({h:#x}) vmaddr={addr_of(h) if TC_OFF<=h<TC_OFF+TC_SZ else 0:#x} owner={owner(h)}")
    emit(f"  context: {B[h-8:h+27].hex(' ')}")
emit()

# ---------------- S6.4 find_permutations ----------------
def find_permutations(b, lo=8, hi=40):
    out, i, n = [], 0, len(b)
    while i < n - lo:
        j, seen = i, set()
        while j < n and b[j] < hi and b[j] not in seen:
            seen.add(b[j]); j += 1
        if j - i >= lo:
            out.append((i, j - i, list(b[i:j])))
            i = j
        else:
            i += 1
    return out

emit("--- S6.4 find_permutations: Msh-owned span ---")
mperms = find_permutations(B[MSH_LO:MSH_HI])
emit(f"Msh-span distinct-byte runs>=8 (<40): {len(mperms)}")
for o, l, v in mperms:
    emit(f"  fileoff={MSH_LO+o} ({MSH_LO+o:#x}) len={l} vals={v}")
emit("--- S6.4 find_permutations: FULL __const ---")
cperms = find_permutations(B[TC_OFF:TC_OFF+TC_SZ])
emit(f"full-__const runs>=8 (<40): {len(cperms)}")
bylen = sorted(cperms, key=lambda r: -r[1])[:25]
emit("top-25 by length:")
for o, l, v in bylen:
    emit(f"  fileoff={TC_OFF+o} ({TC_OFF+o:#x}) vmaddr={addr_of(TC_OFF+o):#x} len={l} owner={owner(TC_OFF+o)}")
    emit(f"    vals={v}")
# is any == deflate order?
for o, l, v in cperms:
    if v[:19] == [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]:
        emit(f"  NOTE: deflate-order permutation at fileoff={TC_OFF+o:#x}")
emit()

# ---------------- S6.4 Kraft (Fraction exact) ----------------
def kraft_ok(lens):
    return sum(Fraction(1, 1 << L) for L in lens if L) == 1

def kraft_sum(lens):
    return sum(Fraction(1, 1 << L) for L in lens if L)

emit("--- S6.4 Kraft unit check (synthetic) ---")
emit(f"  kraft([1,2,3,3])==1: {kraft_ok([1,2,3,3])} (expect True)")
emit(f"  kraft([2,2])==1: {kraft_ok([2,2])} (expect False, sum=1/2: {kraft_sum([2,2])})")
emit("--- S6.4 Kraft on Msh rep_distance* (as length arrays) ---")
for name, off in [("rep_distance", 398140), ("rep_distance4", 398156), ("rep_distance8", 398172)]:
    v = list(B[off:off+16])
    s = kraft_sum(v)
    emit(f"  {name}: max={max(v)} zeros={v.count(0)} kraft={s} ==1? {s == 1} vals={v}")
emit("--- S6.4 Kraft scan: maximal runs of bytes<=15, len>=16, full __const ---")
C = B[TC_OFF:TC_OFF+TC_SZ]
runs = []
i, n = 0, len(C)
while i < n:
    if C[i] <= 15:
        j = i
        while j < n and C[j] <= 15:
            j += 1
        if j - i >= 16:
            runs.append((i, j - i))
        i = j
    else:
        i += 1
emit(f"maximal runs len>=16 of bytes<=15: {len(runs)}")
exact = []
for o, l in runs:
    v = list(C[o:o+l])
    s = kraft_sum(v)
    if s == 1:
        exact.append((TC_OFF+o, l, max(v), v))
emit(f"Kraft-exact runs: {len(exact)}")
for off, l, m, v in exact[:20]:
    emit(f"  fileoff={off} ({off:#x}) vmaddr={addr_of(off):#x} len={l} max={m} owner={owner(off)}")
    emit(f"    vals={v[:64]}{'...' if len(v) > 64 else ''}")
if not exact:
    emit("  (none) longest 10 runs:")
    for o, l in sorted(runs, key=lambda r: -r[1])[:10]:
        v = list(C[o:o+l])
        s = kraft_sum(v)
        emit(f"  fileoff={TC_OFF+o} ({TC_OFF+o:#x}) len={l} max={max(v)} kraft={s} owner={owner(TC_OFF+o)}")
        emit(f"    vals={v[:48]}{'...' if len(v) > 48 else ''}")
emit()
# tool control: named Brotli depths table
emit("--- S6.4 Kraft tool-control: named depth tables (reference) ---")
for nm, a in [("kDefaultCommandDepths", 0x25D300552), ("kDefaultCommandBits", 0x25D3005D2),
              ("kHuffmanBitLengthHuffmanCodeBitLengths", 0x25D355238)]:
    fo = a - TC_BASE + TC_OFF
    ln = {"kDefaultCommandDepths": 128, "kDefaultCommandBits": 258,
          "kHuffmanBitLengthHuffmanCodeBitLengths": 18}.get(nm.split('.')[-1], 32)
    v = list(B[fo:fo+ln])
    s = kraft_sum(v)
    emit(f"  {nm}: fileoff={fo} len={ln} max={max(v)} kraft={s} ==1? {s == 1}")
emit()

# ---------------- S6.4 fast-decode LUT hunt ----------------
emit("--- S6.4 LUT hunt: u16 (sym<<4)|len, n in {2048,4096,8192}, full __const ---")
u16 = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ//2)*2], dtype='<u2').astype(np.int64)
N = len(u16)
emit(f"  u16 entries in __const: {N}")

def lut_runs_vals(v):
    runs, cur, cnt = [], v[0], 1
    for x in v[1:]:
        if x == cur:
            cnt += 1
        else:
            runs.append(cnt); cur, cnt = x, 1
    runs.append(cnt)
    return runs

lut_hits = []
for nentries, mb in [(2048, 11), (2048, 12), (4096, 12), (2048, 10), (4096, 10),
                     (8192, 13), (4096, 11), (2048, 15), (4096, 15), (1024, 10)]:
    low = u16 & 0xF
    sym = u16 >> 4
    valid = ((low >= 1) & (low <= mb) & (sym < 256)).astype(np.int64)
    cs = np.concatenate(([0], np.cumsum(valid)))
    winsum = cs[nentries:] - cs[:-nentries]
    starts = np.where(winsum == nentries)[0]
    # dedupe to window starts (non-overlapping report): keep first of each overlapping cluster
    kept = []
    last = -nentries
    for s in starts:
        if s - last >= nentries:
            kept.append(int(s))
            last = s
    for s in kept:
        v = u16[s:s+nentries]
        runs = lut_runs_vals(v.tolist())
        pow2 = all((r & (r - 1)) == 0 for r in runs)
        hist = collections.Counter(runs)
        lut_hits.append((TC_OFF + 2*s, nentries, mb, pow2, sorted(set((u16[s:s+nentries] & 0xF).tolist())), hist))
        emit(f"  CAND fileoff={TC_OFF+2*s} ({TC_OFF+2*s:#x}) vmaddr={addr_of(TC_OFF+2*s):#x} "
             f"n={nentries} mb={mb} pow2runs={pow2} nruns={len(runs)} lens={sorted(set((u16[s:s+nentries] & 0xF).tolist()))} owner={owner(TC_OFF+2*s)}")
        emit(f"    run-histogram(top12)={hist.most_common(12)}")
        emit(f"    runlen-set-size={len(hist)} min={min(runs)} max={max(runs)}")
emit(f"LUT candidate windows: {len(lut_hits)}")
if not lut_hits:
    emit("  (none: no 1024/2048/4096/8192-entry u16 window with all low-nibbles in 1..mb and sym<256)")
emit()
# reference positive-control: run same detector over lzbitmap tables
emit("--- S6.4 LUT detector control on named lzbitmap tables (reference) ---")
for nm, a, sz in [("_lzbitmap_fast_unpack_dist", 0x25D35B060, 4096),
                  ("_lzbitmap_unpack_perm_table", 0x25D35A060, 2048),
                  ("_lzbitmap_pack_perm_table", 0x25D35A860, 2048),
                  ("_lzbitmap_unpack_dist_perm_table", 0x25D35C060, 4104)]:
    fo = a - TC_BASE + TC_OFF
    v = np.frombuffer(B[fo:fo+sz], dtype='<u2').tolist()
    runs = lut_runs_vals(v)
    pow2 = all((r & (r - 1)) == 0 for r in runs)
    hist = collections.Counter(runs)
    lows = sorted(set(x & 0xF for x in v))
    emit(f"  {nm}: entries={len(v)} pow2runs={pow2} nruns={len(runs)} lows={lows[:20]} hist_top8={hist.most_common(8)}")
emit()

# ---------------- S6.5 bucket sweep w=1,2,4 full __const ----------------
def is_pow2(d):
    return d > 0 and (d & (d - 1)) == 0

def bucket_scan(vals, base_off, w, minrun=8):
    out = []
    run, start = 0, 0
    for i in range(len(vals) - 1):
        d = vals[i+1] - vals[i]
        if is_pow2(d):
            if run == 0:
                start = i
            run += 1
        else:
            if run >= minrun:
                out.append((start, run + 1))
            run = 0
    if run >= minrun:
        out.append((start, run + 1))
    return out

def nondecreasing(vals, start, entries):
    ds = [vals[start+i+1] - vals[start+i] for i in range(entries - 1)]
    return all(ds[i] <= ds[i+1] for i in range(len(ds) - 1)), ds

for w, dt in [(4, '<u4'), (2, '<u2'), (1, 'u1')]:
    emit(f"--- S6.5 bucket scan w={w} full __const (minrun=8) ---")
    arr = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ // w) * w], dtype=dt).astype(np.int64)
    hits = bucket_scan(arr.tolist(), TC_OFF, w)
    emit(f"  pow2-delta runs>=8: {len(hits)}")
    for s, e in hits:
        nd, ds = nondecreasing(arr.tolist(), s, e)
        first, last = int(arr[s]), int(arr[s+e-1])
        mag = "DIST?" if last >= 2**20 else ("LEN?" if last < 2**9 else "mid")
        emit(f"  fileoff={TC_OFF+s*w} ({TC_OFF+s*w:#x}) vmaddr={addr_of(TC_OFF+s*w):#x} "
             f"entries={e} first={first} last={last} nondecr={nd} mag={mag} owner={owner(TC_OFF+s*w)}")
        emit(f"    deltas={ds[:24]}{'...' if len(ds) > 24 else ''}")
    emit()
# min-match-9 cross-check: any bucket table starting at 9?
emit("--- S6.5 cross-checks ---")
emit("  (see bucket tables above for first==9 / top~2^24)")
emit()

# ---------------- S6.6 FSE freq-sum scan ----------------
emit("--- S6.6 fse_freq_scan k=256 u16 full __const ---")
u16b = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ//2)*2], dtype='<u2').astype(np.int64)
M = len(u16b)
cs16 = np.concatenate(([0], np.cumsum(u16b)))
k = 256
sums = cs16[k:] - cs16[:-k]
targets = {1 << 8, 1 << 10, 1 << 12, 1 << 14, 1 << 16}
cand = [int(s) for s in np.where(np.isin(sums, list(targets)))[0]]
emit(f"  windows with sum in {sorted(targets)}: {len(cand)}")
shown = 0
for s in cand:
    v = u16b[s:s+k]
    nz = int(np.count_nonzero(v))
    if nz >= 8:
        shown += 1
        if shown <= 20:
            emit(f"  fileoff={TC_OFF+2*s} ({TC_OFF+2*s:#x}) sum={int(sums[s])} nonzero={nz} owner={owner(TC_OFF+2*s)}")
emit(f"  with nonzero>=8: {shown}")
emit("--- S6.6 VBits/VBase hunt: monotonic u8 runs + prefix relation ---")
cu8 = np.frombuffer(B[TC_OFF:TC_OFF + TC_SZ], dtype='u1').astype(np.int64)
# find maximal non-decreasing runs of small ints (<=32), len>=16
vstarts = []
i, n8 = 0, len(cu8)
while i < n8 - 16:
    if cu8[i] > 32:
        i += 1
        continue
    j = i
    while j + 1 < n8 and cu8[j+1] >= cu8[j] and cu8[j+1] <= 32:
        j += 1
    if j - i + 1 >= 16:
        vstarts.append((i, j - i + 1))
        i = j + 1
    else:
        i += 1
emit(f"  non-decreasing u8 runs (val<=32, len>=16): {len(vstarts)}")
for o, l in vstarts[:30]:
    v = cu8[o:o+l].tolist()
    emit(f"  fileoff={TC_OFF+o} ({TC_OFF+o:#x}) len={l} first={v[0]} last={v[-1]} owner={owner(TC_OFF+o)} vals={v[:40]}{'...' if l > 40 else ''}")
emit("  reference _kDSymbolVBits/_kDSymbolVBase (lzfse, control):")
for nm, a in [("_kDSymbolVBits", 0x25D320CA8), ("_kDSymbolVBase", 0x25D320CE8)]:
    fo = a - TC_BASE + TC_OFF
    emit(f"  {nm} @fileoff={fo}: u8x32={list(B[fo:fo+32])} u16x16={struct.unpack_from('<16H', B, fo)}")
emit()

# ---------------- S6.7 rANS CDF hunt ----------------
def cdf_scan(arr, base_off, w, minlen=16):
    """maximal non-decreasing runs; report those ending exactly at 4096/65536."""
    n = len(arr)
    out = []
    i = 0
    while i < n - minlen:
        j = i
        while j + 1 < n and arr[j+1] >= arr[j]:
            j += 1
        L = j - i + 1
        if L >= minlen and arr[j] in (1 << 12, 1 << 16):
            out.append((i, L, int(arr[j])))
        i = j + 1 if j > i else i + 1
    return out

for secname, off, sz in [("__TEXT,__const", TC_OFF, TC_SZ),
                         ("__DATA_CONST,__const", DC_OFF, DC_SZ),
                         ("__DATA,__data", DD_OFF, DD_SZ)]:
    for w, dt in [(2, '<u2'), (4, '<u4')]:
        arr = np.frombuffer(B[off:off + (sz // w) * w], dtype=dt).astype(np.int64)
        hits = cdf_scan(arr.tolist(), off, w)
        emit(f"S6.7 CDF scan {secname} w={w}: runs>=16 ending at 4096/65536: {len(hits)}")
        for s, L, term in hits[:20]:
            v = arr[s:s+L].tolist()
            emit(f"  fileoff={off+s*w} ({off+s*w:#x}) len={L} first={v[0]} last={term} owner={owner(off+s*w)}")
            emit(f"    vals={v[:32]}{'...' if L > 32 else ''}")
emit("S6.7 __DATA,__common: zerofill 4608B, no file bytes -> static CDF hunt N/A (dynamic only)")
emit()

# ---------------- S6.8 range-coder 0004 runs ----------------
emit("--- S6.8 0004-run scan ---")
for secname, off, sz in [("__TEXT,__const", TC_OFF, TC_SZ), ("whole file", 0, len(B))]:
    seg = B[off:off+sz]
    # u16le == 1024 entries
    a = np.frombuffer(seg[:(len(seg)//2)*2], dtype='<u2')
    is4 = (a == 1024)
    # run lengths of consecutive 1024
    runs4, cnt = [], 0
    for x in is4.tolist():
        if x:
            cnt += 1
        elif cnt:
            runs4.append(cnt); cnt = 0
    if cnt:
        runs4.append(cnt)
    h4 = collections.Counter(runs4)
    emit(f"  {secname}: u16==1024 runs: n={len(runs4)} maxlen={max(runs4) if runs4 else 0} "
         f"total={sum(runs4)} hist_top10={h4.most_common(10)}")
    # longest run location
    if runs4 and max(runs4) >= 8:
        best = max(runs4)
        idx, cnt = 0, 0
        for ii, x in enumerate(is4.tolist()):
            if x:
                cnt += 1
                if cnt == best:
                    idx = ii - best + 1
                    break
            else:
                cnt = 0
        emit(f"    longest run at fileoff={off+2*idx} ({off+2*idx:#x}) owner={owner(off+2*idx)}")
        emit(f"    context: {seg[2*idx-16:2*idx+2*best+16].hex(' ')}")
emit()

# ---------------- S6.9 context-mixing ----------------
emit("--- S6.9 stretch antisymmetry scan (4096x int16, sample-prefilter + full) ---")
s16 = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ//2)*2], dtype='<i2').astype(np.int64)
N16 = len(s16)
cands9 = []
step = 2  # entries (4 bytes)
for s in range(0, N16 - 4096, step):
    # prefilter: 6 sample pairs must be antisymmetric within 1
    ok = True
    for p in (0, 511, 1023, 2047, 3071, 4095):
        if abs(int(s16[s+p]) + int(s16[s+4095-p])) > 1:
            ok = False
            break
    if not ok:
        continue
    a = s16[s:s+4096]
    if bool(np.all(np.abs(a + a[::-1]) <= 1)):
        cands9.append(s)
emit(f"  stretch candidates (step={step} entries): {len(cands9)}")
for s in cands9[:10]:
    emit(f"  fileoff={TC_OFF+2*s} ({TC_OFF+2*s:#x}) owner={owner(TC_OFF+2*s)}")
    emit(f"    head={s16[s:s+8].tolist()} mid={s16[s+2044:s+2052].tolist()} tail={s16[s+4088:s+4096].tolist()}")
emit("--- S6.9 squash monotonic scan (4096x int16 non-decreasing) ---")
sq = []
for s in range(0, N16 - 4096, step):
    if s16[s] > s16[s+4095]:
        continue
    if not (s16[s] <= s16[s+1024] <= s16[s+2048] <= s16[s+3072] <= s16[s+4095]):
        continue
    a = s16[s:s+4096]
    if bool(np.all(a[:-1] <= a[1:])):
        sq.append(s)
emit(f"  squash candidates: {len(sq)}")
for s in sq[:10]:
    emit(f"  fileoff={TC_OFF+2*s} ({TC_OFF+2*s:#x}) owner={owner(TC_OFF+2*s)} first={int(s16[s])} last={int(s16[s+4095])}")
emit("--- S6.9 quantiser LUT: cosl reference (NOT LZMESH) + Msh-span check ---")
fo = 0x25D377100 - TC_BASE + TC_OFF  # _ZL21counter_get_quantizerPK12cosl_counter.lut
emit(f"  cosl lut @fileoff={fo} size_to_section_end={TC_OFF+TC_SZ-fo}: u8={list(B[fo:fo+64])}")
emit(f"  Msh-owned span total = 132 bytes: cannot host 256/4096-entry LUT -> no Msh quantiser LUT possible")
emit()
emit("=== END sweep ===")
(RE / "sweep-results.txt").write_text("\n".join(OUT) + "\n")
emit("wrote sweep-results.txt")

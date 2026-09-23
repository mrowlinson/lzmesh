#!/usr/bin/env python3
"""Stage-2 verdict firming: re-run 03 S6.4-6.9 with sigs.py module. Static only.
Reads (read-only): sibling dylib extraction, nm-270.txt, data-syms.txt, sigs.py.
Writes: verify-results.txt in this dir only.
"""
import bisect
import collections
import struct
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH/tmp/re/sigscripts")
import sigs  # noqa: E402  (tested module; read-only import)

HERE = Path("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/entropyverify")
T = Path("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy/out27/libcompression.dylib")
RE = Path("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy")
B = open(T, "rb").read()

# section geometry, measured by me via otool -l (own measurement, matches sibling consts)
TC_OFF, TC_SZ = 398096, 486961
DC_OFF, DC_SZ = 888832, 4616
DD_OFF, DD_SZ = 897024, 1152
TC_BASE = 0x25D300310
TEXT_BASE, TEXT_FILE_SZ = 0x25D29F000, 888832
DC_BASE = 0x26453F340
DD_BASE = 0x268961900
MSH_LO, MSH_HI = 398140, 398272  # 0x33c..0x3c0 Msh-owned const span

OUT = []


def emit(s=""):
    OUT.append(s)
    print(s, flush=True)


def addr_of(off):
    return TC_BASE + (off - TC_OFF)


# owner attribution from nm-270.txt (own mapping)
syms = []
for line in open(RE / "nm-270.txt"):
    p = line.split()
    if len(p) < 3:
        continue
    try:
        a = int(p[0], 16)
    except ValueError:
        continue
    if TEXT_BASE <= a < TEXT_BASE + TEXT_FILE_SZ:
        f = a - TEXT_BASE
    elif DC_BASE <= a < DC_BASE + DC_SZ:
        f = a - DC_BASE + DC_OFF
    elif DD_BASE <= a < DD_BASE + DD_SZ:
        f = a - DD_BASE + DD_OFF
    else:
        continue
    syms.append((f, p[2]))
syms.sort()


def owner(off):
    i = bisect.bisect_right(syms, (off, chr(0x10FFFF))) - 1
    if i < 0:
        return f"NONE(+{off})"
    f, n = syms[i]
    return f"{n}+{off - f}"


emit("=== VERIFY stage2: sigs.py re-run of S6.4-6.9 ===")
emit(f"sigs.py file: {sigs.__file__}")
emit(f"target size={len(B)} (expect 6377472)")
emit(f"u16 entries __const = {TC_SZ // 2} (expect 243480)")
emit()

# ---------------- S6.3 geometry (recorded from own otool/size run) ----------------
emit("--- S6.3 geometry (own size -m/otool -l) ---")
emit("  __text=396484 __const=486961 __cstring=311 __DATA_CONST.__const=4616 __DATA.__data=1152 __common=4608zerofill")
emit("  verdict: MATCH sibling S6.3")
emit()

# ---------------- S6.4 bl_order ----------------
emit("--- S6.4 bl_order via sigs.bl_order_scan (whole file) ---")
t0 = time.time()
hits = sigs.bl_order_scan(B)
emit(f"  hits={len(hits)} (sibling: 2) dt={time.time()-t0:.1f}s")
for h in hits:
    emit(f"  fileoff={h} ({h:#x}) owner={owner(h)}")
emit(f"  needle==DEF_BL_ORDER: {sigs.DEF_BL_ORDER == bytes([16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15])}")
emit()

# ---------------- S6.4 find_permutations ----------------
emit("--- S6.4 find_permutations via sigs (Msh span) ---")
mperms = sigs.find_permutations(B[MSH_LO:MSH_HI])
emit(f"  Msh-span runs={len(mperms)} (sibling: 3)")
for o, l, v in mperms:
    emit(f"  fileoff={MSH_LO+o} ({MSH_LO+o:#x}) len={l} vals={v}")
emit("--- S6.4 find_permutations via sigs (FULL __const) ---")
cperms = sigs.find_permutations(B[TC_OFF:TC_OFF + TC_SZ])
emit(f"  full-__const runs={len(cperms)} (sibling: 195)")
bylen = sorted(cperms, key=lambda r: -r[1])[:25]
emit("  top-25 by length:")
for o, l, v in bylen:
    emit(f"  fileoff={TC_OFF+o} ({TC_OFF+o:#x}) len={l} owner={owner(TC_OFF+o)}")
    emit(f"    vals={v}")
ndef = [o for o, l, v in cperms
        if v[:19] == [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]]
emit(f"  deflate-order perms: {len(ndef)} at {[hex(TC_OFF+o) for o in ndef]} (sibling: 2)")
# attribution audit: any run inside Msh-owned span or head gap?
msh_runs = [(o, l) for o, l, v in cperms if TC_OFF + o < MSH_HI and TC_OFF + o + l > 398096]
emit(f"  runs touching fileoff<398272 (head-gap+Msh span): {len(msh_runs)} (sibling Msh-span: 3)")
for o, l in msh_runs:
    emit(f"    fileoff={TC_OFF+o} len={l} owner={owner(TC_OFF+o)}")
emit()

# ---------------- S6.4 Kraft ----------------
emit("--- S6.4 Kraft via sigs (synthetic + Msh) ---")
emit(f"  kraft_ok([1,2,3,3])={sigs.kraft_ok([1,2,3,3])} (expect True)")
emit(f"  kraft_sum([2,2])={sigs.kraft_sum([2,2])} (expect 1/2)")
for name, off, ln in [("rep_distance", 398140, 16), ("rep_distance4", 398156, 16),
                      ("rep_distance8", 398172, 16)]:
    v = list(B[off:off + ln])
    s = sigs.kraft_sum(v)
    emit(f"  {name}: max={max(v)} zeros={v.count(0)} kraft={s} ==1? {s == 1} vals={v}")
emit("--- S6.4 Kraft extras (upper-bound regions, hunt completion) ---")
for name, off, ln in [("rep_distance8_full72", 398172, 72), ("maxDistance_bytes28", 398244, 28),
                      ("head_gap44", 398096, 44)]:
    v = list(B[off:off + ln])
    s = sigs.kraft_sum(v)
    emit(f"  {name}: max={max(v)} zeros={v.count(0)} kraft={s} ==1? {s == 1}")
emit("--- S6.4 Kraft scan: maximal runs bytes<=15 len>=16 full __const ---")
C = B[TC_OFF:TC_OFF + TC_SZ]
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
emit(f"  maximal runs={len(runs)} (sibling: 2347)")
exact = []
for o, l in runs:
    v = list(C[o:o + l])
    if sigs.kraft_ok(v):
        exact.append((TC_OFF + o, l, max(v), v))
emit(f"  Kraft-exact runs={len(exact)} (sibling: 6)")
for off, l, m, v in exact:
    emit(f"  fileoff={off} ({off:#x}) len={l} max={m} owner={owner(off)} vals={v[:32]}")
emit("--- S6.4 length limit ---")
for name, off in [("rep_distance", 398140), ("rep_distance4", 398156), ("rep_distance8", 398172)]:
    v = list(B[off:off + 16])
    emit(f"  {name}: max={max(v)} (sibling: 30/15/16)")
emit()

# ---------------- S6.4 LUT hunt: validity sweep, verdict via sigs.lut_runs ----------------
emit("--- S6.4 LUT hunt via sigs.lut_runs (sibling grid) ---")
import numpy as np

u16 = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ // 2) * 2], dtype='<u2').astype(np.int64)
N = len(u16)
emit(f"  u16 entries={N} (sibling: 243480)")
lut_hits = []
for nentries, mb in [(2048, 11), (2048, 12), (4096, 12), (2048, 10), (4096, 10),
                     (8192, 13), (4096, 11), (2048, 15), (4096, 15), (1024, 10)]:
    low = u16 & 0xF
    sym = u16 >> 4
    valid = ((low >= 1) & (low <= mb) & (sym < 256)).astype(np.int64)
    cs = np.concatenate(([0], np.cumsum(valid)))
    winsum = cs[nentries:] - cs[:-nentries]
    starts = np.where(winsum == nentries)[0]
    kept, last = [], -nentries
    for s in starts:
        if s - last >= nentries:
            kept.append(int(s))
            last = s
    for s in kept:
        pow2, lens, hist = sigs.lut_runs(B, TC_OFF + 2 * s, nentries)
        lut_hits.append((TC_OFF + 2 * s, nentries, mb, pow2, lens, hist))
        emit(f"  CAND fileoff={TC_OFF+2*s} n={nentries} mb={mb} pow2={pow2} lens={lens}")
        emit(f"    hist={sorted(hist.items())}")
emit(f"  LUT candidate windows={len(lut_hits)} (sibling: 0)")
emit("--- S6.4 LUT controls via sigs.lut_runs (R3.30 full histograms) ---")
for nm, a, sz in [("_lzbitmap_fast_unpack_dist", 0x25D35B060, 4096),
                  ("_lzbitmap_unpack_perm_table", 0x25D35A060, 2048),
                  ("_lzbitmap_pack_perm_table", 0x25D35A860, 2048),
                  ("_lzbitmap_unpack_dist_perm_table", 0x25D35C060, 4104)]:
    fo = a - TC_BASE + TC_OFF
    pow2, lens, hist = sigs.lut_runs(B, fo, sz // 2)
    emit(f"  {nm}: entries={sz//2} pow2={pow2} nruns={sum(hist.values())} "
         f"lows={lens} hist={sorted(hist.items())}")
emit("--- S6.4 LUT synthetic positive control via sigs.lut_runs ---")
syn = struct.pack('<%dH' % 1024, *[((i % 512) << 4) | 10 for i in range(1024)])
pow2, lens, hist = sigs.lut_runs(syn, 0, 1024)
emit(f"  synthetic 512sym/10bit x2: pow2={pow2} (expect True) hist={sorted(hist.items())}")
emit()

# ---------------- S6.5 bucket scans ----------------
emit("--- S6.5 sigs.bucket_scan w=4/2/1 full __const (minrun=8) ---")
for w in (4, 2, 1):
    t0 = time.time()
    hits = sigs.bucket_scan(B, TC_OFF, TC_OFF + (TC_SZ // w) * w, w=w, minrun=8)
    emit(f"  [w={w}] sigs hits={len(hits)} dt={time.time()-t0:.1f}s")
    for off, entries, first, last in hits:
        emit(f"    fileoff={off} ({off:#x}) entries={entries} first={first} last={last} owner={owner(off)}")
emit("--- S6.5 sibling-algorithm replication (pow2 deltas, nondecr reported) ---")


def is_pow2(d):
    return d > 0 and (d & (d - 1)) == 0


def sib_bucket_scan(vals, minrun=8):
    out, run, start = [], 0, 0
    for i in range(len(vals) - 1):
        d = vals[i + 1] - vals[i]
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


for w, dt in [(4, '<u4'), (2, '<u2'), (1, 'u1')]:
    arr = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ // w) * w], dtype=dt).astype(np.int64).tolist()
    hits = sib_bucket_scan(arr)
    nd_true = 0
    for s, e in hits:
        ds = [arr[s + i + 1] - arr[s + i] for i in range(e - 1)]
        if all(ds[i] <= ds[i + 1] for i in range(len(ds) - 1)):
            nd_true += 1
    exp = {4: 14, 2: 4, 1: 78}[w]
    emit(f"  [w={w}] sib-algo runs={len(hits)} (sibling: {exp}) nondecr=True subset={nd_true}")
    for s, e in hits:
        ds = [arr[s + i + 1] - arr[s + i] for i in range(e - 1)]
        nd = all(ds[i] <= ds[i + 1] for i in range(len(ds) - 1))
        emit(f"    fileoff={TC_OFF+s*w} entries={e} first={arr[s]} last={arr[s+e-1]} "
             f"nondecr={nd} owner={owner(TC_OFF+s*w)}")
emit("--- S6.5 cross-checks: first==9? top~2^24? ---")
arr4 = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ // 4) * 4], dtype='<u4').astype(np.int64).tolist()
firsts9 = [i for s, e in sib_bucket_scan(arr4) for i in [arr4[s]] if i == 9]
emit(f"  w4 runs starting at 9: {len(firsts9)} (sibling: 0)")
tops = sorted({arr4[s + e - 1] for s, e in sib_bucket_scan(arr4)})
emit(f"  w4 run tops: {tops}")
emit(f"  any top within [2^23,2^25]: {[t for t in tops if 2**23 <= t <= 2**25]} (dict-data only per sibling)")
emit("--- S6.5 maxDistance words ---")
mw = struct.unpack_from('<7I', B, 398244)
emit(f"  7x u32 @398244 = {[hex(x) for x in mw]}")
emit(f"  sibling: ['0x0','0x0','0x0','0x1000','0x10000','0x100000','0x80000000']")
deltas = [mw[i + 1] - mw[i] for i in range(6)]
emit(f"  deltas={deltas} pow2={[is_pow2(d) for d in deltas]} any==16777216: {16777216 in mw}")
emit()

# ---------------- S6.6 FSE ----------------
emit("--- S6.6 sigs.fse_freq_scan k=256 full __const ---")
t0 = time.time()
fhits = sigs.fse_freq_scan(B, TC_OFF, TC_OFF + TC_SZ, k=256)
emit(f"  hits={len(fhits)} (sibling: 0) dt={time.time()-t0:.1f}s")
emit("--- S6.6 synthetic FSE control ---")
fsyn = struct.pack('<256H', *[16] * 256)
emit(f"  sum={sum([16]*256)} fires={sum([16]*256) in sigs.FSE_SUMS} (expect True)")
emit(f"  FSE_SUMS={sigs.FSE_SUMS}")
emit("--- S6.6 VBase/VBits relation control (_kDSymbolVBase/VBits) ---")
vb_fo = 0x25D320CE8 - TC_BASE + TC_OFF
vt_fo = 0x25D320CA8 - TC_BASE + TC_OFF
vbase = list(struct.unpack_from('<64I', B, vb_fo))
vbits = list(B[vt_fo:vt_fo + 64])
ok = sum(1 for i in range(63) if vbase[i + 1] == vbase[i] + (1 << vbits[i]))
emit(f"  VBase[i+1]==VBase[i]+(1<<VBits[i]): {ok}/63 True (sibling: 63)")
emit(f"  VBits={vbits[:32]}")
emit(f"  VBase[:16]={vbase[:16]}")
emit("--- S6.6 Msh-span VBits-shape check ---")
emit(f"  Msh span+tail bytes @398241..398258: {list(B[398241:398258])}")
emit(f"  sibling: zero-run+boundary artifact [0]*16+[16]")
emit()

# ---------------- S6.7 rANS ----------------
emit("--- S6.7 CDF scans with sigs.is_cdf ---")


def cdf_runs(arr, minlen=16):
    n = len(arr)
    out, i = [], 0
    while i < n - minlen:
        j = i
        while j + 1 < n and arr[j + 1] >= arr[j]:
            j += 1
        L = j - i + 1
        if L >= minlen and sigs.is_cdf(arr[i:j + 1]):
            out.append((i, L, int(arr[j])))
        i = j + 1 if j > i else i + 1
    return out


for secname, off, sz in [("__TEXT,__const", TC_OFF, TC_SZ),
                         ("__DATA_CONST,__const", DC_OFF, DC_SZ),
                         ("__DATA,__data", DD_OFF, DD_SZ)]:
    for w, dt in [(2, '<u2'), (4, '<u4')]:
        arr = np.frombuffer(B[off:off + (sz // w) * w], dtype=dt).astype(np.int64).tolist()
        hits = cdf_runs(arr)
        emit(f"  {secname} w={w}: CDF runs={len(hits)} (sibling: 0)")
        for s, L, term in hits[:10]:
            emit(f"    fileoff={off+s*w} len={L} term={term} owner={owner(off+s*w)}")
emit(f"  CDF_TERMS={sigs.CDF_TERMS} (sibling scan terms: 4096/65536 only)")
emit("--- S6.7 synthetic CDF control ---")
c = list(range(0, 4096, 64)) + [4096]
emit(f"  is_cdf(synthetic)={sigs.is_cdf(c)} (expect True)")
c14 = list(range(0, 16384, 256)) + [16384]
emit(f"  is_cdf(16384-term)={sigs.is_cdf(c14)} (sigs accepts 16384; sibling scan did NOT test it)")
emit()

# ---------------- S6.8 range coder: byte part ----------------
emit("--- S6.8 u16==1024 runs ---")
for secname, off, sz in [("__TEXT,__const", TC_OFF, TC_SZ), ("whole file", 0, len(B))]:
    seg = B[off:off + sz]
    a = np.frombuffer(seg[:(len(seg) // 2) * 2], dtype='<u2')
    is4 = (a == 1024).tolist()
    runs4, cnt = [], 0
    for x in is4:
        if x:
            cnt += 1
        elif cnt:
            runs4.append(cnt)
            cnt = 0
    if cnt:
        runs4.append(cnt)
    h4 = collections.Counter(runs4)
    emit(f"  {secname}: n={len(runs4)} maxlen={max(runs4) if runs4 else 0} "
         f"total={sum(runs4)} hist={h4.most_common(10)}")
emit("  sibling: __const n=572 maxlen=2 total=580; whole n=664 maxlen=2 total=672")
emit("  (text-pattern + call-site checks run in disasm-checks.py over own otool output)")
emit()

# ---------------- S6.9 context mixing ----------------
emit("--- S6.9 stretch: prefilter + sigs.is_stretch full test ---")
s16 = np.frombuffer(B[TC_OFF:TC_OFF + (TC_SZ // 2) * 2], dtype='<i2').astype(np.int64)
N16 = len(s16)
pre = []
step = 2
for s in range(0, N16 - 4096, step):
    okp = True
    for p in (0, 511, 1023, 2047, 3071, 4095):
        if abs(int(s16[s + p]) + int(s16[s + 4095 - p])) > 1:
            okp = False
            break
    if okp:
        pre.append(s)
emit(f"  prefilter survivors={len(pre)} (of {(N16-4096)//step} windows step={step})")
full = [s for s in pre if sigs.is_stretch(B, TC_OFF + 2 * s)]
emit(f"  sigs.is_stretch full-test fires={len(full)} (sibling: 0)")
for s in full[:10]:
    emit(f"  fileoff={TC_OFF+2*s} owner={owner(TC_OFF+2*s)}")
emit("--- S6.9 synthetic stretch control ---")
import array as _arr
syna = _arr.array('h', [i - 2048 for i in range(4096)])
emit(f"  is_stretch(synthetic)={sigs.is_stretch(syna.tobytes(), 0)} (expect True)")
emit("--- S6.9 squash monotonic scan ---")
sq = []
for s in range(0, N16 - 4096, step):
    if s16[s] > s16[s + 4095]:
        continue
    if not (s16[s] <= s16[s + 1024] <= s16[s + 2048] <= s16[s + 3072] <= s16[s + 4095]):
        continue
    a = s16[s:s + 4096]
    if bool(np.all(a[:-1] <= a[1:])):
        sq.append(s)
emit(f"  squash candidates={len(sq)} (sibling: 0)")
emit("--- S6.9 cosl lut + Msh-span capacity ---")
fo = 0x25D377100 - TC_BASE + TC_OFF
emit(f"  cosl lut @fileoff={fo}: u8[0:64]={list(B[fo:fo+64])}")
emit(f"  Msh-owned span bytes={MSH_HI-MSH_LO} (need >=256 for quantiser LUT: impossible)")
emit()

# ---------------- anchors (SYMBOL) ----------------
emit("--- anchors from nm-270.txt ---")
nm = open(RE / "nm-270.txt").read()
for grp, names in [
    ("Huffman x6", ["_HuffmanBufferDecodeWithLengths", "_readHuffmanTable",
                    "_HuffmanCreateTreeWithCounts", "_BrotliBuildHuffmanTable",
                    "_lzx_huffman_tree_read_code", "_lzx_huffman_tree_compute_lookup_from_code_len"]),
    ("Huffman IO pair", ["_HuffmanBufferDecodeIO", "_HuffmanBufferEncodeIO"]),
    ("FSE", ["_lzfse_decode_lmd", "getDSymbolFromValue.sym", "_kDSymbolVBase",
              "_kDSymbolVBits", "_fse_adjust_freqs", "FSE_mask_lsb64.mtable"]),
    ("Msh code 7", ["_msh_decode_buffer", "_msh_encode_buffer", "_msh_decode_scratch_size",
                    "_msh_encode_scratch_size", "_MshDecoderFetchStream",
                    "_MshEncoderAppendStream", "_MshEncoderFlush"]),
    ("Msh data 4", ["MshCopyFirst16Phj.rep_distance ", "MshCopyFirst16Phj.rep_distance4",
                    "MshCopyFirst16Phj.rep_distance8", "MshFilterMatchjj.maxDistance"]),
    ("imports", ["_memset_pattern16", "_compression_decode_buffer"]),
]:
    cnts = {t: sum(1 for ln in nm.splitlines() if t in ln) for t in names}
    emit(f"  {grp}: {cnts}")
n_msh = sum(1 for ln in nm.splitlines() if ("Msh" in ln or "msh_" in ln))
n_cos = sum(1 for ln in nm.splitlines()
            if ("cosmix" in ln or "cosl_" in ln or "counter_get_quantizer" in ln))
emit(f"  Msh-family lines={n_msh} (sibling: 11) cosl/cosmix lines={n_cos} (sibling: 21)")
emit()

# ---------------- table_sizes via sigs ----------------
emit("--- sigs.table_sizes on data-syms.txt vs inventory ---")
rows = sigs.table_sizes(open(RE / "data-syms.txt").read())
inv = [ln.split() for ln in open(RE / "table-inventory.txt").read().splitlines()]
mismatch = 0
for (a, size, t, nn), parts in zip(rows, inv):
    ia, isz = int(parts[0], 16), int(parts[1])
    if (a, size) != (ia, isz):
        mismatch += 1
        emit(f"  MISMATCH {nn}: sigs=({a:#x},{size}) inv=({ia:#x},{isz})")
emit(f"  rows={len(rows)} inv={len(inv)} mismatches={mismatch} (expect 0)")
emit()

# ---------------- extras: head gap + Msh span bytes ----------------
emit("--- extras: __const head gap + Msh span bytes ---")
gap = B[398096:398140]
emit(f"  head gap 44B hex: {gap.hex(' ')}")
emit(f"  sibling: 01 02 04 08 10 20 40 80 + u32 1 x9")
ones = struct.unpack_from('<9I', B, 398104)
emit(f"  u32 x9 @398104 = {list(ones)}")
span = B[MSH_LO:MSH_HI]
emit(f"  Msh span {MSH_LO}..{MSH_HI} ({len(span)}B) sha-prefix: {__import__('hashlib').sha256(span).hexdigest()[:16]}")
for off in (398140, 398156, 398172, 398188, 398204, 398220, 398236, 398244, 398260):
    ln = min(16, MSH_HI - off)
    emit(f"  {off}: {B[off:off+ln].hex(' ')}")
emit()
emit("=== END verify (part 1: byte sweeps) ===")
(HERE / "verify-results.txt").write_text("\n".join(OUT) + "\n")
emit("wrote verify-results.txt")

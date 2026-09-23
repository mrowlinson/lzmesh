"""Self-test sigs.py on SYNTHETIC fixtures only. No Apple binary touched."""
import random
import struct
import sys

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH/tmp/re/sigscripts")
from sigs import (kraft_ok, kraft_sum, lut_runs, print_lut_hist, find_permutations,
                  bl_order_scan, bucket_scan, fse_freq_scan, is_cdf, is_stretch,
                  table_sizes, DEF_BL_ORDER)

rng = random.Random(0xC1EA)
results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


def rev_bits(c, ln):
    r = 0
    for _ in range(ln):
        r = (r << 1) | (c & 1)
        c >>= 1
    return r


def build_canon_lut(lengths, maxbits):
    """MSB-first contiguous canonical LUT per 03 6.4: short codes replicate
    across 2^(maxbits-L) CONTIGUOUS slots -> long pow2 runs."""
    maxlen = max(lengths.values())
    assert maxlen <= maxbits
    count = [0] * (maxlen + 1)
    for L in lengths.values():
        count[L] += 1
    code, first = 0, {}
    for ln in range(1, maxlen + 1):
        code = (code + count[ln - 1]) << 1
        first[ln] = code
    nxt = dict(first)
    n = 1 << maxbits
    tab = [0] * n
    for sym in sorted(lengths):
        L = lengths[sym]
        start = nxt[L] << (maxbits - L)
        nxt[L] += 1
        for idx in range(start, start + (1 << (maxbits - L))):
            tab[idx] = (sym << 4) | L
    return tab


# 1. kraft_ok ---------------------------------------------------------------
check("kraft/pos-complete", kraft_ok([1, 2, 3, 3]), f"sum={kraft_sum([1,2,3,3])}")
lens10 = [10] * 1024  # 1024 symbols x 10 bits: complete
check("kraft/pos-1024x10", kraft_ok(lens10), f"sum={kraft_sum(lens10)}")
lens_mixed = [2] * 2 + [3] * 2 + [4] * 4  # 1/2+1/4+1/4
check("kraft/pos-mixed", kraft_ok(lens_mixed), f"sum={kraft_sum(lens_mixed)}")
check("kraft/neg-incomplete", not kraft_ok([2, 2]), f"sum={kraft_sum([2,2])}")
check("kraft/neg-oversubscribed", not kraft_ok([1, 1, 1]), f"sum={kraft_sum([1,1,1])}")
check("kraft/neg-empty", not kraft_ok([]), "sum=0")
# float would read 0.9999999999 on long tables; Fraction exact
big = [12] * 4096
check("kraft/pos-4096x12-exact", kraft_ok(big) and kraft_sum(big) == 1, "exact==1")

# 2. lut_runs ---------------------------------------------------------------
lengths = {0: 2, 1: 2, 2: 3, 3: 3, 4: 3, 5: 3}  # complete: .25+.25+.5
assert kraft_ok(lengths.values())
tab = build_canon_lut(lengths, 4)  # 16 entries
b = struct.pack('<%dH' % len(tab), *tab)
p2, nibs, hist = lut_runs(b, 0, len(tab))
print("LUT positive histogram:"); print_lut_hist(hist)
check("lut/pos-pow2runs", p2, f"nibbles={nibs} hist={sorted(hist.items())}")
check("lut/pos-nibbles-valid", all(1 <= x <= 4 for x in nibs), f"{nibs}")
# bigger LUT: 8 symbols len 3 -> 8 entries... use maxbits 11 => 2048 entries
lengths2 = {s: 5 for s in range(32)}  # complete, len 5
tab2 = build_canon_lut(lengths2, 11)
b2 = struct.pack('<%dH' % len(tab2), *tab2)
p2b, nibs2, hist2 = lut_runs(b2, 0, len(tab2))
check("lut/pos-2048", p2b and nibs2 == [5], f"runs={len(hist2)} distinct")
# negative: random u16 table. All runs len 1 (1 is pow2), so firing rule
# needs longest-run > 1: fire = pow2_only AND maxrun > 1 AND nibbles sane.
rnd = bytes(rng.randrange(256) for _ in range(4096))
p2n, nibsn, histn = lut_runs(rnd, 0, 2048)
check("lut/neg-random", not (p2n and max(histn) > 1), f"maxrun={max(histn)}")
check("lut/pos-longrun", max(hist) > 1, f"maxrun={max(hist)}")

# 3. find_permutations ------------------------------------------------------
noise_hi = bytes(rng.randrange(40, 256) for _ in range(300))
perm = list(range(19))
rng.shuffle(perm)  # 19 distinct bytes < 40, not deflate order
assert perm != list(DEF_BL_ORDER)
buf = noise_hi[:100] + bytes(perm) + noise_hi[100:]
hits = find_permutations(buf)
found = [h for h in hits if h[0] == 100 and h[1] == 19 and h[2] == perm]
check("perm/pos-found", len(found) == 1, f"hits={[(o,l) for o,l,_ in hits]}")
neg = bytes(rng.randrange(40, 256) for _ in range(2000))
check("perm/neg-highbytes", find_permutations(neg) == [], "no runs")
# short run below lo ignored
buf2 = bytes([200]) * 50 + bytes([1, 2, 3, 4, 5]) + bytes([200]) * 50
check("perm/neg-short", find_permutations(buf2) == [], "len5 < lo8")

# 4. bl_order needle --------------------------------------------------------
buf3 = bytes(rng.randrange(256) for _ in range(500)) + DEF_BL_ORDER + bytes(
    rng.randrange(256) for _ in range(500))
# ensure no accidental second copy
while True:
    o = bl_order_scan(buf3)
    if o == [500]:
        break
    buf3 = bytes(rng.randrange(256) for _ in range(500)) + DEF_BL_ORDER + bytes(
        rng.randrange(256) for _ in range(500))
check("blorder/pos", bl_order_scan(buf3) == [500], f"{bl_order_scan(buf3)}")
neg3 = bytes(rng.randrange(256) for _ in range(5000))
# needle is 19 specific bytes; accidental hit ~impossible; verify silence
check("blorder/neg", bl_order_scan(neg3) == [], f"{bl_order_scan(neg3)[:3]}")

# 5. bucket_scan w=4/2/1 ----------------------------------------------------
def craft_bucket(extras, start=0):
    base, v = [start], start
    for e in extras:
        v += 1 << e
        base.append(v)
    return base

extras = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 22]
base = craft_bucket(extras)  # 21 entries, last ~ 2^22ish
# zero pads: delta 0 breaks runs at both boundaries (0 not pow2)
pad = bytes(64)
blob = pad + struct.pack('<%dI' % len(base), *base) + pad
hits4 = bucket_scan(blob, 0, len(blob), w=4, minrun=8)
inside = [h for h in hits4 if h[0] == 64 and h[1] == len(base)]
check("bucket/pos-w4", len(inside) == 1, f"hits={hits4}")
# w=2: deltas up to 2^8
extras2 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 8]
base2 = craft_bucket(extras2)
blob2 = pad + struct.pack('<%dH' % len(base2), *base2) + pad
hits2 = bucket_scan(blob2, 0, len(blob2), w=2, minrun=8)
inside2 = [h for h in hits2 if h[0] == 64]
check("bucket/pos-w2", len(inside2) == 1, f"hits={hits2}")
# w=1: deltas up to 2^4
extras1 = [0, 0, 1, 1, 2, 2, 3, 3, 4]
base1 = craft_bucket(extras1)
blob1 = pad + bytes(base1) + pad
hits1 = bucket_scan(blob1, 0, len(blob1), w=1, minrun=8)
inside1 = [h for h in hits1 if h[0] == 64]
check("bucket/pos-w1", len(inside1) == 1, f"hits={hits1}")
# negatives: random bytes silent at minrun 8
for w, ln in ((4, 4000), (2, 4000), (1, 4000)):
    rb = bytes(rng.randrange(256) for _ in range(ln))
    h = bucket_scan(rb, 0, len(rb), w=w, minrun=8)
    check(f"bucket/neg-w{w}-random", h == [], f"hits={h[:2]}")
# negative: decreasing deltas rejected (non-decreasing required)
dec = [0, 256, 320, 336, 340, 341]  # deltas 256,64,16,4,1 decreasing
blobd = struct.pack('<%dI' % len(dec), *dec)
check("bucket/neg-decreasing", bucket_scan(blobd, 0, len(blobd), w=4, minrun=3) == [])

# 6. fse_freq_scan -----------------------------------------------------------
freqs = [16] * 256  # sum 4096 = 1<<12
fb = struct.pack('<256H', *freqs)
padb = bytes(rng.randrange(256) for _ in range(600))
fbuf = padb + fb + padb
fh = fse_freq_scan(fbuf, 0, len(fbuf))
at = [h for h in fh if h[0] == 600 and h[1] == 4096]
check("fse/pos-sum4096", len(at) == 1, f"hits={fh}")
# negative random: scan must stay silent
rbig = bytes(rng.randrange(256) for _ in range(4000))
check("fse/neg-random", fse_freq_scan(rbig, 0, len(rbig)) == [])
# negative: wrong sum
wrong = struct.pack('<256H', *([15] * 256))  # sum 3840
check("fse/neg-badsum", fse_freq_scan(wrong, 0, len(wrong)) == [], "sum=3840")

# 7. is_cdf ------------------------------------------------------------------
cdf = [0] * 64 + [512] * 64 + [2048] * 64 + [4096] * 64
check("cdf/pos-4096", is_cdf(cdf), f"last={cdf[-1]}")
check("cdf/neg-hufflike", not is_cdf([0, 4, 8, 12, 1024]), "term 1024 not CDF")
check("cdf/neg-nonmonotonic", not is_cdf([0, 100, 50, 4096]), "decrease")
check("cdf/neg-empty", not is_cdf([]), "empty")
check("cdf/pos-65536", is_cdf([0, 32768, 65536]), "term 2^16")

# 8. is_stretch ---------------------------------------------------------------
ramp = [0] * 4096
for i in range(2048):
    v = -2048 + i  # int16 range
    ramp[i] = v
    ramp[4095 - i] = -v
sb = struct.pack('<4096h', *ramp)
check("stretch/pos-antisym", is_stretch(sb, 0), f"a0={ramp[0]} a4095={ramp[4095]}")
srn = bytes(rng.randrange(256) for _ in range(8192))
check("stretch/neg-random", not is_stretch(srn, 0), "random int16")

# 9. table_sizes ---------------------------------------------------------------
nm = ("0000000000010000 s __sym_a\n"
      "0000000000010010 s __sym_b\n"
      "0000000000010030 s __sym_c\n")
ts = table_sizes(nm, section_end=0x10040)
sizes = {n: s for _, s, _, n in ts}
check("tablesizes/sizes", sizes == {"__sym_a": 16, "__sym_b": 32, "__sym_c": 16},
      f"{sizes}")
check("tablesizes/noclamp-last0", table_sizes(nm)[-1][1] == 0, "last=0 w/o bound")

print()
npass = sum(1 for _, ok in results if ok)
print(f"{npass}/{len(results)} self-tests passed")
sys.exit(0 if npass == len(results) else 1)

"""Independent sigs.py detector run over scratch-post (mine + sibling's, md5-equal)."""
import struct, collections, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH/tmp/re/sigscripts')
import sigs

mine = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/dynverify/v_post_alpha4.bin','rb').read()
sib = open('/Users/mrowlinson/Projects/LZMESH/tmp/re/dynamic/scratch-post.bin','rb').read()
print("len mine/sib:", len(mine), len(sib), "equal:", mine == sib)
b = mine

print("== LUT sweep via sigs.lut_runs (pow2_only + lens 1..15 + nruns>4) ==")
for n in (2048, 4096, 8192):
    w = 2; end = len(b) - n*w
    tested = 0; fires = []; rawpow2 = 0
    for off in range(0, end+1, 16):
        pow2, lens, hist = sigs.lut_runs(b, off, n)
        tested += 1
        if pow2: rawpow2 += 1
        nruns = sum(hist.values())
        if pow2 and lens and min(lens) >= 1 and max(lens) <= 15 and nruns > 4:
            fires.append((off, lens, nruns))
    print(f"n={n}: tested={tested} raw_pow2={rawpow2} FIRES={len(fires)} {fires[:4]}")

print("== bucket via sigs.bucket_scan (pow2 + NON-DECREASING deltas) ==")
for w in (4, 2, 1):
    hits = sigs.bucket_scan(b, 0, len(b), w=w)
    print(f"w={w}: tables={len(hits)}")

print("== FSE full-range via cumsum (same predicate as sigs.fse_freq_scan) ==")
u16 = struct.unpack('<%dH' % (len(b)//2), b)
n = len(u16); cs = [0]*(n+1)
for i, v in enumerate(u16): cs[i+1] = cs[i]+v
for k in (64, 128, 256, 512):
    hits = 0; ex = []
    for j in range(0, n-k):
        s = cs[j+k]-cs[j]
        if s in sigs.FSE_SUMS:
            nz = k - u16[j:j+k].count(0)
            if nz >= 8 and u16[j:j+k].count(0) < k-8:
                hits += 1
                if len(ex) < 3: ex.append((j*2, s, nz))
    print(f"k={k}: FIRES={hits} {ex}")
print("== sigs.fse_freq_scan spot (lo=0,hi=8192) ==")
for k in (64, 128, 256, 512):
    h = sigs.fse_freq_scan(b, 0, 8192, k=k)
    print(f"k={k}: fires={len(h)}")

print("== CDF: maximal non-decreasing u16 runs tested with sigs.is_cdf ==")
runs = []; s = 0
for i in range(n-1):
    if u16[i] > u16[i+1]:
        runs.append((s, i)); s = i+1
runs.append((s, n-1))
runs = [(s, e) for s, e in runs if e-s+1 >= 8]
print(f"runs len>=8: {len(runs)} longest={(max(e-s+1 for s,e in runs) if runs else 0)}")
cdfires = [(s*2, e-s+1) for s, e in runs if sigs.is_cdf(u16[s:e+1])]
print(f"is_cdf FIRES={len(cdfires)} {cdfires[:4]}")

print("== stretch via sigs.is_stretch step 512 ==")
sf = [off for off in range(0, len(b)-8192+1, 512) if sigs.is_stretch(b, off)]
print(f"FIRES={len(sf)} {sf[:4]}")

print("== permutations via sigs.find_permutations ==")
perms = sigs.find_permutations(b)
print(f"candidates={len(perms)}")
for o, l, v in perms[:12]: print(f"  off={o}(0x{o:x}) len={l} {v[:24]}")

print("== bl_order via sigs.bl_order_scan ==")
print("hits:", sigs.bl_order_scan(b))

print("== R3.30 LUT-region u16 run histogram [12..17451] ==")
seg = b[12:17452]
v = struct.unpack('<%dH' % (len(seg)//2), seg)
rr = []; cur, cnt = v[0], 1
for x in v[1:]:
    if x == cur: cnt += 1
    else: rr.append(cnt); cur, cnt = x, 1
rr.append(cnt)
sigs.print_lut_hist(collections.Counter(rr))

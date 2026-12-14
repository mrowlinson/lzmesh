#!/usr/bin/env python3
"""pmine A4 (1): exact shipped-gate fire rates.

Faithful Python replica of lzmesh_pm_gate_pass + window eligibility
([1KiB,8MiB), bare5/9, non-periodic via lzmesh_mt_periodic_p replica)
from lanes/pmirror tip enc-final (2e374a851 port/src/lzmesh_enc.c).
Stock plen w per cell from tip dual TSVs (gate zero-branch ratio test).
Corpus files read read-only from pmirror lane corpus copies.
NO holdout2 paths are opened.
Buckets: small = n<256KiB (ABBA bucket); window = leg-eligibility band.
Reports file% (eligible denom) and byte% (bucket denom).
"""
import os, struct

CORPUS = "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmirror/tmp-api-tmp/work/corpus"
SCRATCH = os.environ.get("PMINE_SCRATCH", "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmine/tmp-api-tmp")
D = os.path.join(SCRATCH, "data")
SMALL = 256 * 1024

def load_plen(name):
    d = {}
    for ln in open(os.path.join(D, name)):
        f = ln.rstrip("\n").split("\t")
        if len(f) >= 9:
            d[(f[0], f[1])] = (int(f[2]), int(f[3]))
    return d

PLEN = {}
for nm in ("fresh-tip.tsv", "heldout-tip.tsv", "census2-v1repro.tsv"):
    PLEN.update(load_plen(nm))

def log2fix(x):
    v = struct.unpack("<Q", struct.pack("<d", x))[0]
    fl = ((v >> 52) & 0x7FF) - 1023
    m = x
    while m >= 2.0: m *= 0.5
    while m < 1.0:
        m *= 2.0; fl -= 1
    y = (m - 1.0) / (m + 1.0); y2 = y * y
    s = 0.0; term = y
    for k in range(12):
        s += term / (2 * k + 1); term *= y2
    return fl + (2.0 * s) * 1.4426950408889634

def periodic(src, n):
    w = n if n < 8192 else 8192
    if w < 2: return False
    pi = [0] * w
    for i in range(1, w):
        j = pi[i - 1]
        while j > 0 and src[i] != src[j]: j = pi[j - 1]
        if src[i] == src[j]: j += 1
        pi[i] = j
    p = w - pi[w - 1]
    if p == 0 or p * 2 > n: return False
    lim = n if n < 256 * 1024 else 256 * 1024
    if lim > w and src[w:lim] != src[w - p:lim - p]: return False
    if n <= 256 * 1024: return True  # full range already verified above
    step = n // 65536
    if step < 1: step = 1
    s0 = step // 2
    if s0 < p: s0 = p
    i = s0
    while i + p <= n:
        if src[i] != src[i - p]: return False
        i += step
    return True

def gate_pass(src, n, w):
    if n < 136: return 0
    stride = n >> 11
    if stride < 1: stride = 1
    stride |= 1
    cnt = [0] * 256; zeros = printable = nsamp = 0
    i = stride // 2
    while i < n:
        c = src[i]; cnt[c] += 1; nsamp += 1
        if c == 0: zeros += 1
        elif 32 <= c < 127: printable += 1
        i += stride
    if nsamp == 0: return 0
    distinct = sum(1 for c in cnt if c)
    if distinct < 48: return 0
    sent = 0.0
    for c in cnt:
        if c:
            sent += (c / nsamp) * log2fix(nsamp / c)
    szf_low = zeros * 50 <= nsamp
    sprt_high = printable * 20 >= nsamp * 11
    WW = 80; NW = 24
    if NW > n // WW: NW = n // WW
    if NW == 0: NW = 1
    if WW > n: WW = n
    tab = {}
    hits8 = hits16 = tot = 0
    for widx in range(NW):
        base = (widx * (n - WW)) // (NW - 1) if NW > 1 else 0
        if WW < 8: break
        for o in range(0, WW - 7):
            pi = base + o
            x = int.from_bytes(src[pi:pi + 8], "little")
            h = ((x * 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF)
            h ^= h >> 29
            tot += 1
            e = tab.get(h & 32767)
            if e is not None and e[0] == h and e[1] + 8 <= n and src[e[1]:e[1] + 8] == src[pi:pi + 8]:
                hits8 += 1
                if pi + 16 <= n and e[1] + 16 <= n and src[e[1] + 8:e[1] + 16] == src[pi + 8:pi + 16]:
                    hits16 += 1
            tab[h & 32767] = (h, pi)
    if tot == 0: return 0
    if hits8 * 1000 < tot * 4: return 0
    if hits8 * 10 > tot * 9: return 0
    if hits16 == 0 and not (zeros * 10 >= nsamp and w * 20 <= n * 3): return 0
    if szf_low and sprt_high and sent >= 6.5: return 0
    return 1

SRC_DIRS = {"fresh": "fresh", "heldout": "heldout", "census": "census2"}
results = []  # (src, tag, lvl, n, w, eligible, fired)
for src_name, sub in SRC_DIRS.items():
    cdir = os.path.join(CORPUS, sub)
    for tag in sorted(os.listdir(cdir)):
        path = os.path.join(cdir, tag)
        if not os.path.isfile(path): continue
        data = open(path, "rb").read()
        n = len(data)
        per = periodic(data, n) if 1024 <= n < 8 * 1024 * 1024 else False
        elig = (1024 <= n < 8 * 1024 * 1024) and not per
        for lvl in ("e09", "e05"):
            tw = PLEN.get((tag, lvl))
            w = tw[1] if tw else n
            fired = gate_pass(data, n, w) if elig else 0
            results.append((src_name, tag, lvl, n, w, elig, fired))
    print(f"{src_name}: corpus files processed")

def bucket(label, sel):
    sub = [r for r in results if sel(r)]
    if not sub: return
    elig = [r for r in sub if r[5]]
    fires = [r for r in sub if r[6]]
    fb = sum(r[3] for r in fires); tb = sum(r[3] for r in sub)
    eb = sum(r[3] for r in elig)
    print(f"{label:34s} files={len(sub):4d} elig={len(elig):4d} fire_files={len(fires):4d} "
          f"file%_elig={100.0*len(fires)/max(len(elig),1):5.1f} file%_bucket={100.0*len(fires)/max(len(sub),1):5.1f} "
          f"byte%_bucket={100.0*fb/max(tb,1):5.1f} byte%_elig={100.0*fb/max(eb,1):5.1f}")

print("\n== exact gate fire rates ==")
for lvl in ("e09", "e05"):
    for src_name in ("fresh", "heldout", "census"):
        bucket(f"{lvl} {src_name} <256K", lambda r, s=src_name, l=lvl: r[0] == s and r[2] == l and r[3] < SMALL)
    bucket(f"{lvl} tuning(fresh+held)<256K", lambda r, l=lvl: r[0] in ("fresh", "heldout") and r[2] == l and r[3] < SMALL)
    bucket(f"{lvl} combined<256K", lambda r, l=lvl: r[2] == l and r[3] < SMALL)
    for src_name in ("fresh", "census"):
        bucket(f"{lvl} {src_name} all-sizes", lambda r, s=src_name, l=lvl: r[0] == s and r[2] == l)
print(f"\ntotal cells={len(results)} (files x2 levels; census corpus unique files only)")

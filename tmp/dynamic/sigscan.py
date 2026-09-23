import struct, collections, sys

def lut_runs_from_vals(v):
    runs, cur, cnt = [], v[0], 1
    for x in v[1:]:
        if x == cur: cnt += 1
        else: runs.append(cnt); cur, cnt = x, 1
    runs.append(cnt)
    hist = collections.Counter(runs)
    pow2_only = all((r & (r-1)) == 0 for r in runs)
    lens = set(x & 0xF for x in v)
    return pow2_only, sorted(lens), hist, len(runs)

def sweep_lut(b, ns=(2048, 4096, 8192), step=16, lo=0, hi=65536):
    print('== LUT sweep (u16 packed (sym<<4)|len) ==')
    for n in ns:
        w = 2; end = min(hi, len(b)) - n*w
        if end <= lo:
            print(f'n={n}: extent too small, SKIP'); continue
        tested = 0; fire = []
        for off in range(lo, end+1, step):
            v = struct.unpack_from('<%dH' % n, b, off)
            if any((x & 0xF) == 0 or (x & 0xF) > 15 for x in v):
                tested += 1; continue
            pow2, lens, hist, nruns = lut_runs_from_vals(v)
            tested += 1
            if pow2 and max(lens) <= 15 and nruns > 4:
                fire.append((off, lens, hist))
        print(f'n={n}: tested={tested} step={step} FIRES={len(fire)}')
        for off, lens, hist in fire[:6]:
            print(f'  FIRE off={off}(0x{off:x}) lens={lens} hist={sorted(hist.items())[:16]}')

def bucket_scan(b, w, fmt, minrun=8):
    n = len(b)//w
    vals = struct.unpack_from('<%d%s' % (n, fmt), b, 0)
    out = []
    run, start = 0, 0
    for i in range(n-1):
        d = vals[i+1]-vals[i]
        if d > 0 and (d & (d-1)) == 0:
            if run == 0: start = i
            run += 1
        else:
            if run >= minrun: out.append((start*w, run+1, vals[start], vals[start+run]))
            run = 0
    if run >= minrun: out.append((start*w, run+1, vals[start], vals[start+run]))
    return out

def sweep_buckets(b):
    print('== bucket sweep (base[i+1]-base[i] pow2, non-decr deltas) ==')
    for w, fmt in ((4, 'I'), (2, 'H'), (1, 'B')):
        hits = bucket_scan(b, w, fmt)
        print(f'w={w}: tables={len(hits)}')
        for off, cnt, first, last in hits[:10]:
            print(f'  off={off}(0x{off:x}) entries={cnt} first={first} last={last}')

def fse_freq_sweep(b, ks=(64, 128, 256, 512)):
    print('== FSE freq-sum sweep (expect NO fire) ==')
    u16 = struct.unpack_from('<%dH' % (len(b)//2), b, 0)
    n = len(u16)
    cs = [0]*(n+1)
    for i, v in enumerate(u16):
        cs[i+1] = cs[i]+v
    targ = (1<<8, 1<<10, 1<<12, 1<<14, 1<<16)
    for k in ks:
        hits = 0; ex = []
        for j in range(0, n-k):
            s = cs[j+k]-cs[j]
            if s in targ:
                nz = k - u16[j:j+k].count(0)
                if nz >= 8 and u16[j:j+k].count(0) < k-8:
                    hits += 1
                    if len(ex) < 4: ex.append((j*2, s, nz))
        print(f'k={k}: FIRES={hits} {ex}')

def cdf_sweep(b):
    print('== CDF sweep (monotonic run ending 4096/65536, expect NO fire) ==')
    u16 = struct.unpack_from('<%dH' % (len(b)//2), b, 0)
    best = 0; bend = None
    run = 1
    for i in range(len(u16)-1):
        if u16[i] <= u16[i+1]: run += 1
        else:
            if run > best and u16[i] in (1<<12, 1<<14, 1<<16):
                best, bend = run, (i, u16[i])
            run = 1
    print(f'longest monotonic run ending at 4096/65536: len={best} end={bend}')
    run = 1; mx = 0
    for i in range(len(u16)-1):
        if u16[i] <= u16[i+1]: run += 1
        else: mx = max(mx, run); run = 1
    print(f'longest monotonic run anywhere: {max(mx, run)}')

def rangecoder_scan(b):
    print('== range-coder 1024-init sweep (expect NO fire) ==')
    u16 = struct.unpack_from('<%dH' % (len(b)//2), b, 0)
    c = u16.count(1024)
    best = cur = 0
    for v in u16:
        cur = cur+1 if v == 1024 else 0
        best = max(best, cur)
    print(f'u16==1024 count={c}/32768 longest_run={best}')

def stretch_sweep(b):
    print('== stretch antisymmetry sweep (expect NO fire) ==')
    best = (0, None)
    for off in range(0, len(b)-8192+1, 512):
        a = struct.unpack_from('<4096h', b, off)
        ok = sum(1 for i in range(2048) if abs(a[i]+a[4095-i]) <= 1)
        if ok > best[0]: best = (ok, off)
    print(f'best antisymmetric pairs={best[0]}/2048 at off={best[1]} (fire needs 4096/4096)')

def perm_scan(b, lo=8, hi=40):
    print('== permutation sweep (distinct bytes <40, len>=8) ==')
    out, i, n = [], 0, len(b)
    while i < n-lo:
        j, seen = i, set()
        while j < n and b[j] < hi and b[j] not in seen:
            seen.add(b[j]); j += 1
        if j-i >= lo:
            out.append((i, j-i, list(b[i:j]))); i = j
        else: i += 1
    print(f'candidates={len(out)}')
    for o, l, v in out[:12]:
        print(f'  off={o}(0x{o:x}) len={l} {v[:24]}')

if __name__ == '__main__':
    path = sys.argv[1]
    b = open(path, 'rb').read()
    print(f'file={path} len={len(b)}')
    sweep_lut(b)
    sweep_buckets(b)
    fse_freq_sweep(b)
    cdf_sweep(b)
    rangecoder_scan(b)
    stretch_sweep(b)
    perm_scan(b)

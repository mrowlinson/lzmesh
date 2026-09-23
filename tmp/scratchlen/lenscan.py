#!/usr/bin/env python3
"""lenscan.py — own lengths-array isolation scanner (re-derived from 03 S6.4 + VERDICT3 method).
Usage: python3 lenscan.py <post.bin> [label]
- diff stats vs 0xA5 poison
- sliding 256-entry windows (step 1): gate all values <=15, Kraft-exact (int + Fraction confirm)
- secondary 248-entry scan
- surrounding bytes: hex context, +1 ramps, distinct-byte perms (03 S6.4 find_permutations)
"""
import sys
import collections
from fractions import Fraction

POISON = 0xA5


def kraft_int(lens):
    nz = [L for L in lens if L]
    if not nz:
        return False
    M = max(nz)
    return sum(1 << (M - L) for L in nz) == (1 << M)


def kraft_frac(lens):
    return sum((Fraction(1, 1 << L) for L in lens if L), Fraction(0)) == 1


def scan_kraft(post, wlen):
    """Step-1 sliding scan. Returns list of (offset, maxlen, nonzero, hist)."""
    n = len(post)
    out = []
    for o in range(n - wlen + 1):
        mx = 0
        nz = 0
        ok = True
        # single pass with early exit on value > 15
        for i in range(o, o + wlen):
            v = post[i]
            if v > 15:
                ok = False
                break
            if v:
                nz += 1
                if v > mx:
                    mx = v
        if not ok or nz == 0:
            continue
        win = post[o:o + wlen]
        if kraft_int(win):
            hist = collections.Counter(win)
            out.append((o, mx, nz, hist))
    return out


def find_permutations(b, lo=8, hi=40):
    out, i, n = [], 0, len(b)
    while i < n - lo:
        j, seen = i, set()
        while j < n and b[j] < hi and b[j] not in seen:
            seen.add(b[j])
            j += 1
        if j - i >= lo:
            out.append((i, j - i, list(b[i:j])))
            i = j
        else:
            i += 1
    return out


def find_ramps(b, lo, hi, minlen=8):
    """Maximal runs with b[i+1]==b[i]+1 inside [lo,hi)."""
    out = []
    i = lo
    while i < hi - 1:
        if b[i + 1] == b[i] + 1:
            s = i
            while i + 1 < hi and b[i + 1] == b[i] + 1:
                i += 1
            ln = i - s + 1
            if ln >= minlen:
                out.append((s, ln, b[s], b[i]))
            i += 1
        else:
            i += 1
    return out


def hexline(b, o, ln=64):
    return ' '.join(f'{x:02x}' for x in b[o:o + ln])


def main():
    path, label = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
    post = open(path, 'rb').read()
    assert len(post) == 65536, len(post)
    nchanged = sum(1 for x in post if x != POISON)
    idx = [i for i, x in enumerate(post) if x != POISON]
    if idx:
        lo, hi = idx[0], idx[-1]
        runs = 1
        for a, b in zip(idx, idx[1:]):
            if b != a + 1:
                runs += 1
    else:
        lo = hi = -1
        runs = 0
    print(f'== {label}: nchanged={nchanged} extent=[{lo}..{hi}] runs={runs}')

    c256 = scan_kraft(post, 256)
    print(f'-- 256-scan Kraft-exact windows: {len(c256)}')
    for (o, mx, nz, hist) in c256:
        win = list(post[o:o + 256])
        print(f'   off={o} maxlen={mx} nonzero={nz} '
              f'hist={dict(sorted(hist.items()))} frac={kraft_frac(win)}')

    c248 = scan_kraft(post, 248)
    print(f'-- 248-scan Kraft-exact windows: {len(c248)}')
    for (o, mx, nz, hist) in c248[:10]:
        print(f'   off={o} maxlen={mx} nonzero={nz}')

    for (o, mx, nz, hist) in c256:
        a0 = max(0, o - 512)
        a1 = min(len(post), o + 256 + 512)
        print(f'-- context off={o}: pre64=[{hexline(post, max(0, o - 64), 64)}]')
        print(f'-- context off={o}: arr0-63=[{hexline(post, o, 64)}]')
        print(f'-- context off={o}: arr192-255=[{hexline(post, o + 192, 64)}]')
        print(f'-- context off={o}: post64=[{hexline(post, o + 256, 64)}]')
        ramps = find_ramps(post, a0, a1)
        print(f'-- ramps in [{a0}..{a1}): {len(ramps)}')
        for (s, ln, f, t) in ramps:
            print(f'   ramp off={s} len={ln} {f}..{t}')
        perms = [p for p in find_permutations(post) if p[0] + p[1] >= a0 and p[0] <= a1]
        print(f'-- perms near [{a0}..{a1}): {len(perms)}')
        for (s, ln, vals) in perms:
            print(f'   perm off={s} len={ln} vals={vals}')


if __name__ == '__main__':
    main()

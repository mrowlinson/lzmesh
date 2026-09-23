"""03 section 6 entropy-coder signature detectors.

Pure stdlib. Operates on caller-supplied bytes only.
NOT run against Apple binary by this track (sibling does that).
Reference: docs/03-clean-room-re.md section 6.
"""

import collections
import struct
from fractions import Fraction

# --- Signature A: canonical Huffman --------------------------------------

DEF_BL_ORDER = bytes([16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15])


def kraft_ok(lens):
    """Exact Kraft equality. True iff sum(2^-L) == 1 over nonzero lengths."""
    return sum((Fraction(1, 1 << L) for L in lens if L), Fraction(0)) == 1


def kraft_sum(lens):
    """Exact Kraft sum as Fraction (for reporting measured value)."""
    return sum((Fraction(1, 1 << L) for L in lens if L), Fraction(0))


def lut_runs(b, off, n, fmt='<H'):
    """Fast-decode LUT run test. Returns (pow2_only, sorted_low_nibbles, hist)."""
    w = struct.calcsize(fmt)
    v = [struct.unpack_from(fmt, b, off + i * w)[0] for i in range(n)]
    runs, cur, cnt = [], v[0], 1
    for x in v[1:]:
        if x == cur:
            cnt += 1
        else:
            runs.append(cnt)
            cur, cnt = x, 1
    runs.append(cnt)
    hist = collections.Counter(runs)
    pow2_only = all((r & (r - 1)) == 0 for r in runs)
    lens = sorted(set(x & 0xF for x in v))
    return pow2_only, lens, hist


def print_lut_hist(hist, top=16):
    """Print run-length histogram. R3.30: report histogram, not boolean."""
    for runlen, count in sorted(hist.items()):
        print(f"  runlen {runlen:6d} x {count:6d}")
    print(f"  distinct run lengths: {len(hist)}")


def find_permutations(b, lo=8, hi=40):
    """Runs where every byte distinct and < hi. Candidate alphabet orders."""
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


def bl_order_scan(b):
    """Locate deflate bl_order needle occurrences. Returns offset list."""
    out, i = [], -1
    while True:
        i = b.find(DEF_BL_ORDER, i + 1)
        if i < 0:
            return out
        out.append(i)


# --- Signature B: LZ match-offset bucket tables ---------------------------

def _is_pow2(d):
    return d > 0 and (d & (d - 1)) == 0


def bucket_scan(b, base_off, end_off, w=4, minrun=8):
    """Sweep for base[] with pow2 non-decreasing deltas. Widths 1/2/4 (R3.27).

    Returns list of (file_off, entries, first, last) hits; also prints.
    """
    if w == 4:
        fmt, mod = '<I', 1 << 32
    elif w == 2:
        fmt, mod = '<H', 1 << 16
    elif w == 1:
        fmt, mod = '<B', 1 << 8
    else:
        raise ValueError("width must be 1, 2 or 4")
    n = (end_off - base_off) // w
    if n < 2:
        return []
    vals = list(struct.unpack_from('<%d%s' % (n, fmt[1]), b, base_off))
    hits, run, start = [], 0, 0
    prev_d = None
    for i in range(n - 1):
        d = (vals[i + 1] - vals[i]) % mod
        ok = _is_pow2(d) and (prev_d is None or d >= prev_d)
        if ok:
            if run == 0:
                start = i
            run += 1
            prev_d = d
        else:
            if run >= minrun:
                hits.append((base_off + start * w, run + 1, vals[start], vals[start + run]))
            run, prev_d = 0, None
            # re-seed: current delta alone may start a run
            if _is_pow2(d):
                start, run, prev_d = i, 1, d
    if run >= minrun:
        hits.append((base_off + start * w, run + 1, vals[start], vals[start + run]))
    for off, entries, first, last in hits:
        print(f"bucket table w={w} {off:#x} entries {entries} first {first} last {last}")
    return hits


# --- Signature C: FSE / tANS ----------------------------------------------

FSE_SUMS = (1 << 8, 1 << 10, 1 << 12, 1 << 14, 1 << 16)


def fse_freq_scan(b, lo, hi, k=256):
    """Killer test: freq block of k u16 summing to exactly 1<<L."""
    hits = []
    for off in range(lo, hi - k * 2, 2):
        v = struct.unpack_from('<%dH' % k, b, off)
        s = sum(v)
        if s in FSE_SUMS and v.count(0) < k - 8:
            hits.append((off, s, k - v.count(0)))
            print(f"{off:#x} sum {s} nonzero {k - v.count(0)}")
    return hits


# --- Signature D: rANS ----------------------------------------------------

CDF_TERMS = (1 << 12, 1 << 14, 1 << 16)


def is_cdf(a):
    """Monotonic non-decreasing, terminates at 4096/16384/65536."""
    return (len(a) > 0
            and all(a[i] <= a[i + 1] for i in range(len(a) - 1))
            and a[-1] in CDF_TERMS)


# --- Signature F: context mixing ------------------------------------------

def is_stretch(b, off):
    """4096 x int16 antisymmetric about midpoint (slack 1)."""
    a = struct.unpack_from('<4096h', b, off)
    return all(abs(a[i] + a[4095 - i]) <= 1 for i in range(4096))


# --- Section 5: table attribution -----------------------------------------

def table_sizes(nm_text, section_end=None):
    """Parse `nm -an` data-symbol lines; sizes = dist to next symbol.

    section_end: clamp last symbol (no successor). Returns
    list of (addr, size, type, name) sorted by addr.
    """
    rows = []
    for line in nm_text.splitlines():
        p = line.split()
        if len(p) < 3:
            continue
        try:
            a = int(p[0], 16)
        except ValueError:
            continue
        rows.append((a, p[1], p[2]))
    rows.sort()
    out = []
    for i, (a, t, n) in enumerate(rows):
        if i + 1 < len(rows):
            size = rows[i + 1][0] - a
        elif section_end is not None:
            size = section_end - a
        else:
            size = 0
        out.append((a, size, t, n))
    return out

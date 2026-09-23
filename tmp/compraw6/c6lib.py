"""c6lib: pure-python sea gen + 3-mer scan. No encoder contact."""
import random

TOTAL = 8192
P = 2000
SEEDS = [100, 101, 102, 103]  # blind fresh (COMPRAW5 used 0xC0FFEE, 0x1)
SIZES = [38, 39, 40, 41, 42, 46, 47, 48]
ABL = 0x41


def gen_sea(seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(TOTAL))


def gen_input(seed, S):
    b = bytearray(gen_sea(seed))
    b[P:P + S] = bytes([ABL]) * S
    return bytes(b)


def overlaps_island(pos, S):
    return pos < P + S and pos + 3 > P


def fwd_matchlen(d, i, j):
    n = len(d)
    L = 0
    while j + L < n and d[i + L] == d[j + L]:
        L += 1
    return L


def scan_input(d, S):
    """Return (down_cands, up_pairs, wide_notes). Pure bytes, no encoder."""
    n = len(d)
    end = P + S
    pos_of = {}
    for p in range(n - 2):
        k = d[p:p + 3]
        if k == b'\x41\x41\x41':
            continue
        pos_of.setdefault(k, []).append(p)
    down_cands = []  # (mer, src, dst, dist, mlen, count)
    up_pairs = []
    wide = []  # matchlen>3 downstream notes
    for k, ps in pos_of.items():
        if len(ps) < 2:
            continue
        out = [p for p in ps if not overlaps_island(p, S)]
        if len(out) < 2:
            continue
        # consecutive pairs in sorted order (adjacent occurrences)
        for a, bpos in zip(out, out[1:]):
            ml = fwd_matchlen(d, a, bpos)
            if bpos >= end:
                if ml == 3:
                    down_cands.append((k, a, bpos, bpos - a, ml, len(ps)))
                elif ml > 3:
                    wide.append((k, a, bpos, bpos - a, ml, len(ps)))
            elif bpos + 3 <= P and ml >= 3:
                up_pairs.append((k, a, bpos, bpos - a, ml, len(ps)))
    down_cands.sort(key=lambda t: t[2])
    up_pairs.sort(key=lambda t: t[2])
    wide.sort(key=lambda t: t[2])
    return down_cands, up_pairs, wide

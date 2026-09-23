"""gen_cells.py (own code). builds crafted filter-edge inputs.
background: period-Q distinct-byte pattern. each cell: L planted bytes at
pos0 and posD=D later; h12 crafted equal (L3 via search; L4/5 automatic);
cell H* unique per input and disjoint from background h12 set.
usage: python3 gen_cells.py <outdir>
writes: q16.bin q15.bin manifest.txt
"""
import os
import struct
import sys

MUL = 0x3779B100


def h12_of_word8(w8):
    return ((w8 & 0xFFFFFFFF) * MUL) & 0xFFFFFFFF00000000 and (((w8 & 0xFFFFFFFF) * MUL) & 0xFFFFFFFF) >> 20


def h12(b0, b1, b2, b3):
    u = b0 | (b1 << 8) | (b2 << 16) | (b3 << 24)
    return ((u * MUL) & 0xFFFFFFFF) >> 20


def build(Q, bins, K, seed):
    # distinct-byte pattern of period Q (bytes 0x10.. avoid 0x00/0xff extremes? any distinct ok)
    PAT = bytes(0x20 + ((i * 37 + 11) % 200) for i in range(Q))
    assert len(set(PAT)) == Q
    # background h12 set (words at each phase)
    bg_h = set()
    for ph in range(Q):
        w = bytes(PAT[(ph + i) % Q] for i in range(8))
        bg_h.add(h12(w[0], w[1], w[2], w[3]))
    # layout cells sequentially; each cell: stride = D + 64
    chunks = []  # (kind, payload)
    total = 0
    plan = []
    for (L, D) in bins:
        assert D % Q != 0, (D, Q)
        for k in range(K):
            plan.append((L, D, total, total + D))
            total += D + 64
    img = bytearray(PAT[i % Q] for i in range(total))
    used_h = set(bg_h)
    cells = []
    for (L, D, p0, pD) in plan:
        # planted bytes: deterministic from (L,D,k)
        seedv = (L * 1000003) ^ (D * 917) ^ (p0 * 31 + 7)
        planted = [(seedv >> (8 * i)) & 0xFF for i in range(max(L, 4))]
        if L == 3:
            # search planted[0:3] for h12(W0)==h12(WD), H* fresh
            w0b3 = img[p0 + 3]
            wDb3 = img[pD + 3]
            assert w0b3 != wDb3
            found = None
            trial = seedv & 0xFFFFFF
            for _ in range(4000000):
                a0, a1, a2 = trial & 0xFF, (trial >> 8) & 0xFF, (trial >> 16) & 0xFF
                if h12(a0, a1, a2, w0b3) == h12(a0, a1, a2, wDb3):
                    hs = h12(a0, a1, a2, w0b3)
                    if hs not in used_h:
                        found = (a0, a1, a2, hs)
                        break
                trial = (trial * 1103515245 + 12345) & 0xFFFFFF
            assert found, (L, D, p0)
            planted[0], planted[1], planted[2], hs = found
        else:
            hs = h12(planted[0], planted[1], planted[2], planted[3])
            assert hs not in used_h, (L, D, p0, hex(hs))
        used_h.add(hs)
        for i in range(L):
            img[p0 + i] = planted[i]
            img[pD + i] = planted[i]
        # verify exact-L coherence + hash equality
        assert img[p0 + L] != img[pD + L], (L, D, p0)
        for i in range(L):
            assert img[p0 + i] == img[pD + i]
        w0 = bytes(img[p0 + i] for i in range(8))
        wD = bytes(img[pD + i] for i in range(8))
        assert h12(w0[0], w0[1], w0[2], w0[3]) == h12(wD[0], wD[1], wD[2], wD[3]) == hs
        cells.append((L, D, p0, pD, hs))
    return bytes(img), cells, PAT, bg_h


def main():
    outdir = sys.argv[1]
    K = 24
    bins16 = [(L, D) for D in (4095, 65535, 1048575) for L in (3, 4, 5)]
    bins15 = [(L, D) for D in (4096, 65536, 1048576) for L in (3, 4, 5)]
    img16, cells16, pat16, bg16 = build(16, bins16, K, 1)
    img15, cells15, pat15, bg15 = build(15, bins15, K, 2)
    open(os.path.join(outdir, "q16.bin"), "wb").write(img16)
    open(os.path.join(outdir, "q15.bin"), "wb").write(img15)
    with open(os.path.join(outdir, "manifest.txt"), "w") as f:
        f.write("q16 len=%d cells=%d bgQ=16 bgh=%s\n" % (len(img16), len(cells16), sorted(bg16)))
        for (L, D, p0, pD, hs) in cells16:
            take = D < (0x1000 if L == 3 else (0x10000 if L == 4 else 0x100000))
            f.write("q16 L=%d D=%d p0=%d pD=%d H=%#x expect=%s\n" % (L, D, p0, pD, hs, "take" if take else "SKIP"))
        f.write("q15 len=%d cells=%d bgQ=15 bgh=%s\n" % (len(img15), len(cells15), sorted(bg15)))
        for (L, D, p0, pD, hs) in cells15:
            take = D < (0x1000 if L == 3 else (0x10000 if L == 4 else 0x100000))
            f.write("q15 L=%d D=%d p0=%d pD=%d H=%#x expect=%s\n" % (L, D, p0, pD, hs, "take" if take else "SKIP"))
    print("q16", len(img16), "cells", len(cells16))
    print("q15", len(img15), "cells", len(cells15))


main()

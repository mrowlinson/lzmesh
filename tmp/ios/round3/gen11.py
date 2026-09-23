#!/usr/bin/env python3
# gen11.py — resmoke11 in-lane vector/mutant generator (no src contact).
# Usage: gen11.py vec <workdir>   — write input vectors under <workdir>/vec/
#        gen11.py mut <workdir>   — write dec mutants under <workdir>/mut/
# Families: M21 tile(bytes(range(p)))[:n]; M22 k-run rep-chain;
# E2a L0 zeros (+u22 sliver remainders); M16 ZA forges (V1/V2 verbatim);
# M26 SHAPE-R12B candidates (u23 interior-G2 / adjacent-lead-shorts);
# M29 E2b-TERM r0-sweep (u28 32B-COMP shapes, 23 + ABC families);
# M30 SHAPE-R12CD (u27 wide-gap rep-chain: 5 COMP pins + G3 flip +
# 6 veto RAWs + 3 m26-veto-hold guards).
import os, struct, sys

def tile(p, n):
    base = bytes(range(p))
    return (base * ((n // p) + 1))[:n]

def w(path, data):
    with open(path, "wb") as f:
        f.write(data)

def w16(v):
    return struct.pack("<H", v)

def w32(v):
    return struct.pack("<I", v)

def forge_v(v2sel, ds):
    f = bytearray(40)
    f[0] = 0x01
    f[1:5] = w32(ds)
    f[5:7] = w16(24)
    f[7:9] = w16(29)
    f[9:14] = bytes([0x41, 0x42, 0x43, 0x44, 0x45])
    f[14:18] = bytes([0xA6, 0x26, 0x26, 0x26])
    f[18], f[19] = ((0x82, 0x18) if v2sel else (0x88, 0x10))
    f[20:24] = bytes([0x00, 0x01, 0x02, 0x03])
    f[24:29] = bytes([0x00, 0x00, 0x00, 0x00, 0x08])
    f[29:31] = w16(0)
    f[31:33] = w16(6)
    f[33:35] = w16(0)
    f[35:37] = w16(5)
    f[37:39] = w16(4)
    f[39] = 0xFF
    return bytes(f)

def forge_flat(v2sel, ds):
    full = forge_v(v2sel, ds)
    f = bytearray(full[:24])
    f[7:9] = w16(24)
    f += full[29:40]
    assert len(f) == 35
    return bytes(f)

def build_want(v2sel):
    o = bytearray([0x41, 0x42] + [0x43] * 33 + [0x44, 0x45])
    o += bytes([0x43, 0x43, 0x44, 0x45, 0x45, 0x45]) if v2sel else bytes([0x43, 0x44, 0x43, 0x44])
    return bytes(o)

def vec(W):
    V = os.path.join(W, "vec"); os.makedirs(V, exist_ok=True)
    w(os.path.join(V, "ascii60.bin"), b"ABCDEFGHIJ" * 6)
    w(os.path.join(V, "empty.bin"), b"")
    w(os.path.join(V, "p2n35.bin"), b"AB" * 17 + b"A")
    w(os.path.join(V, "p7n100.bin"), bytes(range(7)) * 14 + b"\x00\x01")
    for p in range(9, 33):
        w(os.path.join(V, "sufp%02dn100.bin" % p), tile(p, 100))
    w(os.path.join(V, "sufp09n35.bin"), tile(9, 35))
    w(os.path.join(V, "sufp09n36.bin"), tile(9, 36))
    w(os.path.join(V, "sufp32n58.bin"), tile(32, 58))
    w(os.path.join(V, "sufp32n59.bin"), tile(32, 59))
    for n in (21, 22, 100, 258, 259, 300, 4096, 8192, 16384,
              16393, 16394, 16395, 16396, 16397, 16398, 16399,
              22027, 32768, 49153, 49154, 49162, 49163, 49164,
              49165, 49166, 49167, 62880, 62881, 62882, 65535,
              65536, 70000):
        w(os.path.join(V, "zeros%d.bin" % n), b"\x00" * n)
    # M22 SHAPE-R k-run rep-chain
    w(os.path.join(V, "r12p12n24.bin"), b"A" * 12 + b"B" * 12)
    w(os.path.join(V, "r3x10n30.bin"), b"A" * 10 + b"B" * 10 + b"C" * 10)
    w(os.path.join(V, "r12p20n32.bin"), b"A" * 12 + b"B" * 20)
    w(os.path.join(V, "r4x8n32.bin"),
      b"A" * 8 + b"B" * 8 + b"C" * 8 + b"D" * 8)
    # M25 SHAPE-R12 short-bearing k-run rep-chain (u21; letters A.. per run)
    w(os.path.join(V, "r12lead1a.bin"), b"A" + b"B" * 12 + b"C" * 12)
    w(os.path.join(V, "r12lead1b.bin"),
      b"A" + b"B" * 10 + b"C" * 10 + b"D" * 10)
    w(os.path.join(V, "r12lead1c.bin"), b"A" + b"B" * 12 + b"C" * 20)
    w(os.path.join(V, "r12lead1d.bin"),
      b"A" + b"B" * 8 + b"C" * 8 + b"D" * 8 + b"E" * 8)
    w(os.path.join(V, "r12lead2.bin"), b"A" * 2 + b"B" * 12 + b"C" * 12)
    w(os.path.join(V, "r12litsingle.bin"), b"A" * 12 + b"B" + b"C" * 12)
    w(os.path.join(V, "r12single3.bin"), b"A" * 9 + b"B" + b"C" * 9
      + b"D" + b"E" * 9 + b"F" + b"G" * 9)
    # M26 SHAPE-R12B candidates (u23; letters A.. per run)
    w(os.path.join(V, "r12ba.bin"), b"A" + b"B" + b"C" * 12 + b"D" * 12)
    w(os.path.join(V, "r12bb.bin"),
      b"A" * 9 + b"B" * 2 + b"C" * 9 + b"D" * 9)
    w(os.path.join(V, "r12bc.bin"), b"A" * 12 + b"B" + b"C" + b"D" * 12)
    w(os.path.join(V, "r12bd.bin"), b"A" * 12 + b"B" * 2 + b"C" * 20)
    w(os.path.join(V, "r12be.bin"),
      b"A" * 2 + b"B" + b"C" * 12 + b"D" * 12)
    w(os.path.join(V, "r12bf.bin"), b"A" + b"B" + b"C" * 10 + b"D" * 10
      + b"E" * 10)
    w(os.path.join(V, "r12bg.bin"),
      b"A" * 12 + b"B" * 2 + b"C" + b"D" * 12)
    w(os.path.join(V, "r12bh.bin"), b"A" * 10 + b"B" * 2 + b"C" * 10
      + b"D" * 2 + b"E" * 10)
    w(os.path.join(V, "r12bi.bin"), b"A" * 9 + b"B" + b"C" * 2 + b"D" * 9
      + b"E" * 9)
    w(os.path.join(V, "r12bj.bin"), b"A" + b"B" * 2 + b"C" * 12 + b"D" * 12)
    # M27 E2c witness: 6x6 k-run (rlast 6 <10 -> RAW n+6 at 1/5/9)
    w(os.path.join(V, "r6x6n36.bin"), b"A" * 6 + b"B" * 6 + b"C" * 6
      + b"D" * 6 + b"E" * 6 + b"F" * 6)
    # M26 SHAPE-R12B round-2 candidates (u23; bk/bl/bo/bp/bq flip,
    # bm/bn stay RAW n+6 — boundary notes, see IOS-RESMOKE8.md)
    w(os.path.join(V, "r12bk.bin"), b"A" + b"B" + b"C" * 8 + b"D" * 8
      + b"E" * 8 + b"F" * 8)
    w(os.path.join(V, "r12bl.bin"), b"A" + b"B" + b"C" * 12 + b"D" * 20)
    w(os.path.join(V, "r12bm.bin"), b"A" * 8 + b"B" * 2 + b"C" * 8 + b"D" * 8)
    w(os.path.join(V, "r12bn.bin"), b"A" * 12 + b"B" * 2 + b"C" * 12)
    w(os.path.join(V, "r12bo.bin"), b"A" * 12 + b"B" * 2 + b"C" * 12
      + b"D" * 2 + b"E" * 12)
    w(os.path.join(V, "r12bp.bin"), b"A" * 20 + b"B" * 2 + b"C" * 12 + b"D" * 12)
    w(os.path.join(V, "r12bq.bin"), b"A" + b"B" + b"C" * 9 + b"D" * 9 + b"E" * 9)
    # M29 E2b-TERM r0-sweep (u28 shapes: r0 x 0x23 + 3 x AA + 4 x BB;
    # n39/n107 -> 32B COMP, n307 -> 36B COMP at 1/5/9, e00 stays RAW n+6;
    # n19/n27 stay RAW n+6 TIER-veto)
    for r0 in (12, 20, 32, 100, 300):
        w(os.path.join(V, "termn%d.bin" % (r0 + 7)),
          b"\x23" * r0 + b"\xaa" * 3 + b"\xbb" * 4)
    # M29 T5 B ABC family (32 x 0x41 + 3 x 0x42 + 4 x 0x43 -> 32B COMP)
    w(os.path.join(V, "termABCn39.bin"),
      b"\x41" * 32 + b"\x42" * 3 + b"\x43" * 4)
    # M30 SHAPE-R12CD COMP pins (u27; x e01/e05/e09 byte-identical,
    # sizes from test_m30_shaper12cd.c EXP pins, e00 stays RAW n+6)
    w(os.path.join(V, "cdA1n33.bin"), b"X" + b"Y" + b"Z" + b"A" * 30)
    w(os.path.join(V, "cdBn35.bin"),
      b"A" * 20 + b"X" + b"Y" + b"Z" + b"B" * 12)
    w(os.path.join(V, "cdCn36.bin"),
      b"X" + b"A" * 20 + b"Y" + b"Z" + b"W" + b"B" * 12)
    w(os.path.join(V, "cdLRn33.bin"),
      b"X" + b"Y" + b"Z" + b"A" * 10 + b"B" * 10 + b"C" * 10)
    w(os.path.join(V, "cdEn315.bin"),
      b"A" * 300 + b"X" + b"Y" + b"Z" + b"B" * 12)
    # M30 flip cell (m26 veto interior-G3-12 -> COMP 30B, EXP_G3_12)
    w(os.path.join(V, "cdG3n31.bin"),
      b"A" * 14 + b"X" + b"Y" * 2 + b"B" * 14)
    # M30 SHAPE-R12CD vetoes (u27; RAW n+6 x e01/e05/e09)
    w(os.path.join(V, "cdvTIERn15.bin"), b"X" + b"Y" + b"Z" + b"A" * 12)
    w(os.path.join(V, "cdvHUFn42.bin"),
      bytes(range(0x42, 0x4e)) + b"A" * 30)
    w(os.path.join(V, "cdvREM8n31.bin"),
      b"A" * 20 + b"X" + b"Y" + b"Z" + b"B" * 8)
    w(os.path.join(V, "cdvREM9n32.bin"),
      b"X" + b"Y" + b"Z" + b"A" * 10 + b"B" * 10 + b"C" * 9)
    w(os.path.join(V, "cdvTRn15.bin"), b"A" * 12 + b"X" + b"Y" + b"Z")
    w(os.path.join(V, "cdvTR2n35.bin"),
      b"X" + b"Y" + b"Z" + b"A" * 30 + b"B" * 2)
    # m26-veto-hold guards (stay RAW n+6 despite R12C/D close)
    w(os.path.join(V, "cdvG3111n27.bin"),
      b"A" * 12 + b"X" + b"Y" + b"Z" + b"B" * 12)
    w(os.path.join(V, "cdvL3111n27.bin"),
      b"X" + b"Y" + b"Z" + b"A" * 12 + b"B" * 12)
    w(os.path.join(V, "cdvL312n27.bin"),
      b"X" + b"Y" * 2 + b"A" * 12 + b"B" * 12)
    # M16 ZA forges (V1/V2 verbatim + flats + sb>0 refuse variant)
    Z = os.path.join(W, "za"); os.makedirs(Z, exist_ok=True)
    w(os.path.join(Z, "v1.bin"), forge_v(0, 41))
    w(os.path.join(Z, "v2.bin"), forge_v(1, 43))
    w(os.path.join(Z, "v1flat.bin"), forge_flat(0, 41))
    w(os.path.join(Z, "v2flat.bin"), forge_flat(1, 43))
    sb8 = bytearray(forge_flat(0, 41)); sb8[20] = 0x08
    w(os.path.join(Z, "v1flat_sb8.bin"), bytes(sb8))
    w(os.path.join(Z, "want_v1.bin"), build_want(0))
    w(os.path.join(Z, "want_v2.bin"), build_want(1))
    # M28 T5b oracle-32B pin (n39 e05 true E2b packing; port decodes exact)
    w(os.path.join(Z, "term_o32.bin"), bytes.fromhex(
        "0127000000" "15001500" "23aaaaaabbbbbbbb" "07c0" "1604"
        "00000200020008000000" "ff"))
    print("vec done")

def mut(W):
    # needs roundtrip .enc files already present in W (from SUF/M12/run22 runs)
    M = os.path.join(W, "mut"); os.makedirs(M, exist_ok=True)
    srcs = [("p9n36e05", os.path.join(W, "sufp09n36e05.enc")),
            ("z62881e00", os.path.join(W, "z62881.enc")),
            ("p2n35e05", os.path.join(W, "p2n35.enc"))]
    n = 0
    for name, enc in srcs:
        with open(enc, "rb") as f:
            d = f.read()
        L = len(d)
        assert L > 4, (name, L)
        cuts = sorted(set([0, 1, 2, 3, 4, 5, 8, 12, 16, 20, 24, 28, 32, L - 2, L - 1]))
        cuts = [c for c in cuts if 0 <= c < L]
        for c in cuts:
            w(os.path.join(M, "%s_tr%02d.bin" % (name, c)), d[:c])
            n += 1
        for pos in (0, L // 2, L - 1):
            b = bytearray(d); b[pos] ^= 0xFF
            w(os.path.join(M, "%s_fl%02d.bin" % (name, pos)), bytes(b))
            n += 1
    # ZA unused-nonempty: run22 e05 base (23B tag 01) + 5B valid lanes
    with open(os.path.join(W, "run22e05.enc"), "rb") as f:
        base = f.read()
    assert len(base) == 23 and base[0] == 0x01, (len(base), base[:1])
    mut28 = bytearray(base[:12])
    mut28[7:9] = w16(17)
    mut28 += bytes([0x00, 0x00, 0x00, 0x00, 0x08])
    mut28 += base[12:]
    assert len(mut28) == 28
    Z = os.path.join(W, "za")
    w(os.path.join(Z, "unused.bin"), bytes(mut28))
    ib0 = bytearray(mut28); ib0[16] = 0x00
    w(os.path.join(Z, "unused_ib0.bin"), bytes(ib0))
    print("mut done: %d" % n)

if __name__ == "__main__":
    assert len(sys.argv) == 3 and sys.argv[1] in ("vec", "mut")
    (vec if sys.argv[1] == "vec" else mut)(sys.argv[2])

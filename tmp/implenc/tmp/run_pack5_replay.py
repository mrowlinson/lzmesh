#!/usr/bin/env python3
"""pack5 Task-2 COUNT-REPLAY: Q10 goldens folded as checks.
Throwaway runner (uncommitted). Enc untouched, no enc import.
Bytes from Q10-ANSWERS only. Exit 0 = all replay green."""
import sys

FAILS = []
def ck(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else " :: " + detail))
    if not cond:
        FAILS.append(name)

def u16le(b): return b[0] | (b[1] << 8)
def u32le(b): return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)
def modes4(m): return ((m >> 0) & 7, (m >> 3) & 7, (m >> 6) & 7, (m >> 9) & 7)

# ---- goldens (Q10-ANSWERS hex) ----
# d17: Q10-ANSWERS prints 48 nibbles (24B) vs outlen 23 -> erratum,
# one extra 00 nibble-pair in lit/tok/len run. Corrected 23B form
# below (lit 00, tok 07, len-extra 26), matching its own field split.
G = {
 "d06": (22, "01160000000c000c0041070c49000100010001000000ff"),
 "d17": (48, "01" + "30000000" + "0c00" + "0c00" + "00" + "07" + "26"
              + "4900" + "0100" + "0100" + "0100" + "0000" + "ff"),
 "e5": (510, "01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff"),
 "f1": (512, "01000200001200120041427fffdd0100000108020100050002000100ff"),
 "f2": (512, "01000200001500150041424344ff00ffdb0100000308020100060004000100ff"),
 "f3": (512, "010002000021002600000102030405060708090a0b0c0d0e0fff0cffcf0100000f020100000808020100060010000100ff"),
 "f4": (512, "01000200000e000e0041420747f640000200020002000000ff"),
 "g1": (512, "01000200000d011201000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdddedfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfefffffcdf2f200100000808020100020000010100ff"),
 "g2": (2048, "010008000011011601000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdddedfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfefffffcffdf0600002f200100000808020100060000010100ff"),
}
EXP = {  # vec: (outlen, modes, tc, lc, litc, dc, bo, fo)
 "d06": (23, 0x0049, 1, 1, 1, 0, 12, 12),
 "d17": (23, 0x0049, 1, 1, 1, 0, 12, 12),
 "e5": (80, 0x0008, 2, 8, 44, 2, 64, 69),
 "f1": (29, 0x0208, 1, 5, 2, 1, 18, 18),
 "f2": (32, 0x0208, 1, 6, 4, 1, 21, 21),
 "f3": (49, 0x0208, 1, 6, 16, 1, 33, 38),
 "f4": (25, 0x0040, 2, 2, 2, 0, 14, 14),
 "g1": (285, 0x0208, 1, 2, 256, 1, 269, 274),
 "g2": (289, 0x0208, 1, 6, 256, 1, 273, 278),
}
MODETXT = {"d06": (1, 1, 1, 0), "d17": (1, 1, 1, 0), "e5": (0, 1, 0, 0),
 "f1": (0, 1, 0, 1), "f2": (0, 1, 0, 1), "f3": (0, 1, 0, 1),
 "f4": (0, 0, 1, 0), "g1": (0, 1, 0, 1), "g2": (0, 1, 0, 1)}

for v, (n, hx) in G.items():
    b = bytes.fromhex(hx)
    outlen, modes, tc, lc, litc, dc, bo, fo = EXP[v]
    ck(v + ".outlen", len(b) == outlen, f"{len(b)} vs {outlen}")
    ck(v + ".tag", b[0] == 0x01, f"{b[0]:02x}")
    ck(v + ".ds", u32le(b[1:5]) == n, f"{u32le(b[1:5])} vs {n}")
    ck(v + ".bofo", (u16le(b[5:7]), u16le(b[7:9])) == (bo, fo))
    m1, m2, m3, m4 = modes4(modes)
    ck(v + ".modetxt", (m1, m2, m3, m4) == MODETXT[v], f"{modes4(modes)}")
    ck(v + ".nohuf", all(m in (0, 1) for m in (m1, m2, m3, m4)))
    # slice body by counts+modes
    p = 9
    lp = 1 if m1 == 1 else litc
    tp = 1 if m2 == 1 else tc
    np = 1 if m3 == 1 else lc
    dp = 0 if dc == 0 else (1 if m4 == 1 else dc)
    p += lp + tp + np + dp
    ck(v + ".bo-replay", p == bo, f"body-end {p} vs bo {bo}")
    ck(v + ".fo-replay", p + (fo - bo) + 10 + 1 == outlen)
    fbase = fo
    ck(v + ".modes", u16le(b[fbase:fbase+2]) == modes, b[fbase:fbase+2].hex())
    got = (u16le(b[fbase+2:fbase+4]), u16le(b[fbase+4:fbase+6]),
           u16le(b[fbase+6:fbase+8]), u16le(b[fbase+8:fbase+10]))
    ck(v + ".counts", got == (tc, lc, litc, dc), f"{got}")
    ck(v + ".end", b[-1] == 0xFF)

# ---- payload spot checks ----
e5 = bytes.fromhex(G["e5"][1])
ck("e5.lits-01-2c", sorted(e5[9:53]) == list(range(1, 45)))
ck("e5.tok-ff", e5[53:54] == b"\xff")
ck("e5.len8", e5[54:62] == bytes.fromhex("032522ff6b010000"))
ck("e5.dist", e5[62:64] == bytes.fromhex("0613"))
ck("e5.region", e5[64:69] == bytes.fromhex("0602000008"))
f1 = bytes.fromhex(G["f1"][1])
ck("f1.body", f1[9:18] == bytes.fromhex("41427fffdd01000001"))
f3 = bytes.fromhex(G["f3"][1])
ck("f3.region", f3[33:38] == bytes.fromhex("0201000008"))
f4 = bytes.fromhex(G["f4"][1])
ck("f4.tokraw-0747", f4[11:13] == bytes.fromhex("0747"))
ck("f4.lenrep-f6", f4[13:14] == b"\xf6")
d06 = bytes.fromhex(G["d06"][1])
ck("d06.payloads", d06[9:12] == bytes.fromhex("41070c"))
# replay arithmetic: extra+7=mc, mc+2=ml, 1+ml=ds
ck("d06.math", 0x0c + 7 == 19 and 19 + 2 == 21 and 1 + 21 == 22)
d17 = bytes.fromhex(G["d17"][1])
ck("d17.payloads", d17[9:12] == bytes.fromhex("000726"))
ck("d17.math", 0x26 + 7 == 45 and 45 + 2 == 47 and 1 + 47 == 48)

# ---- RULE-PAD1 spot checks (S5.6): padbit0=bit m, m=C mod 8 ----
def padck(name, byte, C, lane, distc, hi_expect0=True):
    m = C % 8
    assigned = (distc >= 8) or (lane < distc)
    bit = (byte >> m) & 1
    ck(name + ".padbit", bit == (1 if assigned else 0),
       f"byte {byte:02x} C{C} m{m} lane{lane} distc{distc} bit{bit}")
    ck(name + ".hi0", (byte >> (m + 1)) == 0, f"{byte:02x}>>{m+1}")
padck("e5.lane1", 0x06, 2, 1, 2)
ck("e5.suffix2", 0x06 & 0x03 == 2)  # d2=44
padck("f3.lane0", 0x02, 1, 0, 1)
ck("f3.bit0-0", 0x02 & 0x01 == 0)  # d=16
padck("g1.lane0", 0x20, 5, 0, 1)
ck("g1.low5-0", 0x20 & 0x1F == 0)  # d=256
padck("g2.lane0", 0x20, 5, 0, 1)

# ---- RAW goldens (shape) ----
dR = bytes.fromhex("0015000000" + "41" * 21 + "ff")
ck("dR.shape", len(dR) == 27 and dR[0] == 0 and u32le(dR[1:5]) == 21
   and dR[5:-1] == b"\x41" * 21 and dR[-1] == 0xFF)
d16 = bytes.fromhex("0010000000" + "00" * 16 + "ff")
ck("d16.shape", len(d16) == 22 and u32le(d16[1:5]) == 16 and d16[-1] == 0xFF)
ck("nstar", len(dR) == 27 and len(bytes.fromhex(G["d06"][1])) == 23)  # 21 RAW / 22 COMP
ck("cmin23", all(len(bytes.fromhex(G[v][1])) == 23 for v in ("d06", "d17")))

print("FAILURES: %d" % len(FAILS))
sys.exit(1 if FAILS else 0)

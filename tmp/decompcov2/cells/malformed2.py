#!/usr/bin/env python3
"""malformed2.py — own U-DC3 behavioral cells. mutate real Apple streams, observe live decoder.
usage: python3 malformed2.py ; writes cells/malformed2-results.txt. needs dcprobe2."""
import subprocess, os
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"
P = f"{D2}/scripts/dcprobe2"
V = f"{D2}/vectors/"
C = f"{D2}/cells/"
os.makedirs(C, exist_ok=True)

def dec(data, cap, tag):
    inp = f"{C}mut-{tag}.bin"; out = f"{C}mut-{tag}.out"
    open(inp, "wb").write(data)
    r = subprocess.run([P, "dec", inp, out, str(cap)], capture_output=True, text=True)
    n = int(r.stdout.strip().split("=")[1]) if "dec=" in r.stdout else -999
    got = open(out, "rb").read() if n and os.path.exists(out) else b""
    return n, got

a16k = open(V + "a16k.msh", "rb").read()   # 27B, RAW/REPEAT, decoded=16384
txt = open(V + "text16k.msh", "rb").read()  # 81B, Huffman
r256 = open(V + "rand256.msh", "rb").read()  # raw block
res = []
def cell(name, data, cap, expect, note=""):
    n, got = dec(data, cap, name)
    ok = (n == expect) if isinstance(expect, int) else expect(n, got)
    res.append(f"{'PASS' if ok else 'FAIL'} {name}: dec={n} expect={expect} {note}")
    return n, got

# sanity: real streams decode
n0, g0 = cell("sanity-a16k", a16k, 16384, 16384, "len(got)=%d all-A=%s")
nT, gT = cell("sanity-text", txt, 16384, 16384, "")
orig_text = open(V + "text16k.bin", "rb").read()
res.append(f"INFO text-roundtrip match={gT == orig_text}")
# 1 bad tag
cell("badtag-02", b"\x02" + a16k[1:], 16384, 0, "[C-tag]")
cell("badtag-fe", b"\xfe" + a16k[1:], 16384, 0, "[C-tag]")
# 2 truncations
for cut in [1, 5, 9, 16, 20, 24, 25, 26]:
    cell(f"trunc-{cut}", a16k[:cut], 16384, 0, "[C-trunc]")
# 3 C4 bitsoff<9
m = bytearray(a16k); m[5] = 8; m[6] = 0
cell("C4-bitsoff8", bytes(m), 16384, 0, "")
# 4 C5 bitsoff>footeroff
m = bytearray(a16k); m[5] = 0x11
cell("C5-bitsoff17", bytes(m), 16384, 0, "")
# 5 C6 footeroff>=decoded (also breaks C7)
m = bytearray(a16k); m[7:9] = (0x4000).to_bytes(2, "little")
cell("C6-footbig", bytes(m), 16384, 0, "")
# 6 C7 footer+10>=remaining
m = bytearray(a16k); m[7] = 25
cell("C7-foot25", bytes(m), 16384, 0, "")
# 7 C2 decoded=0
m = bytearray(a16k); m[1:5] = (0).to_bytes(4, "little")
cell("C2-dec0", bytes(m), 16384, 0, "")
# 8-12 counts (footer at off 16: flags,tok,len,lit,dist)
m = bytearray(a16k); m[18:20] = (0).to_bytes(2, "little")
cell("C8-tok0", bytes(m), 16384, 0, "")
m = bytearray(a16k); m[18:20] = (0x4001).to_bytes(2, "little")
cell("C9-tokbig", bytes(m), 16384, 0, "")
m = bytearray(a16k); m[20:22] = (0x4001).to_bytes(2, "little")
cell("C10-lenbig", bytes(m), 16384, 0, "")
m = bytearray(a16k); m[22:24] = (0x4001).to_bytes(2, "little")
cell("C11-litbig", bytes(m), 16384, 0, "")
m = bytearray(a16k); m[24:26] = (2).to_bytes(2, "little")
cell("C12-distbig", bytes(m), 16384, 0, "")
# 13 reserved mode 3
m = bytearray(a16k); m[16:18] = (0x000B).to_bytes(2, "little")
cell("mode3-lit", bytes(m), 16384, 0, "mode_literals=3")
m = bytearray(a16k); m[16:18] = (0x0E49).to_bytes(2, "little")  # tok mode 7? 0x49>>3&7=1... use 0x38: tok=7
m[16:18] = (0x0038).to_bytes(2, "little")  # tok mode 7, lit 0
cell("mode7-tok", bytes(m), 16384, 0, "mode_tokens=7")
# 14 reserved flags high bits ignored?
m = bytearray(a16k); m[16:18] = (0xF009).to_bytes(2, "little")
n, g = cell("flags-high", bytes(m), 16384, 16384, "ignored=>full decode")
res.append(f"INFO flags-high content-match={g == g0}")
# 15 index_bits on text16k (last bitstream byte top5): find bitstream region: hdr bitsoff/footoff
import struct
bo, fo = struct.unpack_from("<HH", txt, 5)
res.append(f"INFO text16k bo={bo} fo={fo} len={len(txt)} lastb={txt[fo-1]:#x}")
m = bytearray(txt); m[fo - 1] = (m[fo - 1] & 0x07) | (0 << 3)  # index_bits=0
cell("idxbits-0", bytes(m), 16384, 0, "")
m = bytearray(txt); m[fo - 1] = (m[fo - 1] & 0x07) | (24 << 3)  # index_bits=24
cell("idxbits-24", bytes(m), 16384, 0, "")
# 16 Kraft-bad: flip bit in first huffman header area (lane0 start)
m = bytearray(txt); m[bo] ^= 0x80
cell("kraft-flip", bytes(m), 16384, 0, "expect-reject")
# 17 forged decoded+1
m = bytearray(a16k); m[1:5] = (0x4001).to_bytes(4, "little")
cell("forged-plus1", bytes(m), 65536, 16385, "odd-true+1")
# 18 empty input
cell("empty", b"", 100, 0, "")
# 19 lone END
cell("lone-ff", b"\xff", 100, 0, "0 bytes decoded")
# 21 length_count 5->4 (escape needs 5)
m = bytearray(a16k); m[20:22] = (4).to_bytes(2, "little")
cell("lencount-4", bytes(m), 16384, 0, "[C16/C20]")
# 22 literal_count 1->0 on first compressed block
m = bytearray(a16k); m[22:24] = (0).to_bytes(2, "little")
cell("litcount-0", bytes(m), 16384, 0, "[S4.1b]")
# 23 token new_dist with empty distance stream (C14)
m = bytearray(a16k); m[10] = 0x27  # byte region off9: [41][07][ff f6 3f 00 00]; token at 10
cell("tok-newdist", bytes(m), 16384, 0, "[C14]")
# 24 undersized dst
n, g = cell("smallcap", a16k, 100, 100, "prefix-ok?")
res.append(f"INFO smallcap prefix-match={g == b'A'*100}")
# 25 foreign
cell("foreign", b"hello world, this is not lzmesh", 100, 0, "")
cell("foreign-zeros", bytes(64), 100, 0, "tag0 dec0=>reject")
# 26 silent corrupt: flip bit mid-bitstream of text16k
m = bytearray(txt); mid = bo + (fo - bo) // 2; m[mid] ^= 0x01
n, g = dec(bytes(m), 16384, "silent")
match = sum(1 for a, b in zip(g, orig_text) if a == b) if n == 16384 else -1
res.append(f"INFO silent-flip@{mid}: dec={n} prefix-match-bytes={match} (expect 16384 + partial)")
# raw block: rand256 trunc + bad tag inside
cell("raw-trunc", r256[:100], 16384, 0, "")
open(C + "malformed2-results.txt", "w").write("\n".join(res) + "\n")
print("\n".join(res))
fails = [r for r in res if r.startswith("FAIL")]
print(f"\nCELLS={len([r for r in res if r.startswith(('PASS','FAIL'))])} FAILS={len(fails)}")

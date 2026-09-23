"""Structural probes: row-match, lzma cross-ref, tail analysis. Own fileoff."""
import struct

DYLIB = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tables/libcompression-ios270-sim.dylib"
CONST_ADDR, CONST_OFF = 0x025d300310, 398096
b = open(DYLIB, "rb").read()
def rd(addr, size):
    off = addr - CONST_ADDR + CONST_OFF
    return b[off:off+size]

m0 = rd(0x25d30033c, 16)
m4 = rd(0x25d30034c, 16)
m8 = rd(0x25d30035c, 72)
m8h = m8[:16]
m8t = m8[16:]
mx = rd(0x25d3003a4, 28)
rav_rep = rd(0x25d31f180, 16)
rav_perm = rd(0x25d31f080, 256)
lzma_perm = rd(0x25d321260, 240)
lzma_off = rd(0x25d321350, 28)
hg = rd(0x25d300310, 44)

print("== Msh vs Rav-repeat_perm rows (16x16B) ==")
rows = [rav_perm[i*16:(i+1)*16] for i in range(16)]
for i, r in enumerate(rows):
    print(f"row{i:2d}: {r.hex()} {'<==M0' if r==m0 else ''}{' <==M4' if r==m4 else ''}{' <==M8h' if r==m8h else ''}")
print(f"M0 in perm: {m0 in rows}, M4 in perm: {m4 in rows}, M8h in perm: {m8h in rows}")

print("\n== lzma repeat_off (28B) vs maxDistance (28B) ==")
print(f"lzma_off hex: {lzma_off.hex()}")
print(f"lzma_off u32: {list(struct.unpack('<7I', lzma_off))}")
print(f"maxDist  hex: {mx.hex()}")
print(f"maxDist  u32: {list(struct.unpack('<7I', mx))}")
print(f"identical: {lzma_off == mx}")

print("\n== lzma repeat_perm head (64B) ==")
print(f"hex: {lzma_perm[:64].hex()}")
print(f"u8: {list(lzma_perm[:32])}")

print("\n== rep8 tail decomposition ==")
print(f"tail56 hex: {m8t.hex()}")
print(f"tail as 14x u32: {list(struct.unpack('<14I', m8t))}")
print(f"tail[0:8] (8B zero check): {m8t[:8].hex()} allzero={m8t[:8]==bytes(8)}")
print(f"tail[8:] as 12x u32: {list(struct.unpack('<12I', m8t[8:]))}")
print(f"headgap last 36B as 9x u32: {list(struct.unpack('<9I', hg[8:]))}")
print(f"rep8 last 36B as 9x u32: {list(struct.unpack('<9I', m8t[20:]))}")
print(f"headgap 9x1 == rep8 last 9x1: {hg[8:] == m8t[20:]}")

print("\n== value-range summary (u8) ==")
for nm, d in [("M0",m0),("M4",m4),("M8h",m8h),("M8t",m8t),("MX",mx),("RAV",rav_rep),("HG",hg)]:
    print(f"{nm}: min={min(d)} max={max(d)} n={len(d)} distinct={len(set(d))}")

print("\n== M8 head vs M4/M0 byte-wise ==")
print(f"M4: {list(m4)}")
print(f"M8h:{list(m8h)}")
print(f"M0: {list(m0)}")
# identity-tail check
print(f"M4[8:]==range(8,16): {list(m4[8:])==list(range(8,16))}")
print(f"M8h[9:]==range(9,16): {list(m8h[9:])==list(range(9,16))}")
print(f"M8h[8]={m8h[8]} (expect 8 if identity, got 16)")
print(f"M0 tail +2 run: {list(m0[9:])}")

print("\n== mod16 views (pshufb-style low nibble) ==")
print(f"M0 mod16: {[x%16 for x in m0]}")
print(f"M8h mod16: {[x%16 for x in m8h]}")

print("\n== maxDistance alternative widths ==")
print(f"u64le first 24B (3x): {list(struct.unpack('<3Q', mx[:24]))} + trailing {mx[24:].hex()}")
print(f"s32le (7x): {list(struct.unpack('<7i', mx))}")
print(f"u16le (14x): {list(struct.unpack('<14H', mx))}")

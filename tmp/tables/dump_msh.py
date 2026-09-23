import struct, sys

T = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tables/libcompression-ios270-sim.dylib"
CONST_ADDR, CONST_OFF = 0x025d300310, 398096

def fileoff(addr):
    return addr - CONST_ADDR + CONST_OFF

def dump(addr, size, name):
    b = open(T, "rb").read()
    off = fileoff(addr)
    raw = b[off:off+size]
    print(f"=== {name} ===")
    print(f"addr={addr:#012x} size={size} fileoff={off} (0x{off:x})")
    print(f"hex: {raw.hex()}")
    print(f"u8 : {list(raw)}")
    if size % 2 == 0:
        print(f"u16le: {[hex(x) for x in struct.unpack('<'+'H'*(size//2), raw)]}")
        print(f"u16dec: {list(struct.unpack('<'+'H'*(size//2), raw))}")
    if size % 4 == 0:
        print(f"u32le: {[hex(x) for x in struct.unpack('<'+'I'*(size//4), raw)]}")
        print(f"u32dec: {list(struct.unpack('<'+'I'*(size//4), raw))}")
    print()

# Msh-owned (SYMBOL addrs from nm; sizes = clamped upper bounds)
dump(0x025d30033c, 16, "_ZL14MshCopyFirst16Phj.rep_distance")
dump(0x025d30034c, 16, "_ZL14MshCopyFirst16Phj.rep_distance4")
dump(0x025d30035c, 72, "_ZL14MshCopyFirst16Phj.rep_distance8")
dump(0x025d3003a4, 28, "_ZL14MshFilterMatchjj.maxDistance")
# continuous context: 0x35c..0x420 (rep8 + maxDist + kBrotliInsBase head)
dump(0x025d30035c, 0x420-0x35c, "CONTEXT_0x35c_to_0x420")
# Rav sibling for reference (Stage 5 differential input)
dump(0x025d31f180, 16, "REF:_ZL18RavCopyMatchUnsafePhS_j.rep_distance")
dump(0x025d31f080, 32, "REF:_ZL18RavCopyMatchUnsafePhS_j.repeat_perm[0:32]")

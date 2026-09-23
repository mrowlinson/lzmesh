"""Independent Msh dumps. Own fileoff from otool-l parse. No sibling constants."""
import struct, subprocess

DYLIB = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tables/libcompression-ios270-sim.dylib"
OUTDIR = "/Users/mrowlinson/Projects/LZMESH/tmp/re/tabverify"

# parse otool-l fresh for __TEXT.__const base/off
ot = open(f"{OUTDIR}/otool-l.txt").read().splitlines()
const_addr = const_off = const_size = None
for i, line in enumerate(ot):
    if "sectname __const" in line:
        # look ahead for segname + addr/size/offset within this Section block
        block = "\n".join(ot[i:i+12])
        if "__TEXT" in block.split("segname")[1].splitlines()[0] if "segname" in block else "":
            for j in range(i, min(i+12, len(ot))):
                s = ot[j].strip()
                if s.startswith("addr "):
                    a = int(s.split()[1], 16)
                elif s.startswith("size "):
                    sz = int(s.split()[1], 16)
                elif s.startswith("offset "):
                    off = int(s.split()[1])
            # verify segname is __TEXT (first segname after sectname)
            seg = None
            for j in range(i, min(i+6, len(ot))):
                if ot[j].strip().startswith("segname "):
                    seg = ot[j].strip().split()[1]
                    break
            if seg == "__TEXT":
                const_addr, const_off, const_size = a, off, sz
                break
print(f"CONST base={const_addr:#x} size={const_size} off={const_off} end={const_addr+const_size:#x}")
assert const_addr == 0x25d300310 and const_off == 398096 and const_size == 486961, "mismatch vs sibling section!"

b = open(DYLIB, "rb").read()

def fileoff(addr):
    return addr - const_addr + const_off

def dump(addr, size, name):
    off = fileoff(addr)
    raw = b[off:off+size]
    assert len(raw) == size, f"short read {name}"
    print(f"=== {name} ===")
    print(f"addr={addr:#012x} size={size} fileoff={off} (0x{off:x})")
    print(f"hex: {raw.hex()}")
    print(f"u8 : {list(raw)}")
    if size % 2 == 0:
        v = struct.unpack('<' + 'H'*(size//2), raw)
        print(f"u16le: {[hex(x) for x in v]}")
        print(f"u16dec: {list(v)}")
    if size % 4 == 0:
        v = struct.unpack('<' + 'I'*(size//4), raw)
        print(f"u32le: {[hex(x) for x in v]}")
        print(f"u32dec: {list(v)}")
    print()
    return raw

r0 = dump(0x025d30033c, 16, "_ZL14MshCopyFirst16Phj.rep_distance")
r4 = dump(0x025d30034c, 16, "_ZL14MshCopyFirst16Phj.rep_distance4")
r8 = dump(0x025d30035c, 72, "_ZL14MshCopyFirst16Phj.rep_distance8")
mx = dump(0x025d3003a4, 28, "_ZL14MshFilterMatchjj.maxDistance")
ctx = dump(0x025d30035c, 0x420-0x35c, "CONTEXT_0x35c_to_0x420")
rav = dump(0x025d31f180, 16, "REF:_ZL18RavCopyMatchUnsafePhS_j.rep_distance")
# head gap
hg = dump(0x025d300310, 0x33c-0x310, "HEADGAP_0x310_to_0x33c")
# Rav repeat_perm full 256
rp = dump(0x025d31f080, 256, "REF:_ZL18RavCopyMatchUnsafePhS_j.repeat_perm[FULL256]")
# Rav lit/mat state counts around rep_distance for context
lc = dump(0x025d31f190, 16, "REF:lit_state_count@0x31f190")
mc = dump(0x025d31f1a0, 174, "REF:mat_state_count@0x31f1a0")

print(f"MSH_R0==RAV: {r0 == rav}")
print(f"R0_HEAD16 vs R8_HEAD16 equal: {r0 == r8[:16]}")
print(f"R4_HEAD16 vs R8_HEAD16 equal: {r4 == r8[:16]}")

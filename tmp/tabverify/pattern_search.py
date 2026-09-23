"""Pattern search: 9x1 runs, 1-2-3 prefix, triple-method prep."""
b = open("/Users/mrowlinson/Projects/LZMESH/tmp/re/tables/libcompression-ios270-sim.dylib","rb").read()
CONST_OFF, CONST_SIZE = 398096, 486961
const = b[CONST_OFF:CONST_OFF+CONST_SIZE]

# 9x u32 1 = 36B
needle9 = b"\x01\x00\x00\x00"*9
hits = []
i = -1
while True:
    i = const.find(needle9, i+1)
    if i < 0:
        break
    hits.append(i)
print(f"9x1 hits in __const: {len(hits)}")
for h in hits[:20]:
    vaddr = 0x25d300310 + h
    print(f"  fileoff+{h} vaddr={vaddr:#x}")

# 12x tail [1,2,3,1*9]?
needle12 = b"\x01\x00\x00\x00\x02\x00\x00\x00\x03\x00\x00\x00" + b"\x01\x00\x00\x00"*9
print(f"12x-tail hits: {const.count(needle12)}")

# 8B zero + 12x tail (full 56B)?
needle56 = bytes(8) + needle12
print(f"56B-tail hits: {const.count(needle56)}")

# M0 hex occurrences in __const
m0 = bytes.fromhex("001112121414121518121416181a1c1e")
print(f"M0-pattern hits: {const.count(m0)}")
i=-1
while True:
    i = const.find(m0, i+1)
    if i<0: break
    print(f"  M0 at vaddr={0x25d300310+i:#x}")

# M4 pattern
m4 = bytes.fromhex("000506060805060708090a0b0c0d0e0f")
print(f"M4-pattern hits: {const.count(m4)}")

# M8 head pattern
m8h = bytes.fromhex("00090a090c0a0c0e10090a0b0c0d0e0f")
print(f"M8h-pattern hits: {const.count(m8h)}")

# maxDistance pattern
mx = bytes.fromhex("00000000000000000000000000100000000001000000100000000080")
print(f"MX-pattern hits: {const.count(mx)}")

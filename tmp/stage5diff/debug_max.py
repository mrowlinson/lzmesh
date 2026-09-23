A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
b265=open(A265,'rb').read()
b270=open(A270,'rb').read()
# direct read at expected offsets
for off in [0x7b46c, 0x7b4c0, 0xb82fc]:
    chunk=b265[off:off+32]
    print(f"265 @{off:#x}: {chunk.hex(' ')}")
for off in [0x6133c, 0x613a4, 0x80180, 0xbea1c]:
    chunk=b270[off:off+32]
    print(f"270 @{off:#x}: {chunk.hex(' ')}")
# check max28 construction
import pathlib
# read dump4b max28 expected from earlier: bytes list
exp="00 "*12+"00 10 00 00 00 00 01 00 00 00 10 00 00 00 00 80"
exp=exp.strip()
print("exp:",exp)
# compare file bytes at 265 0x7b4c0 first 28
f=b265[0x7b4c0:0x7b4c0+28]
print("265 file28:",f.hex(' '), "len",len(f))
print("match exp?", f.hex(' ')==exp)
# also try search with correct exp bytes
needle=bytes.fromhex(exp.replace(' ',''))
print("needle:",needle.hex())
print("find in 265:",b265.find(needle))
print("find in 270:",b270.find(needle))

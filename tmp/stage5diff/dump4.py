import sys
def dump(path, fileoff, length):
    with open(path,'rb') as f:
        f.seek(fileoff)
        b = f.read(length)
    return b

# 265: __const addr 0x5b160 off 373088
A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
C265_ADDR=0x5b160
C265_OFF=373088
# 270: __const addr 0x25d300310 off 398096
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
C270_ADDR=0x25d300310
C270_OFF=398096

def off265(vmaddr):
    return vmaddr - C265_ADDR + C265_OFF
def off270(vmaddr):
    return vmaddr - C270_ADDR + C270_OFF

targets265=[
    ("rep_distance",0x7b46c,72),
    ("rep_distance4",0x7b47c,72),
    ("rep_distance8",0x7b48c,72),
    ("maxDistance",0x7b4c0,72),
]
targets270=[
    ("rep_distance",0x25d30033c,72),
    ("rep_distance4",0x25d30034c,72),
    ("rep_distance8",0x25d30035c,72),
    ("maxDistance",0x25d3003a4,72),
]
for name,vm,l in targets265:
    fo=off265(vm)
    b=dump(A265,fo,l)
    print(f"265 {name} vm={vm:#x} fileoff={fo} ({fo:#x}) len={l}")
    print(f"  hex: {b.hex()}")
    print(f"  u32le: {[int.from_bytes(b[i:i+4],'little') for i in range(0,l,4)]}")
    print(f"  u16le: {[int.from_bytes(b[i:i+2],'little') for i in range(0,l,2)]}")
for name,vm,l in targets270:
    fo=off270(vm)
    b=dump(A270,fo,l)
    print(f"270 {name} vm={vm:#x} fileoff={fo} ({fo:#x}) len={l}")
    print(f"  hex: {b.hex()}")
    print(f"  u32le: {[int.from_bytes(b[i:i+4],'little') for i in range(0,l,4)]}")
    print(f"  u16le: {[int.from_bytes(b[i:i+2],'little') for i in range(0,l,2)]}")

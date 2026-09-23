A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
C265_ADDR=0x5b160; C265_OFF=373088
C270_ADDR=0x25d300310; C270_OFF=398096
def rd(path, off, ln):
    with open(path,'rb') as f:
        f.seek(off); return f.read(ln)
def show(label, b):
    print(f"{label} len={len(b)}")
    # 16 per line hex + ascii
    for i in range(0, len(b), 16):
        chunk=b[i:i+16]
        hx=' '.join(f"{x:02x}" for x in chunk)
        print(f"  {i:04d} {hx}")
    # u32le
    import struct
    n=len(b)//4
    v=list(struct.unpack('<%dI'%n, b[:n*4]))
    print(f"  u32le[{n}] = {v}")
    # u8
    print(f"  u8 = {list(b)}")

o265_rep=0x7b46c-C265_ADDR+C265_OFF
o265_r4=0x7b47c-C265_ADDR+C265_OFF
o265_r8=0x7b48c-C265_ADDR+C265_OFF
o265_max=0x7b4c0-C265_ADDR+C265_OFF
o270_rep=0x25d30033c-C270_ADDR+C270_OFF
o270_r4=0x25d30034c-C270_ADDR+C270_OFF
o270_r8=0x25d30035c-C270_ADDR+C270_OFF
o270_max=0x25d3003a4-C270_ADDR+C270_OFF
print(f"265 offs rep={o265_rep:#x} r4={o265_r4:#x} r8={o265_r8:#x} max={o265_max:#x}")
print(f"270 offs rep={o270_rep:#x} r4={o270_r4:#x} r8={o270_r8:#x} max={o270_max:#x}")
# dump 16 each first
for (lab,path,off) in [("265-rep16",A265,o265_rep),("270-rep16",A270,o270_rep)]:
    show(lab, rd(path,off,16))
for (lab,path,off) in [("265-r4-16",A265,o265_r4),("270-r4-16",A270,o270_r4)]:
    show(lab, rd(path,off,16))
for (lab,path,off) in [("265-r8-52",A265,o265_r8),("270-r8-72",A270,o270_r8)]:
    ln=52 if '265' in lab else 72
    show(lab, rd(path,off,ln))
for (lab,path,off) in [("265-max-72",A265,o265_max),("270-max-28",A270,o270_max)]:
    ln=72 if '265' in lab else 28
    show(lab, rd(path,off,ln))
# also 270 max 72 to see next table
show("270-max-72", rd(A270,o270_max,72))
# byte compare first 16s
for name,boff,ln in [("rep",0,16),("r4",0,16),("r8",0,16)]:
    m={ "rep":(o265_rep,o270_rep), "r4":(o265_r4,o270_r4), "r8":(o265_r8,o270_r8)}[name]
    b1=rd(A265,m[0],ln); b2=rd(A270,m[1],ln)
    print(f"CMP {name}16 identical={b1==b2}")
# compare max first 28
b1=rd(A265,o265_max,28); b2=rd(A270,o270_max,28)
print(f"CMP max28 identical={b1==b2}")
if b1!=b2:
    for i,(x,y) in enumerate(zip(b1,b2)):
        if x!=y:
            print(f"  diff at {i}: 265={x:02x} 270={y:02x}")
# compare r8 first 16 already, now r8 tails
b1t=rd(A265,o265_r8+16,36); b2t=rd(A270,o270_r8+16,56)
print(f"265 r8 tail36 hex={b1t.hex()} u32={[int.from_bytes(b1t[i:i+4],'little') for i in range(0,36,4)]}")
print(f"270 r8 tail56 hex={b2t.hex()} u32={[int.from_bytes(b2t[i:i+4],'little') for i in range(0,56,4)]}")

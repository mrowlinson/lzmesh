A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
b265=open(A265,'rb').read()
b270=open(A270,'rb').read()
def find_all(hay, needle):
    offs=[]; i=-1
    while True:
        i=hay.find(needle, i+1)
        if i<0: break
        offs.append(i)
    return offs
# true needles from file reads
rep16=b265[0x7b46c:0x7b46c+16]
r4_16=b265[0x7b47c:0x7b47c+16]
r8_16=b265[0x7b48c:0x7b48c+16]
max28=b265[0x7b4c0:0x7b4c0+28]
tail44_265=b265[0x7b4c0+28:0x7b4c0+72]  # 44 bytes after true max
r8tail36_265=b265[0x7b48c+16:0x7b48c+52]  # 36
r8tail56_270=b270[0x6135c+16:0x6135c+72]  # 56
extra20=b270[0x6135c+16:0x6135c+36]  # first 20 of 270 tail
print(f"rep16={rep16.hex()} hits265={[hex(o) for o in find_all(b265,rep16)]} hits270={[hex(o) for o in find_all(b270,rep16)]}")
print(f"r4_16={r4_16.hex()} hits265={[hex(o) for o in find_all(b265,r4_16)]} hits270={[hex(o) for o in find_all(b270,r4_16)]}")
print(f"r8_16={r8_16.hex()} hits265={[hex(o) for o in find_all(b265,r8_16)]} hits270={[hex(o) for o in find_all(b270,r8_16)]}")
print(f"max28={max28.hex()} hits265={[hex(o) for o in find_all(b265,max28)]} hits270={[hex(o) for o in find_all(b270,max28)]}")
print(f"tail44_265 len={len(tail44_265)} hex={tail44_265.hex()}")
print(f"  hits265={[hex(o) for o in find_all(b265,tail44_265)]} hits270={[hex(o) for o in find_all(b270,tail44_265)]}")
# try first 32 of tail44 (offset32-63) to avoid edge effects
t32=tail44_265[4:36]  # skip leading 0 word, take 32
print(f"t32 hex={t32.hex()} hits265={[hex(o) for o in find_all(b265,t32)]} hits270={[hex(o) for o in find_all(b270,t32)]}")
print(f"r8tail36_265={r8tail36_265.hex()} hits265={len(find_all(b265,r8tail36_265))} hits270={len(find_all(b270,r8tail36_265))} {[hex(o) for o in find_all(b270,r8tail36_265)][:5]}")
print(f"r8tail56_270={r8tail56_270.hex()} hits265={[hex(o) for o in find_all(b265,r8tail56_270)]} hits270={[hex(o) for o in find_all(b270,r8tail56_270)]}")
print(f"extra20={extra20.hex()} hits265={[hex(o) for o in find_all(b265,extra20)]} hits270={[hex(o) for o in find_all(b270,extra20)]}")
# check Rav rep location: fileoff for vm 0x25d31f180
C270_ADDR=0x25d300310; C270_OFF=398096
vm_rav=0x25d31f180
fo_rav=vm_rav-C270_ADDR+C270_OFF
print(f"Rav rep vm={vm_rav:#x} computed fileoff={fo_rav} ({fo_rav:#x}) bytes={b270[fo_rav:fo_rav+32].hex(' ')}")
# what is at 0x80180 vm?
fo2=0x80180
vm2=fo2-C270_OFF+C270_ADDR
print(f"270 fileoff 0x80180 -> vm {vm2:#x} bytes={b270[fo2:fo2+32].hex(' ')}")
# what owns 265 0xb82fc, 270 0xbea1c?
# for 265 fileoff==vm in __TEXT
print(f"265 0xb82fc vm=0xb82fc bytes={b265[0xb82fc-16:0xb82fc+48].hex(' ')}")
print(f"270 0xbea1c vm={(0xbea1c-C270_OFF+C270_ADDR):#x} bytes={b270[0xbea1c-16:0xbea1c+48].hex(' ')}")

A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
b265=open(A265,'rb').read()
b270=open(A270,'rb').read()
print(f"265 len={len(b265)} 270 len={len(b270)}")
# 265 max tail40: offset 0x7b4c0+32, len 40
# fileoff == vmaddr for 265 (vmaddr base 0, __TEXT fileoff 0? Actually __text off 1600, but __const off 373088, vm 0x5b160. For 0x7b4c0, off=0x7b4c0? Earlier we computed off==vm? Let's verify: off=vm-0x5b160+373088. 0x7b4c0-0x5b160=0x20360=131680. +373088=504768? Wait earlier dump said fileoff 505024 (0x7b4c0). 505024 decimal =0x7b4c0? 0x7b4c0=500? Let's compute: 0x7b4c0=7*65536=458752+0xb4c0=46272 =>505024. Yes! So off==vm numerically? 373088-0x5b160=373088-369248=3840. Hmm not zero. Wait 0x5b160=369248. 373088-369248=3840. So off=vm+3840? But we got off==vm? Let's check: vm 0x7b4c0=505024, off we computed 505024. So off==vm. That implies -0x5b160+373088==0? 373088-369248=3840≠0. Something inconsistent. Oh! Because __TEXT vmaddr 0, fileoff 0 for segment, but section __const off 373088, addr 0x5b160. So off=vm-addr+off=vm-369248+373088=vm+3840. For vm 505024, off=508864, not 505024. But our script computed off=vm? Let's see: our script used C265_ADDR=0x5b160, C265_OFF=373088. off=0x7b4c0-0x5b160+373088=0x20360+373088=131680+373088=504768. But dump said fileoff 505024. Hmm mismatch. Wait dump4b said "265 offs rep=0x7b46c" which equals vm. That suggests our script computed off==vm? Let's recompute: 0x7b46c=504940? 0x7b46c-0x5b160=0x2030c=131084. +373088=504172. Not 504940. So dump's "0x7b46c" cannot be fileoff if formula is right. Something wrong: dump printed offs as hex of computed off, but got 0x7b46c which equals vm. That means computed off==vm, implying C265_OFF-C265_ADDR==0? 373088-0x5b160=3840, not 0. So how did we get equality? Let's check: maybe Python hex? 504172 decimal =0x7b16c? Not 0x7b46c. Hmm.

# Let's just brute-force find by searching for known byte sequences instead of relying on off arithmetic.
# Known prefix for rep: 00 11 12 12...
import sys
def find_all(hay, needle, label):
    offs=[]
    i=-1
    while True:
        i=hay.find(needle, i+1)
        if i<0: break
        offs.append(i)
    print(f"{label}: {len(offs)} hits: {[hex(o) for o in offs[:20]]}")
    return offs

rep16=bytes([0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30])
r4_16=bytes([0,5,6,6,8,5,6,7,8,9,10,11,12,13,14,15])
r8_16=bytes([0,9,10,9,12,10,12,14,16,9,10,11,12,13,14,15])
max28=bytes.fromhex('0000000000000000000000000010000000000100000010000000000080')
# 265 max tail40 from dump: 3a92cb7f48bf9d3f000000000000409fc0666666666666e63f666666666666d63f1904560e2db29d3f (40 bytes)
tail40_265=bytes.fromhex('3a92cb7f48bf9d3f000000000000409fc0666666666666e63f666666666666d63f1904560e2db29d3f')
# 270 rep extra20: 0000000000000000010000000200000003000000
extra20_270=bytes.fromhex('0000000000000000010000000200000003000000')
# nine ones
nine1=bytes.fromhex('01000000'*9)

find_all(b265, rep16, "265 rep16 in 265")
find_all(b270, rep16, "265 rep16 in 270")
find_all(b265, r4_16, "r4 in 265")
find_all(b270, r4_16, "r4 in 270")
find_all(b265, r8_16, "r8 in 265")
find_all(b270, r8_16, "r8 in 270")
find_all(b265, max28, "max28 in 265")
find_all(b270, max28, "max28 in 270")
find_all(b265, tail40_265, "tail40_265 in 265")
find_all(b270, tail40_265, "tail40_265 in 270")
find_all(b265, extra20_270, "extra20_270 in 265")
find_all(b270, extra20_270, "extra20_270 in 270")
find_all(b265, nine1, "nine1 in 265")
find_all(b270, nine1, "nine1 in 270")

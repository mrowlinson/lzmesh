"""run_sb4 — 8B chunks in 2649..2681 abs for S41."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea, run_enc, walk, sha8
ORIG=0xC0FFEE; ALT=0x1; POS=2000; SZ=41
S0=POS+SZ
def build_abs(a0,a1):
    o=sea(ORIG); a=sea(ALT)
    out=bytearray(8192)
    out[0:POS]=o[0:POS]
    out[POS:POS+SZ]=b"A"*SZ
    for i in range(S0,8192):
        out[i]=a[i] if a0<=i<a1 else o[i]
    return bytes(out)
for a0 in [2649,2657,2665,2673]:
    a1=a0+8
    data=build_abs(a0,a1)
    tag=f"sb4_S41_A{a0}_{a1}"
    r=run_enc(data,"e05",tag)
    enc=r["enc"]; w=walk(enc)
    v="R" if w["blocks"][0]["tag"]==0x00 else f"C{len(enc)}"
    print(f"A{a0}-{a1} {v} sha={sha8(enc)}")
# dump orig vs alt bytes in 2649..2681
o=sea(ORIG); a=sea(ALT)
print(f"orig 2649..2681: {o[2649:2681].hex(' ')}")
print(f"alt  2649..2681: {a[2649:2681].hex(' ')}")
print("DONE_SB4")

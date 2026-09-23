"""run_sb3 — narrow to 32B then 8B in 512..640 after island S41."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea, run_enc, walk, sha8
ORIG=0xC0FFEE; ALT=0x1; POS=2000; SZ=41
def build_window(w0,w1):
    o=sea(ORIG); a=sea(ALT)
    out=bytearray(8192)
    out[0:POS]=o[0:POS]
    out[POS:POS+SZ]=b"A"*SZ
    s0=POS+SZ
    for i in range(s0,8192):
        rel=i-s0
        out[i]=a[i] if w0<=rel<w1 else o[i]
    return bytes(out)
for w0,w1 in [(512,544),(544,576),(576,608),(608,640)]:
    data=build_window(w0,w1)
    tag=f"sb3_S41_W{w0}_{w1}"
    r=run_enc(data,"e05",tag)
    enc=r["enc"]; w=walk(enc)
    v="R" if w["blocks"][0]["tag"]==0x00 else f"C{len(enc)}"
    print(f"W{w0}-{w1} abs{POS+SZ+w0}-{POS+SZ+w1} {v} sha={sha8(enc)}")
print("DONE_SB3")

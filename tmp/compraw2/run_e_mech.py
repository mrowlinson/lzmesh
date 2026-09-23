"""(e) mechanism: dump byte-region decomposition for COMP neighbors + sea context."""
import sys, struct; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea()
def dump_comp(name):
    pth=os.path.join(ROOT,"logs",name+".lz")
    enc=open(pth,"rb").read()
    # single COMP block assumed
    tag=enc[0]; ds=struct.unpack_from("<I",enc,1)[0]
    bo=struct.unpack_from("<H",enc,5)[0]; fo=struct.unpack_from("<H",enc,7)[0]
    fl,tc,lc,litc,dc=struct.unpack_from("<HHHHH",enc,fo)
    br=enc[9:bo]  # byte region (bo==fo here)
    lits=br[:litc]; toks=br[litc:litc+tc]; lens=br[litc+tc:litc+tc+lc]
    print(f"{name} enc={len(enc)} ds={ds} bo={bo} fo={fo} flags=0x{fl:04x} t={tc} l={lc} L={litc} d={dc}")
    print(f"  toks={toks.hex(' ')} lens={lens.hex(' ')}")
    print(f"  lits_head={lits[:16].hex(' ')} lits_tail={lits[-16:].hex(' ')}")
    print(f"  br_len={len(br)} expect={litc+tc+lc} bitstream={fo-bo}B")
    return (toks,lens,litc)
pairs=[("b_fine_P1539_S38","b_fine_P1541_S38"),("b_fine_P1545_S38","b_fine_P1546_S38"),
       ("a_full_sz40_P2000","a_full_sz42_P2000"),("b_fine_P2001_S38","b_fine_P2002_S38")]
for a,b in pairs:
    print(f"=== {a} vs {b} ===")
    try: ta,la,la_c=dump_comp(a)
    except Exception as ex: print(f"  {a} dump fail: {ex}"); continue
    try: tb,lb,lb_c=dump_comp(b)
    except Exception as ex: print(f"  {b} dump fail: {ex}"); continue
    print(f"  lit_delta={lb_c-la_c}")
# sea context around flip pos
print("=== sea context (hex) around P1539-1542, P2000-2002 ===")
for p in [1539,1540,1541,1542,2000,2001,2002]:
    ctx=s[p-8:p+46]
    print(f"P{p} sea[{p-8}:{p+46}]={ctx.hex(' ')}")
    print(f"  has41_before={[hex(x) for x in s[p-7:p]]} after={[hex(x) for x in s[p+38:p+45]]}")
# check: does sea contain 0x41 runs?
print("=== sea 0x41 occurrences near flips ===")
for p in range(1520,1560):
    if s[p]==0x41: print(f"sea[{p}]=0x41", end=" ")
print()
for p in range(1995,2010):
    if s[p]==0x41: print(f"sea[{p}]=0x41", end=" ")
print()
# period analysis: lit vs pos for win 1525..1555
print("=== lit vs pos 1525..1555 (from logs) ===")
import re
for p in range(1525,1556):
    import os as _o
    lp=_o.path.join(ROOT,"logs",f"b_fine_P{p}_S38.log")
    if not _o.path.exists(lp): print(f"P{p} MISSING"); continue
    txt=open(lp).read()
    m=re.search(r"L=(\d+)",txt)
    if "RAW@" in txt: print(f"P{p} R", flush=True)
    elif m: print(f"P{p} L={m.group(1)}", flush=True)
    else: print(f"P{p} ?", flush=True)

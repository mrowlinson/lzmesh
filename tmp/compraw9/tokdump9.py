#!/usr/bin/env python3
"""tokdump9: byte_region parse for P-dependence autopsy."""
import struct, os
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw9"
WORK=os.path.join(ROOT,"work")
def parse(cid,algo):
    p=os.path.join(WORK,f"{cid}.{algo}.lz")
    b=open(p,"rb").read()
    assert b[0]==0x01, f"{cid} not COMP"
    dec=struct.unpack_from('<I',b,1)[0]
    boff=struct.unpack_from('<H',b,5)[0]
    foff=struct.unpack_from('<H',b,7)[0]
    fl,tc,lc,lic,dc=struct.unpack_from('<HHHHH',b,foff)
    br=b[9:boff]
    # RAW all: lit|tok|ln
    lit=br[:lic]
    tok=br[lic:lic+tc]
    ln=br[lic+tc:lic+tc+lc]
    assert len(br)==lic+tc+lc, f"{cid} br{len(br)} vs {lic}+{tc}+{lc}"
    # decode lengths per S3.10: need token shorts to know cursor steps
    # tokens: for each tok byte, lit_short=bits7:6, new_dist=bit5, rep/len per spec
    steps=[]
    cur=0
    for tb in tok:
        ls=(tb>>6)&3; nd=(tb>>5)&1
        if nd==0:
            rep=(tb>>3)&3; ls2=tb&7; lim=7
            steps.append((f"ls{ls}",ls==3))
            steps.append((f"ll{ls2}",ls2==7))
        else:
            ls5=tb&0x1F; lim=31
            steps.append((f"ls{ls}",ls==3))
            steps.append((f"ll{ls5}",ls5==31))
    # walk ln cursor
    vals=[]; i=0
    for name,is_esc in steps:
        if not is_esc:
            vals.append((name,"short",None))
        else:
            if i>=len(ln): vals.append((name,"OOB",None)); break
            e=ln[i]; i+=1
            if e==255:
                if i+4>len(ln): vals.append((name,"OOB32",None)); break
                v=struct.unpack_from('<I',ln,i)[0]; i+=4
                vals.append((name,f"ff+u32={v}",v))
            else:
                vals.append((name,f"extra={e}",e))
    # lit run check: first bytes?
    return {"cid":cid,"dec":dec,"boff":boff,"foff":foff,"fl":fl,"tc":tc,"lc":lc,"lic":lic,"dc":dc,
        "tok":tok.hex(),"ln":ln.hex(),"steps":steps,"vals":vals,"ln_rem":len(ln)-i,
        "lit_head":lit[:8].hex(),"lit_tail":lit[-8:].hex() if len(lit)>=8 else lit.hex()}

cands=[("a04","e05"),("a09","e05"),("a14","e05"),("c04","e05"),("a20","e05"),("a25","e05"),("a29","e05"),
        ("a01","e05"),("a06","e05"),("a11","e05"),
        ("b03","e05"),("b05","e05"),("d01","e05"),("d02","e05")]
# note c04 e05 doesn't exist (c04 is e09); use c04 e09
cands2=[]
for cid,algo in cands:
    if cid=="c04": algo="e09"
    # a04 is P0 S41, a09 P500 S41, a14 P1000 S41, c04 P2000 S41, a20 P3000 S47? use S41? a19 is RAW. use a20 S47 for P3000 COMP, a25 S47 P4000, a29 S41 P6000
    cands2.append((cid,algo))
# add P3000/4000 S41 RAW have no COMP; use S47 COMPs already
import sys
out=open(os.path.join(ROOT,"TOKDUMP9.log"),"w")
for cid,algo in cands2:
    try:
        d=parse(cid,algo)
    except Exception as e:
        out.write(f"{cid}.{algo} SKIP {e}\n"); print(f"{cid}.{algo} SKIP {e}"); continue
    out.write(f"{d['cid']}.{algo} dec{d['dec']} t{d['tc']} ln{d['lc']} lit{d['lic']} tok[{d['tok']}] ln[{d['ln']}] rem{d['ln_rem']}\n")
    out.write(f"  steps={d['steps']}\n")
    out.write(f"  vals={d['vals']}\n")
    out.write(f"  lit_head={d['lit_head']} lit_tail={d['lit_tail']}\n")
    print(f"{d['cid']}.{algo} tok[{d['tok']}] ln[{d['ln']}] vals={d['vals']}")
out.close()

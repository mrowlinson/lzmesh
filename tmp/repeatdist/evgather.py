#!/usr/bin/env python3
"""Final evidence gather: print terse lines with all values."""
import subprocess, sys, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16
ENC=D+"/enc"
def show(inp, tag):
    out=inp+".lz2"
    subprocess.run([ENC,inp,out,"0xE05"],capture_output=True)
    r=parse(out,verbose=False); b=r["bytes"]
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP": continue
        br=b[pos+9:pos+info["bo"]]; bs=b[pos+info["bo"]:pos+info["fo"]]
        fb=pos+info["fo"]
        print(f"{tag} blk{blk} dec={info['decoded_size']} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} br={len(br)} bs={len(bs)} ib={info['ib']} lanes={info['lanes']}")
        print(f"  br={br.hex(' ')}")
        print(f"  bs={bs.hex(' ')}")
        print(f"  footer={b[fb:fb+10].hex(' ')}")

# key singles
for f in ["_s_AB100.bin","_s_per16.bin","_p_per32x3k.bin"]:
    # our scan files: _s_AB100.bin? actually _s_AB100.bin? scan0 used _s_AB100? tag AB100 -> _s_AB100.bin
    p=f"{D}/{f}"
    if os.path.exists(p):
        show(p, f)
# sm
from gencyc import gen_cycle
S8=[57,65,73,81,89,97,105,113]
for n in [2,4,8]:
    data=gen_cycle(S8,n,30,5,seed=hash(f"sm{n}")&0xffffffff)
    # use same seeds as scan_small? scan_small used hash(name)&0xffffffff with name smN
    # recompute to match earlier? earlier sm2 used seed=hash("sm2")&0xffffffff
    open(f"{D}/_e_sm{n}.bin","wb").write(data)
    show(f"{D}/_e_sm{n}.bin", f"sm{n}")

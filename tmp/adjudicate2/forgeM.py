#!/usr/bin/env python3
"""Forge mixed lanes: flip leading (accept) + suffix (misdecode)."""
import os, subprocess
from parse import walk, parse_comp
def flip(enc, lane, bit, out):
    src=bytearray(open(enc,"rb").read())
    blocks,_,ok,_=walk(bytes(src)); b=[x for x in blocks if x["tag"]==1][0]
    c=parse_comp(bytes(src),b); ll=c["lane_lens"]
    start=sum(ll[:lane]); pos=c["pos"]; bso=c["bso"]
    abs_off=pos+bso+start+bit//8
    old=src[abs_off]; src[abs_off]=old^(1<<(bit%8))
    open(out,"wb").write(src); return old,src[abs_off]
def dec(enc,cap,ref):
    out=enc+".mdec"
    r=subprocess.run(["./mesh_probe","dec",enc,out,str(cap)],capture_output=True,text=True,cwd=os.path.dirname(os.path.abspath(__file__)))
    ret=None
    for ln in r.stdout.splitlines():
        if ln.startswith("enc="):
            for p in ln.split():
                if p.startswith("dec="): ret=int(p.split("=")[1])
    refb=open(ref,"rb").read()
    if ret==0: return 0,False
    decb=open(out,"rb").read() if os.path.exists(out) else b""
    return ret,(ret==len(refb) and decb==refb)
H=os.path.dirname(os.path.abspath(__file__))
# (enc,ref,lane,bit,desc,expect)
cases=[
    ("enc_multi_C_16xSb3.bin","in_multi_C_16xSb3.bin",1,51,"C l1 lead51","accept"),
    ("enc_multi_C_16xSb3.bin","in_multi_C_16xSb3.bin",1,45,"C l1 suf45","mis/rej"),
    ("enc_multi_D_var8.bin","in_multi_D_var8.bin",5,44,"D l5 lead44","accept"),
    ("enc_multi_D_var8.bin","in_multi_D_var8.bin",5,38,"D l5 suf38","mis/rej"),
    ("enc_multi_G_8xSb3_4xSb5.bin","in_multi_G_8xSb3_4xSb5.bin",1,63,"G l1 sum8 lead63","accept"),
    ("enc_multi_F_12xSb4.bin","in_multi_F_12xSb4.bin",1,65,"F l1 sum8 lead65","accept"),
    ("enc_multi_F_12xSb4.bin","in_multi_F_12xSb4.bin",1,57,"F l1 suf57","mis/rej"),
]
for enc,ref,lane,bit,desc,exp in cases:
    encp=os.path.join(H,enc); refp=os.path.join(H,ref); rl=len(open(refp,"rb").read())
    forged=encp+f".m_l{lane}b{bit}.bin"
    old,new=flip(encp,lane,bit,forged)
    fret,ffull=dec(forged,rl,refp)
    res="ACCEPT" if ffull else ("REJECT" if fret==0 else "MISDECODE")
    print(f"{desc}: {old:#04x}->{new:#04x} ret={fret} {res} (exp {exp})")

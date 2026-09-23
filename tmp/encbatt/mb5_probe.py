#!/usr/bin/env python3
"""R5: probe oracle L0 multi-block HUF schedule + T5 runs."""
import subprocess, struct, sys
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def blocks(blob):
    """walk COMP/RAW blocks + END"""
    out=[];i=0;n=len(blob)
    while i<n:
        t=blob[i]
        if t==0xFF:
            out.append(("END",i,1));i+=1;break
        if t==0x01:
            if i+9>n: out.append(("TRUNC",i,n-i));break
            ds,bo,fo=struct.unpack_from("<IHH",blob,i+1)
            bl=fo+10;out.append(("COMP",i,bl,ds,bo,fo));i+=bl
        elif t==0x00:
            if i+5>n: out.append(("TRUNC",i,n-i));break
            ds=struct.unpack_from("<I",blob,i+1)[0]
            bl=5+ds;out.append(("RAW",i,bl,ds));i+=bl
        else:
            out.append(("UNK",i,t));break
    out.append(("TAIL",i,n-i))
    return out
def alpha(n,k=2):
    return bytes((i%k for i in range(n)))
def show(name,data,sel=0xe00):
    rc,o=enc("oracle_probe",sel,data)
    rc2,p=enc("port_cli",sel,data)
    print(f"--- {name} n={len(data)} orc={len(o)} port={len(p)} {'IDENT' if o==p else 'DIFF'}")
    for b in blocks(o): print("   O:",b)
    if o!=p:
        for b in blocks(p): print("   P:",b)
if __name__=="__main__":
    for n in (16393,16394,16398,16400,17000,20000,32778,32786,49153,49160,50000,65535):
        show(f"alpha-k2",alpha(n))

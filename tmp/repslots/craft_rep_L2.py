#!/usr/bin/env python3
"""craft_rep_L2.py — rep1/2/3 L2 (shortest grammar) decoder acceptance.
Setup 4x new L8 (to satisfy C6), test rep L2.
"""
import subprocess, struct
H="./repslots_probe"
def build(lit,tok,dist,ds):
    tc=len(tok); litc=len(lit); dc=len(dist)
    br=lit+tok+bytes(dist)
    bo=9+len(br); fo=bo
    hdr=struct.pack('<B I H H',0x01,ds,bo,fo)
    ftr=struct.pack('<H H H H H',0x0000,tc,0,litc,dc)
    return hdr+br+ftr+b"\xFF",bo,fo
def replay(lit,toks,distv):
    out=bytearray([lit[0]]); lc=1; dc=0; rec=[1,1,1,1]
    for (lr,new,rep,ml) in toks:
        for k in range(lr): out.append(lit[lc]); lc+=1
        D=distv[dc] if new else rec[rep]
        if new: dc+=1; sel=4
        else: sel=rep
        for k in range(ml): out.append(out[len(out)-D])
        d=D if new else rec[sel]
        for j in range(min(sel,3),0,-1): rec[j]=rec[j-1]
        rec[0]=d
    return bytes(out)
for rep,tokval in [(1,0x08),(2,0x10),(3,0x18)]:
    toks=[(2,True,None,8)]*4+[(0,False,rep,2)]
    distv=[2,4,6,8]; dists=[d-1 for d in distv]
    lit=bytes([0xB0+i for i in range(9)])
    # setup tok: lit2 new L8 => len_short 6 (8-2) => 10 1 00110 = 0xA6
    setup=0xA6
    tok=bytes([setup]*4+[tokval])
    exp=replay(lit,toks,distv)
    ds=len(exp)
    stream,bo,fo=build(lit,tok,dists,ds)
    print(f"\nrep{rep} L2 tok=0x{tokval:02x} ds={ds} bo={bo} fo={fo} C6={fo<ds}")
    print(f" exp={exp.hex(' ')}")
    print(f" stream={stream.hex(' ')}")
    tag=f"CRAFT_R{rep}L2"
    open(f"in_{tag}.bin",'wb').write(stream)
    r=subprocess.run([H,"decode","0xE05",f"in_{tag}.bin",f"dec_{tag}.bin",str(ds)],capture_output=True,text=True)
    print(f" {r.stderr.strip()}")
    dec=open(f"dec_{tag}.bin",'rb').read()
    print(f" dec len={len(dec)} match={dec==exp} {'ACCEPT' if dec==exp else 'REJECT'}")

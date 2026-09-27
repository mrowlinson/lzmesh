import subprocess, os, sys, math
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
PC=R+"/tmp/wt-z-e09finder/port/port_cli"
V=R+"/tmp/verify-y/m9-full/vectors"
C3=0x3779B100; C1=0x995D97CB4C1DB100; C2=0x97CB4C1DB1000000
# (cell, Q, S, kind)
QS=[("s03-n16384-alphabet",1027,632,"U"),("s04-n100000-alphabet",607,257,"U"),
("s07-n4095-alphabet",346,269,"U"),("s07-n65535-alphabet",942,288,"O"),
("s09-n16384-alphabet",1691,1026,"O"),("s11-n4097-alphabet",1370,562,"O"),
("s12-n65536-alphabet",1025,1020,"U"),("s13-n65535-alphabet",1881,1655,"U")]
def run(d,env):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([PC,"enc","e09"],input=d,capture_output=True,timeout=300,env=e)
    return p.stdout,p.stderr.decode()
for c,Q,S,kind in QS:
    d=open(f"{V}/{c}-0xe09.bin","rb").read(); n=len(d)
    w3=d[Q]|d[Q+1]<<8|d[Q+2]<<16; s3=((w3*C3)&0xFFFFFFFF)>>20
    hb=min(21,(n+1).bit_length()-1+5)
    _,err=run(d,{"LZMESH_I5_SLOT":str(s3)})
    writers=[l.split() for l in err.splitlines() if l.startswith("I5SLOT")]
    ops=[(w[1],w[3].split("=")[1]) for w in writers]
    hasS=any(p==str(S) for _,p in ops)
    print(f"{c} Q={Q} S={S} {kind} s3={s3} hb={hb} nwrites={len(ops)} S_in_hist={hasS}")
    print(f"  last6: {ops[-6:]}")
    _,err2=run(d,{"LZMESH_W9_QTRACE":str(Q)})
    for l in err2.splitlines():
        if l.startswith("W9Q"): print(f"  {l}")

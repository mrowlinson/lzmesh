import subprocess, os, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R+"/tmp/z-s13take")
sys.path.insert(0, R+"/tmp/hint-um1")
from u_mb import mb_takes
PC=R+"/tmp/wt-z-s13take/port/port_cli"; OP=R+"/tmp/portrepo/oracle_probe"
V=R+"/tmp/verify-y/m9-full/vectors/s13-n65535-alphabet-0xe09.bin"
d=open(V,"rb").read()
def enc(cli,dd,env={}):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([cli,"enc","e09"],input=dd,capture_output=True,timeout=300,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
ot,_=mb_takes(encbytes=enc(OP,d))
nt,_=mb_takes(encbytes=enc(PC,d))
print(f"ntakes o{len(ot)} n{len(nt)}")
mo={x[0]:x for x in ot}; mn={x[0]:x for x in nt}
Qs=sorted(set(mo)|set(mn))
divs=[Q for Q in Qs if mo.get(Q,(None,))[:4]!=mn.get(Q,(None,))[:4]]
print(f"ndiv={len(divs)}")
for Q in divs:
    print(f"  Q{Q} o={mo[Q][:4] if Q in mo else None} n={mn[Q][:4] if Q in mn else None}")
# liftscan firstdiv o-shape
Qo,So,Lo=12498,9496,4
def has(t,Q,S,L):
    for x in t:
        if x[0]==Q and x[0]-x[3]==S and x[2]==L: return x[:4]
    return None
print("native has o-shape:", has(nt,Qo,So,Lo))
lifts=[]
for W in list(range(Qo-40,Qo))+list(range(So-40,So)):
    dd=bytearray(d); dd[W]^=0xFF
    if dd[W]==d[W]: dd[W]^=0x01
    try: t,_=mb_takes(encbytes=enc(PC,bytes(dd)))
    except Exception: continue
    if has(t,Qo,So,Lo) is not None: lifts.append(W)
print(f"gap stride-1 lifts: {lifts}")

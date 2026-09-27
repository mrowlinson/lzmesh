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
def take_at(t,Q):
    for x in t:
        if x[0]==Q: return x[:4]
    return None
Qo,Qp,So,Sp=12498,12499,9496,9497
for nm,W in (("native",None),("KO@So9496",So),("KO@Sp9497",Sp),("KO@Qo12498",Qo),("KO@Qp12499",Qp)):
    dd=d
    if W is not None:
        dd=bytearray(d); dd[W]^=0xFF
        if dd[W]==d[W]: dd[W]^=0x01
        dd=bytes(dd)
    to,_=mb_takes(encbytes=enc(OP,dd)); tn,_=mb_takes(encbytes=enc(PC,dd))
    print(f"{nm}: oracle@Qo={take_at(to,Qo)} oracle@Qp={take_at(to,Qp)} | port@Qo={take_at(tn,Qo)} port@Qp={take_at(tn,Qp)}")

import subprocess, os, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R+"/tmp/hint-um1")
from u_mb import mb_takes
PC=R+"/tmp/wt-z-e09finder/port/port_cli"; OP=R+"/tmp/portrepo/oracle_probe"
V=R+"/tmp/verify-y/m9-full/vectors"
cells=["s03-n16384-alphabet","s04-n100000-alphabet","s07-n4095-alphabet","s07-n65535-alphabet",
"s09-n16384-alphabet","s11-n4097-alphabet","s12-n65536-alphabet","s13-n65535-alphabet"]
def enc(cli,d):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None)
    p=subprocess.run([cli,"enc","e09"],input=d,capture_output=True,timeout=300,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
for c in cells:
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    ot,_=mb_takes(encbytes=enc(OP,d)); bt,_=mb_takes(encbytes=enc(PC,d))
    fd=next(i for i in range(min(len(ot),len(bt))) if ot[i][:4]!=bt[i][:4])
    print(f"=== {c} fd#{fd}")
    for j in range(max(0,fd-2),fd+3):
        o=ot[j][:4] if j<len(ot) else None; b=bt[j][:4] if j<len(bt) else None
        flag=" " if o==b else "*"
        print(f"  {flag}#{j} o={o} b={b}")

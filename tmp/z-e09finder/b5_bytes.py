import subprocess, os, hashlib
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
PC=R+"/tmp/wt-z-e09finder/port/port_cli"; OP=R+"/tmp/portrepo/oracle_probe"
V=R+"/tmp/verify-y/m9-full/vectors"
cells=["s03-n16384-alphabet","s04-n100000-alphabet","s07-n4095-alphabet","s07-n65535-alphabet",
"s09-n16384-alphabet","s11-n4097-alphabet","s12-n65536-alphabet","s13-n65535-alphabet"]
def enc(cli,d,env={}):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([cli,"enc","e09"],input=d,capture_output=True,timeout=300,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
for c in cells:
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    o=enc(OP,d); s=enc(PC,d); t4=enc(PC,d,{"LZMESH_VEB_TC":"4"}); t0=enc(PC,d,{"LZMESH_VEB_TC":"0"})
    h=lambda b:hashlib.sha256(b).hexdigest()[:16]
    print(f"{c} o{len(o)}/{h(o)}")
    print(f"  stock {len(s)}/{h(s)} {'IDENT' if s==o else ''}  TC4 {len(t4)}/{h(t4)} {'IDENT' if t4==o else ''}  TC0 {len(t0)}/{h(t0)} {'IDENT' if t0==o else ''}")

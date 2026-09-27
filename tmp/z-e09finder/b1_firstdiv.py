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
def lcp(d,a,b,cap=16):
    n=0
    while n<cap and a+n<len(d) and b+n<len(d) and d[a+n]==d[b+n]: n+=1
    return n
for c in cells:
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    ot,_=mb_takes(encbytes=enc(OP,d)); bt,_=mb_takes(encbytes=enc(PC,d))
    fd=None
    for i in range(min(len(ot),len(bt))):
        if ot[i][:4]!=bt[i][:4]: fd=i; break
    if fd is None: print(f"{c}: takes IDENT ({len(ot)} takes) EMISSION-LEVEL"); continue
    om,orun,oml,od=ot[fd][:4]; bm,brun,bml,bd=bt[fd][:4]
    # cover? port take before fd spanning om
    cov=None
    for j in range(fd):
        pm,prun,pml,pd=bt[j][:4]
        if pm<=om<pm+pml: cov=(pm,pml,pd); break
    # takes-before same?
    same=all(ot[j][:4]==bt[j][:4] for j in range(fd))
    print(f"{c}: nt o{len(ot)}/b{len(bt)} fd#{fd} tbSAME={same}")
    print(f"  oQ={om} (ml{oml},d{od},S{om-od},lcp{lcp(d,om-od,om)},run{orun})")
    print(f"  pQ={bm} (ml{bml},d{bd},S{bm-bd},lcp{lcp(d,bm-bd,bm)},run{brun}) cover={cov}")

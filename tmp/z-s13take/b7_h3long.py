import subprocess, os, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R+"/tmp/z-s13take")
sys.path.insert(0, R+"/tmp/hint-um1")
from u_mb import mb_takes
PC=R+"/tmp/wt-z-s13take/port/port_cli"; OP=R+"/tmp/portrepo/oracle_probe"
VF=R+"/tmp/verify-y/m9-full/vectors"; VH=R+"/tmp/verify-y/m9-hold/vectors"
cells=[(VF,"s03-n16384-alphabet"),(VF,"s04-n100000-alphabet"),(VF,"s07-n65535-alphabet"),
(VF,"s09-n16384-alphabet"),(VF,"s12-n65536-alphabet"),(VF,"s13-n65535-alphabet"),
(VH,"s17-n65537-alphabet"),(VH,"s18-n65536-alphabet")]
def enc(cli,dd,env={}):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([cli,"enc","e09"],input=dd,capture_output=True,timeout=600,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
def divs(a,b):
    n=0; fd=None
    for i in range(min(len(a),len(b))):
        if a[i][:4]!=b[i][:4]:
            n+=1
            if fd is None: fd=(i,a[i][:4],b[i][:4])
    return len(a),len(b),n,fd
for V,c in cells:
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    ot,_=mb_takes(encbytes=enc(OP,d))
    nt,_=mb_takes(encbytes=enc(PC,d))
    hl,_=mb_takes(encbytes=enc(PC,d,{"LZMESH_H3_LONGEST":"1"}))
    on,nn,ndn,dfd=divs(ot,nt); _,nh,ndh,dfh=divs(ot,hl)
    print(f"{c}: o{on}/n{nn}/h{nh} ndiv-nat{ndn}(fd{dfd[0] if dfd else None}) ndiv-hl{ndh}(fd{dfh[0] if dfh else None})")
    if dfh: print(f"   hl-firstdiv: o={dfh[1]} h={dfh[2]}")

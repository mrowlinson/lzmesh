import subprocess, os, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R+"/tmp/hint-um1")
from u_mb import mb_takes
PC=R+"/tmp/wt-z-e09finder/port/port_cli"
V=R+"/tmp/verify-y/m9-full/vectors"
# underfire oQs: cell -> (oQ, oml, od)
UQ={"s03-n16384-alphabet":(1027,3,395),"s04-n100000-alphabet":(607,3,350),
"s07-n4095-alphabet":(346,3,77),"s12-n65536-alphabet":(1025,3,5),
"s13-n65535-alphabet":(1881,3,226)}
OQ={"s07-n65535-alphabet":942,"s09-n16384-alphabet":1691,"s11-n4097-alphabet":1370}
KNOBS=[("stock",{}),("VEB_TC=0",{"LZMESH_VEB_TC":"0"}),("T4_LAG=0",{"LZMESH_T4_LAG":"0"}),
("T4_PEEK=0",{"LZMESH_T4_PEEK":"0"}),("U3_IMM=5",{"LZMESH_U3_IMM":"5"}),
("U3_IMM=0",{"LZMESH_U3_IMM":"0"}),("SVISG=0",{"LZMESH_YF_SVISG":"0"}),
("L9CUT=0",{"LZMESH_YF_L9CUT":"0"}),("TC=2",{"LZMESH_VEB_TC":"2"}),("TC=4",{"LZMESH_VEB_TC":"4"})]
def enc(d,env):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([PC,"enc","e09"],input=d,capture_output=True,timeout=300,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
def take_at(t,Q):
    for x in t:
        if x[0]==Q: return (x[2],x[3])
    return None
for c,(Q,ml,od) in UQ.items():
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    row=[]
    for name,env in KNOBS:
        t,_=mb_takes(encbytes=enc(d,env))
        hit=take_at(t,Q)
        row.append(f"{name}={hit if hit else '--'}")
    print(f"{c} oQ{Q}(ml{ml},d{od}):")
    print("  "+" ".join(row))
for c,Q in OQ.items():
    d=open(f"{V}/{c}-0xe09.bin","rb").read()
    row=[]
    for name,env in KNOBS:
        t,_=mb_takes(encbytes=enc(d,env))
        hit=take_at(t,Q)
        row.append(f"{name}={hit if hit else '--'}")
    print(f"{c} OVERFIRE Q{Q} (want MISS):")
    print("  "+" ".join(row))

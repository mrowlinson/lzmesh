#!/usr/bin/env python3
import subprocess, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
P=D+"/probe"
def run(data,name):
    p=os.path.join(D,f"in_{name}.bin"); open(p,'wb').write(data)
    r=subprocess.run([P,p,"0xe05"],capture_output=True,text=True)
    open(os.path.join(D,f"out_{name}.txt"),'w').write(r.stdout)
    return r.stdout
def show(name,out):
    print(f"=== {name} ===")
    for l in out.splitlines():
        if l.startswith("inlen") or l.startswith("block") or "footer" in l or "counts" in l or "tok[" in l or "dist[" in l or "bitstream" in l or "walk total" in l or "enc hex" in l: print(l)
    print()

# init[2]: D2,D3 then run (expect rep2)
out=run(b'AB'*10 + b'CDE'*10 + b'Z'*60, "d2d3_then_run")
show("d2d3_then_run (expect tok2 rep2)",out)
# init[3]: D2,D3,D4 then run (expect rep3)
out=run(b'AB'*10 + b'CDE'*10 + b'FGHI'*8 + b'Z'*60, "d2d3d4_then_run")
show("d2d3d4_then_run (expect tok3 rep3)",out)
# 4 distinct then repeat first (expect rep3)
s2=b'AB'*12; s3=b'CDE'*10; s4=b'FGHI'*8; s5=b'JKLMN'*7; s2b=b'XY'*12
out=run(s2+s3+s4+s5+s2b, "4distinct_repfirst")
show("4distinct_repfirst D=2,3,4,5,2 (expect last rep3)",out)
# 5 distinct then repeat first (expect NEW - evicted)
s6=b'OPQRST'*6
out=run(s2+s3+s4+s5+s6+s2b, "5distinct_repfirst")
show("5distinct_repfirst D=2,3,4,5,6,2 (expect last NEW)",out)
# 3 distinct then repeat first (expect rep2)
out=run(s2+s3+s4+b'XY'*12, "3distinct_repfirst")
show("3distinct_repfirst D=2,3,4,2 (expect last rep2)",out)
# 2 distinct then repeat first (expect rep1)
out=run(s2+s3+b'XY'*12, "2distinct_repfirst")
show("2distinct_repfirst D=2,3,2 (expect last rep1)",out)

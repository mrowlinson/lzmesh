# run.py — build harness, gen cells, encode/decode/MOK, parse. terse.
import os, subprocess, sys, glob, time
ROOT=os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
def sh(cmd, logf=None):
  print(f"+ {cmd}")
  r=subprocess.run(cmd,shell=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  out=r.stdout or ""
  print(out[:4000])
  if logf: open(logf,"a").write(f"$ {cmd}\n{out}\nrc={r.returncode}\n")
  return r,out

open("run.log","w").write(f"run start {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}\n")
# build
r,out=sh("xcrun clang -g -O0 -o harness harness.c -ldl","run.log")
if r.returncode!=0:
  print("build fail"); sys.exit(1)
# gen
r,out=sh("python3 gen.py","run.log")
# encode each
cells=sorted(glob.glob("cells/R3D-*.bin"))
print(f"cells={len(cells)}")
fails=[]
for c in cells:
  base=os.path.splitext(c)[0]
  enc=base+".enc"; dec=base+".dec"
  rr,oo=sh(f"./harness {c} {enc} {dec} e05","run.log")
  if rr.returncode!=0:
    fails.append((c,"mok fail",oo[:500]))
# extra levels for 065
for algo in ["e00","e01","e09"]:
  c="cells/R3D-065.bin"; base="cells/R3D-065"
  enc=f"{base}.{algo}.enc"; dec=f"{base}.{algo}.dec"
  rr,oo=sh(f"./harness {c} {enc} {dec} {algo}","run.log")
# parse all enc
r,out=sh("python3 parser.py cells/*.enc > parse.log 2>&1; cat parse.log","run.log")
print(f"fails={fails}")
open("run.log","a").write(f"fails={fails}\n")

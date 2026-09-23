import subprocess,os,sys
# usage: bisect.py <seed> <alph> <lo> <hi> <from_blocks> <to_blocks> <alg> <outlog>
# finds max n in [lo,hi] with nblocks==from_blocks and min with to_blocks (assumes monotonic step)
seed,alph,lo,hi,fb,tb,alg,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7],sys.argv[8]
D=os.path.dirname(os.path.abspath(__file__))
def nblocks_at(n):
  binf=f"{D}/bisect_{n}.bin"
  subprocess.run(["python3",f"{D}/gen.py",seed,alph,str(n),binf],check=True)
  p=subprocess.run([f"{D}/probe",binf,alg],capture_output=True,text=True)
  txt=p.stdout
  nb=None
  for line in txt.splitlines():
    if "nblocks=" in line: nb=int(line.split("nblocks=")[1].split()[0])
  os.remove(binf)
  return nb,txt
log=open(out,'w')
# linear scan (ranges small, exact)
last_fb=None; first_tb=None
for n in range(lo,hi+1):
  nb,txt=nblocks_at(n)
  # one-line summary
  summ=[]
  for line in txt.splitlines():
    if line.startswith("b") and ("COMP" in line or "RAW" in line): summ.append(line.strip())
  log.write(f"n={n} nblocks={nb} :: {' | '.join(summ)}\n"); log.flush()
  if nb==fb: last_fb=n
  if nb==tb and first_tb is None: first_tb=n
log.write(f"RESULT last{fb}={last_fb} first{tb}={first_tb}\n")
log.close()
print(f"RESULT last{fb}={last_fb} first{tb}={first_tb}")

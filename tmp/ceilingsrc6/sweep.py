import subprocess,sys,os
# usage: sweep.py <seed> <alph> <start> <end> <step> <alg> <outlog>
seed,alph,start,end,step,alg,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],sys.argv[7]
D=os.path.dirname(os.path.abspath(__file__))
log=open(out,'w')
for n in range(start,end+1,step):
  binf=f"{D}/sweep_{n}.bin"
  subprocess.run(["python3",f"{D}/gen.py",seed,alph,str(n),binf],check=True)
  p=subprocess.run([f"{D}/probe",binf,alg],capture_output=True,text=True)
  out_txt=p.stdout+p.stderr
  # parse nblocks, enc, per-block sums
  nblocks="?"
  for line in out_txt.splitlines():
    if "nblocks=" in line: nblocks=line.split("nblocks=")[1].split()[0]
  # compact per-block
  blocks=[]
  for line in out_txt.splitlines():
    if line.startswith("b") and ("COMP" in line or "RAW" in line):
      # b0 COMP ... ds=... sum=... tot=...
      blocks.append(line.strip())
  log.write(f"n={n} nblocks={nblocks} :: {' | '.join(blocks)}\n"); log.flush()
  os.remove(binf)
log.close()

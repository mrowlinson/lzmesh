import subprocess,os,sys
# usage: collapse_hunt.py <alph> <seeds_csv> <start> <end> <step> <alg> <outlog>
alph,seeds,start,end,step,alg,out=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],sys.argv[7]
D=os.path.dirname(os.path.abspath(__file__))
log=open(out,'w')
for s in seeds:
  s=s.strip()
  found=[]
  for n in range(start,end+1,step):
    binf=f"{D}/ch_{s}_{n}.bin"
    subprocess.run(["python3",f"{D}/gen.py",s,alph,str(n),binf],check=True)
    p=subprocess.run([f"{D}/probe",binf,alg],capture_output=True,text=True)
    txt=p.stdout
    nb=None
    for line in txt.splitlines():
      if "nblocks=" in line: nb=int(line.split("nblocks=")[1].split()[0])
    if nb==1:
      # check single RAW whole?
      for line in txt.splitlines():
        if line.startswith("b0"): found.append((n,line.strip()))
    os.remove(binf)
  log.write(f"seed={s} collapse_hits={len(found)} {found[:5]}\n"); log.flush()
log.close()

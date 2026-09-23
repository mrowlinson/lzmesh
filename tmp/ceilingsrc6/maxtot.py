import subprocess,os,sys
# usage: maxtot.py <alph> <size> <seeds_csv> <alg> <outlog>
alph,size,seeds,alg,out=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),sys.argv[4],sys.argv[5]
D=os.path.dirname(os.path.abspath(__file__))
log=open(out,'w')
for s in seeds:
  binf=f"{D}/maxtot_{s}.bin"
  subprocess.run(["python3",f"{D}/gen.py",s.strip(),alph,str(size),binf],check=True)
  p=subprocess.run([f"{D}/probe",binf,alg],capture_output=True,text=True)
  txt=p.stdout
  # max tot
  maxtot=0; maxline=""
  for line in txt.splitlines():
    if "COMP" in line and "tot=" in line:
      tot=int(line.split("tot=")[1].split()[0])
      if tot>maxtot: maxtot=tot; maxline=line.strip()
  nb="?"
  for line in txt.splitlines():
    if "nblocks=" in line: nb=line.split("nblocks=")[1].split()[0]
  log.write(f"seed={s} nblocks={nb} maxtot={maxtot} :: {maxline}\n"); log.flush()
  os.remove(binf)
log.close()

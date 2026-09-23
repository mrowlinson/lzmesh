#!/usr/bin/env python3
# U1 thresh encode+dump
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
import sys
sys.path.insert(0,D)
for Dd in [8,12,40,200,1000]:
  for L in [5,6,7,8]:
    ib=f"{D}/u1_D{Dd}L{L}.bin"; eb=f"{D}/u1_D{Dd}L{L}.enc"
    inb=open(ib,"rb").read()
    e=run([U,"enc",ib,eb,"e05"])
    enc=open(eb,"rb").read()
    w=run([U,"walk",eb,str(len(inb))]).splitlines()
    last=w[-1] if w else "NOWALK"
    # footer quick parse (first block if cmp)
    info=""
    if enc and enc[0]==0x01:
      ds=struct.unpack_from('<I',enc,1)[0]; bo=struct.unpack_from('<H',enc,5)[0]; fo=struct.unpack_from('<H',enc,7)[0]
      flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
      ml,mT,mL,mD=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
      info=f"ds={ds} flags=0x{flags:04x} mL{ml}T{mT}L{mL}D{mD} tok={tok_c} len={len_c} lit={lit_c} dis={dis_c} bo={bo} fo={fo} encl={len(enc)}"
      # tokens/dis if byte-readable
      cur=9
      parts={}
      for mode,cnt,nm in [(ml,lit_c,"lit"),(mT,tok_c,"tok"),(mL,len_c,"len"),(mD,dis_c,"dis")]:
        if mode==0: b=enc[cur:cur+cnt]; cur+=cnt
        elif mode==1: b=enc[cur:cur+(1 if cnt>0 else 0)]; cur+=(1 if cnt>0 else 0)
        else: b=b""
        parts[nm]=(mode,cnt,b)
      for nm in ["tok","dis","len"]:
        mode,cnt,b=parts[nm]
        if mode in (0,1): info+=f" {nm}{b.hex()}"
      # Taken? dis>=1 => TAKEN else NOT (for isolated fresh; run uses rep0)
      taken="TAKEN" if dis_c>=1 else "NOT"
      info+=f" => {taken}"
    elif enc and enc[0]==0x00:
      info=f"RAW encl={len(enc)}"
    else:
      info=f"tag={enc[0]:02x}" if enc else "empty"
    print(f"D{Dd} L{L} n={len(inb)} {e.split()[1] if 'enclen' in e else e} {last} | {info}")

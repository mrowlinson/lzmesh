#!/usr/bin/env python3
# own walk verify: generate inputs, enc via ucloser, walk via ucloser + own py walk
import os,subprocess,random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def pywalk(enc,inlen):
  pos=0; s=0; nb=0
  while True:
    if pos>=len(enc): return f"PY TRUNC {pos} sum={s}"
    t=enc[pos]
    if t==0xFF:
      trail=len(enc)-(pos+1)
      return f"PY blocks={nb} sum={s} inlen={inlen} END={pos} trail={trail} {'MATCH' if s==inlen and trail==0 else 'MISMATCH'}"
    elif t==0x00:
      if pos+5>len(enc): return "PY raw-trunc"
      import struct; ds=struct.unpack_from('<I',enc,pos+1)[0]
      s+=ds; pos+=5+ds; nb+=1
    elif t==0x01:
      if pos+9>len(enc): return "PY cmp-trunc"
      import struct; ds=struct.unpack_from('<I',enc,pos+1)[0]; fo=struct.unpack_from('<H',enc,pos+7)[0]
      s+=ds; pos+=fo+10; nb+=1
    else: return f"PY BADTAG {t:02x} pos={pos}"
    if nb>100000: return "PY many"
random.seed(1234)
cases={}
cases["e0"]=b""
cases["a1"]=b"A"
cases["ab2"]=b"AB"
cases["run10"]=b"A"*10
cases["run21"]=b"A"*21
cases["run22"]=b"A"*22
cases["run30"]=b"A"*30
cases["run100"]=b"A"*100
cases["run1000"]=b"A"*1000
cases["ab100"]=b"AB"*50
cases["abcd200"]=b"ABCD"*50
cases["rand100"]=bytes(random.randrange(256) for _ in range(100))
cases["rand1000"]=bytes(random.randrange(256) for _ in range(1000))
cases["text450"]=(b"the quick brown fox jumps over the lazy dog. "*10)[:450]
for n,b in cases.items():
  open(f"{D}/w_{n}.bin","wb").write(b)
  e=run([U,"enc",f"{D}/w_{n}.bin",f"{D}/w_{n}.enc","e05"])
  enc=open(f"{D}/w_{n}.enc","rb").read() if os.path.getsize(f"{D}/w_{n}.enc")>=0 else b""
  w=run([U,"walk",f"{D}/w_{n}.enc",str(len(b))])
  py=pywalk(enc,len(b))
  hexhead=enc[:16].hex(' ') if enc else "(empty)"
  print(f"{n} inlen={len(b)} {e} | {w.splitlines()[-1] if w else 'NOWALK'} | {py} | head={hexhead}")

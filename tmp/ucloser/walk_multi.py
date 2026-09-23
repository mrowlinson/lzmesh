#!/usr/bin/env python3
import subprocess,random,os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def gen_rand_alpha(n,a,seed):
  r=random.Random(seed); return bytes(r.randrange(a) for _ in range(n))
def gen_words(n,seed):
  r=random.Random(seed); w=[b"the ",b"quick ",b"brown ",b"fox ",b"jumps ",b"over ",b"lazy ",b"dog. ",b"lorem ",b"ipsum "]
  o=b""
  while len(o)<n: o+=r.choice(w)
  return o[:n]
cases={}
cases["rand4-500K"]=gen_rand_alpha(500000,4,7)
cases["words-500K"]=gen_words(500000,8)
cases["counter-500K"]=bytes((i%251) for i in range(500000))
for n,b in cases.items():
  open(f"{D}/w_{n}.bin","wb").write(b)
  e=run([U,"enc",f"{D}/w_{n}.bin",f"{D}/w_{n}.enc","e05"])
  w=run([U,"walk",f"{D}/w_{n}.enc",str(len(b))])
  print(f"{n} {e}")
  for line in w.splitlines(): print("  "+line)

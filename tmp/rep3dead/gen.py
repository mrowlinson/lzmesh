# gen.py — deterministic cell inputs. terse.
import os, struct, sys
OUT="cells"
os.makedirs(OUT,exist_ok=True)

def xs32(s):
  s&=0xFFFFFFFF
  def nxt():
    nonlocal s
    s^=((s<<13)&0xFFFFFFFF); s&=0xFFFFFFFF
    s^=(s>>17); s^=((s<<5)&0xFFFFFFFF); s&=0xFFFFFFFF
    return s
  return nxt

def prand(seed, alpha, n):
  r=xs32(seed); b=bytearray(n)
  for i in range(n):
    b[i]=r()%alpha if alpha<=256 else r()%256
  return b

def reuse_L(seed, alpha, pos, size, L, cycle=None):
  base=prand(seed,alpha,size)
  # auto cycle
  if cycle is None:
    if pos>=600: D=[100,200,300,400]
    elif pos>=100: D=[16,32,48,64]
    elif pos>=40: D=[8,12,16,20]
    else: D=[]
  else: D=list(cycle)
  if D and len(D)>=4 and pos>=64:
    spacing=64 if pos>=600 else 16
    # for large D (062) need spacing 64 still ok
    if pos>=400000: spacing=64
    a=[pos-4*spacing,pos-3*spacing,pos-2*spacing,pos-1*spacing]
    ok=True
    for ai,di in zip(a,D[:4]):
      if ai<0 or ai<di or ai+32>size:
        ok=False; break
    if ok:
      for ai,di in zip(a,D[:4]):
        for k in range(32):
          base[ai+k]=base[ai-di+k]
      # final reuse oldest D1
      d1=D[0]
      if pos>=d1 and pos+L<=size:
        for k in range(L):
          base[pos+k]=base[pos-d1+k]
      return bytes(base)
  # fallback: single reuse if possible
  if pos>=8 and pos+L<=size and L>0:
    d1=8 if cycle is None else cycle[0]
    if pos>=d1:
      for k in range(min(L,size-pos)):
        base[pos+k]=base[pos-d1+k]
  return bytes(base)

def period3(total_n, L, seed=0x6666, prefix=128):
  # total size total_n, prefix random, L bytes ABC, suffix random
  if total_n<=prefix+L:
    total_n=prefix+L+16
  pre=prand(seed,256,prefix)
  per=bytearray()
  abc=b"ABC"
  for i in range(L):
    per.append(abc[i%3])
  suf_len=total_n-prefix-L
  suf=prand(seed^0x9e37,256,suf_len)
  return bytes(pre+per+suf)

def interleave():
  # 4 patterns 64B alpha=4, repeat 20x, + reuse A 64B
  pats=[prand(0xA0+i,4,64) for i in range(4)]
  out=bytearray()
  for _ in range(20):
    for p in pats: out+=p
  out+=pats[0]
  return bytes(out)

cells=[]
def add(cid, data, note=""):
  p=os.path.join(OUT,cid+".bin")
  open(p,"wb").write(data)
  cells.append((cid,len(data),note))
  print(f"{cid} size={len(data)} {note}")

# G1 L1..9 bin small pos128 size512
for i,L in enumerate(range(1,10),start=1):
  cid=f"R3D-{i:03d}"
  d=reuse_L(0x1111,2,128,512,L)
  add(cid,d,f"L={L} alpha=2 pos128")

# G1 256 med pos1024 size4096 L1..9 -> 010..018
for j,L in enumerate(range(1,10),start=10):
  cid=f"R3D-{j:03d}"
  d=reuse_L(0x2222,256,1024,4096,L)
  add(cid,d,f"L={L} alpha=256")

# G2 pos sweep L16 alpha4
pos_list=[(19,0,2048),(20,1024,4096),(21,9500,16384),(22,22000,32768),(23,48500,65536),(24,53000,80000),(25,100000,131072)]
for cid_n,pos,sz in pos_list:
  cid=f"R3D-{cid_n:03d}"
  d=reuse_L(0x3333,4,pos,sz,16)
  add(cid,d,f"pos={pos} sz={sz}")

# G3 alpha sweep L32 pos2048 sz8192
alphas=[(26,2),(27,4),(28,8),(29,16),(30,32),(31,64),(32,128),(33,256)]
for cid_n,al in alphas:
  cid=f"R3D-{cid_n:03d}"
  d=reuse_L(0x4444,al,2048,8192,32)
  add(cid,d,f"alpha={al}")

# G4 size sweep L16 alpha16
sizes=[(34,32,64),(35,128,256),(36,512,1024),(37,2048,4096),(38,8192,16384),(39,32768,65536),(40,131072,262144)]
for cid_n,pos,sz in sizes:
  cid=f"R3D-{cid_n:03d}"
  d=reuse_L(0x5555,16,pos,sz,16)
  add(cid,d,f"pos={pos} sz={sz}")

# G5 d3chain period3
g5=[(41,512,3),(42,512,4),(43,512,5),(44,512,6),(45,1024,8),(46,1024,9),(47,2048,10),(48,2048,16),(49,4096,32),(50,4096,64)]
for cid_n,tot,L in g5:
  cid=f"R3D-{cid_n:03d}"
  d=period3(tot,L)
  add(cid,d,f"period3 tot={tot} L={L}")

# G6 Lsweep rep3shape cycle 100,200,300,400 pos4096 sz8192 alpha8
Ls=[(51,3),(52,5),(53,7),(54,9),(55,12),(56,16),(57,24),(58,32),(59,48),(60,64)]
for cid_n,L in Ls:
  cid=f"R3D-{cid_n:03d}"
  d=reuse_L(0x7777,8,4096,8192,L,cycle=[100,200,300,400])
  add(cid,d,f"cycle100-400 L={L}")

# G7 adv
# 061 small D
d61=reuse_L(0x8888,4,2048,8192,32,cycle=[3,5,9,17])
add("R3D-061",d61,"smallD 3,5,9,17 L32")
# 062 large D
d62=reuse_L(0x9999,16,450000,524288,64,cycle=[100000,200000,300000,400000])
add("R3D-062",d62,"largeD 100K-400K L64")
# 063 interleave
d63=interleave()
add("R3D-063",d63,"interleave 4x64x20+64")
# 064 pure run
d64=b"A"*100000
add("R3D-064",d64,"run A*100K")
# 065 same as 056
d65=reuse_L(0x7777,8,4096,8192,16,cycle=[100,200,300,400])
add("R3D-065",d65,"same056 for levels")

print(f"total {len(cells)} cells")

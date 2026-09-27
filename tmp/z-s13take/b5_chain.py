import subprocess, os, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
PC=R+"/tmp/wt-z-s13take/port/port_cli"
V=R+"/tmp/verify-y/m9-full/vectors/s13-n65535-alphabet-0xe09.bin"
d=open(V,"rb").read()
C3=0x3779B100
def h3(b):
    w=b[0]|(b[1]<<8)|(b[2]<<16); return ((w*C3)&0xFFFFFFFF)>>20
sites=[(12498,9496),(34231,33544),(40660,37239),(41754,37976),(46942,46251),(52348,48708)]
def lcp(a,b):
    l=0
    while b+l<len(d) and d[a+l]==d[b+l]: l+=1
    return l
for Q,S in sites:
    sl=h3(d[Q:Q+3])
    e=dict(os.environ); e["LZMESH_I5_SLOT"]=str(sl)
    e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None)
    p=subprocess.run([PC,"enc","e09"],input=d,capture_output=True,timeout=300,env=e)
    writers=[]
    for ln in p.stderr.decode().splitlines():
        if not ln.startswith("I5SLOT"): continue
        parts=ln.split(); op=parts[1]
        pos=int(parts[3].split("=")[1])
        if pos<Q: writers.append((pos,op))
    # newest-first unique writers (chain order approx = last-store order)
    seen=set(); chain=[]
    for pos,op in reversed(writers):
        if pos not in seen: seen.add(pos); chain.append((pos,op))
    km=[(pos,op,lcp(pos,Q)) for pos,op in chain if d[pos:pos+3]==d[Q:Q+3]]
    print(f"Q{Q} S_oracle={S} slot={sl} nwriters={len(writers)} chainlen={len(chain)} keymatches_newestfirst:")
    for pos,op,lc in km[:8]:
        print(f"   {pos} {op} lcp={lc} {'ORACLE' if pos==S else ''}")

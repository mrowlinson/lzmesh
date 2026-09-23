#!/usr/bin/env python3
"""R19 VIS v4: gate locality bisection (ARCH-VIS leg). Single-byte mutants
of s36 at {7,15,23,31,39,47}: flips localize the take-gate read window.
Out: r19work/vis4.log"""
import glob, subprocess
PORT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r19work"
ORACLE=PORT+"/oracle_probe"; PCLI=PORT+"/port_cli"
R18=PORT+"/results/encbatt-r18"; C1=0x995D97CB4C1DB100
def enc(p,l,d):
    r=subprocess.run([p,"enc","e%02x"%l],input=d,capture_output=True,timeout=60)
    return r.stdout if r.returncode==0 else None
def ft(b):
    if b is None or b[0]!=0x01: return ("RAW",)
    bo=int.from_bytes(b[5:7],"little"); fo=int.from_bytes(b[7:9],"little")
    f=b[fo:fo+10]; modes=int.from_bytes(f[0:2],"little")
    tokc=int.from_bytes(f[2:4],"little"); lenc=int.from_bytes(f[4:6],"little")
    litc=int.from_bytes(f[6:8],"little"); distc=int.from_bytes(f[8:10],"little")
    m=[(modes>>s)&7 for s in (0,3,6,9)]
    if any(x==2 for x in m): return ("HUF",)
    cnt=[litc,tokc,lenc,distc]
    nb=[1 if (c and mm==1) else (0 if c==0 else c) for c,mm in zip(cnt,m)]
    pay=b[9:bo]
    if sum(nb)!=len(pay) or nb[1]==0: return ("UNPARSE",)
    t0=pay[nb[0]]; v1=(t0>>6)&3
    if v1==3:
        if nb[0]+nb[1]>=len(pay): return ("UNPARSE",)
        return (pay[nb[0]+nb[1]]+4,t0)
    return (v1+1,t0)
def h1(d,p,hb):
    w=0
    for i in range(7): w|=d[p+i]<<(8*i)
    return ((w*C1)&0xFFFFFFFFFFFFFFFF)>>(64-hb)
def main():
    import os; os.makedirs(WORK,exist_ok=True)
    f=glob.glob("%s/shard*/vectors/s36-n48-period-0xe01.bin"%R18)[0]
    base=open(f,"rb").read(); n=len(base); hb=min(18,(n+1).bit_length()-1+5)
    log=open(WORK+"/vis4.log","w")
    ot0=ft(enc(ORACLE,1,base)); pt0=ft(enc(PCLI,1,base))
    log.write("base o=%s p=%s\n"%(ot0,pt0))
    for pos in (7,15,23,31,39,47):
        d=bytearray(base); d[pos]^=0xFF
        if d[pos]==0: d[pos]=1
        d=bytes(d)
        ot=ft(enc(ORACLE,1,d)); pt=ft(enc(PCLI,1,d))
        s=[h1(d,i,hb) for i in range(9)]
        col=[i for i in range(1,8) if s[i]==s[8]]
        op=ot[0] if isinstance(ot,tuple) and isinstance(ot[0],int) else ot[0]
        pp=pt[0] if isinstance(pt,tuple) and isinstance(pt[0],int) else pt[0]
        log.write("mut@%d o=%s p=%s slot=%d coll=%s\n"%(pos,op,pp,s[8],col))
    log.close(); print(open(WORK+"/vis4.log").read())
if __name__=="__main__": main()

#!/usr/bin/env python3
import struct, subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
F=D+"/forge_decode"
def sim(lits,toks,lens,dist_vals,init=[1,1,1,1]):
    recent=list(init); out=bytearray(); lit_cur=0; len_cur=0; dist_cur=0; trace=[]
    out.append(lits[lit_cur]); lit_cur+=1
    for ti,t in enumerate(toks):
        lit_short=(t>>6)&3; new=(t>>5)&1
        if new: ls=t&31; lim=31
        else: rep=(t>>3)&3; ls=t&7; lim=7
        if lit_short!=3: lr=lit_short
        else:
            e=lens[len_cur]; len_cur+=1
            if e==255: e=struct.unpack_from('<I',lens,len_cur)[0]; len_cur+=4
            lr=3+e
        for _ in range(lr): out.append(lits[lit_cur]); lit_cur+=1
        if ls!=lim: mc=ls
        else:
            e=lens[len_cur]; len_cur+=1
            if e==255: e=struct.unpack_from('<I',lens,len_cur)[0]; len_cur+=4
            mc=lim+e
        ml=mc+2
        if new: d=dist_vals[dist_cur]; dist_cur+=1; sel=4
        else: sel=rep; d=recent[sel]
        trace.append((ti,t,lr,ml,d,sel,tuple(recent)))
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
        for k in range(ml): out.append(out[len(out)-d])
    return bytes(out),trace
def build(decoded,lits,toks,lens,dsyms):
    region=bytes(lits)+bytes(toks)+bytes(lens)+bytes(dsyms)
    bso=9+len(region); fo=bso
    return struct.pack('<B I H H',0x01,decoded,bso,fo)+region+struct.pack('<H H H H H',0,len(toks),len(lens),len(lits),len(dsyms))
def adec(enc,cap):
    open(D+"/forge.bin",'wb').write(enc)
    r=subprocess.run([F,D+"/forge.bin",str(cap)],capture_output=True,text=True)
    return r.stdout
def parse(out):
    ret=None; data=None
    for l in out.splitlines():
        if l.startswith("elen="): ret=int(l.split("ret=")[1])
    if ret and ret>0:
        for l in out.splitlines():
            if l.startswith("out hex"):
                hp=l.split(":",1)[1].strip().split(); hb=[]
                for h in hp:
                    if h=="...": break
                    hb.append(int(h,16))
                data=bytes(hb[:ret])
    return ret,data

def run_case(name,lits,toks,lens,dsyms,dvals):
    exp,tr=sim(lits,toks,lens,dvals)[:2]
    print(f"=== {name} ===")
    for (ti,t,lr,ml,d,sel,bef) in tr:
        print(f"  T{ti} 0x{t:02x} lr={lr} ml={ml} d={d} sel={sel} bef={bef}")
    blk=build(len(exp),lits,toks,lens,dsyms)
    ret,data=parse(adec(blk+b'\xff',len(exp)+16))
    print(f"  exp len={len(exp)} {exp.hex()[:100]}")
    print(f"  apple ret={ret} {data.hex()[:100] if data else None} {'MATCH' if data==exp else 'MISMATCH'}")
    print()
    return data==exp

# B: 4 new (2,3,4,5) then rep_k. lits 9 distinct.
lits4=b'ABCDEFGHI'
new4=[0xA0]*4
dsyms4=[0x01,0x02,0x03,0x04]; dvals4=[2,3,4,5]
for k,expd in [(0,5),(1,4),(2,3),(3,2)]:
    tok=(0<<6)|(0<<5)|(k<<3)|7  # lit0 repk lenESC
    run_case(f"B rep{k} after 2,3,4,5 (expect d={expd})",lits4,new4+[tok],bytes([10]),dsyms4,dvals4)

# C: 5 new (2,3,4,5,6) then rep3 (expect d=3=D2, D1=2 evicted)
lits5=b'ABCDEFGHIJK'
new5=[0xA0]*5
dsyms5=[0x01,0x02,0x03,0x04,0x05]; dvals5=[2,3,4,5,6]
tok3=(0<<6)|(0<<5)|(3<<3)|7
run_case("C 5new then rep3 (expect d=3, D1 evicted)",lits5,new5+[tok3],bytes([10]),dsyms5,dvals5)
# C2: 5 new then rep0 (expect 6), rep1 (5), rep2 (4)
for k,expd in [(0,6),(1,5),(2,4)]:
    tok=(0<<6)|(0<<5)|(k<<3)|7
    run_case(f"C rep{k} after 5new (expect d={expd})",lits5,new5+[tok],bytes([10]),dsyms5,dvals5)

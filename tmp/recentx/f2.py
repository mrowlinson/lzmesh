#!/usr/bin/env python3
"""MTF forge tests with simulator. Simulates expected output under S3.12 H0, forges block, compares to Apple decoder."""
import struct, subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
F=D+"/forge_decode"

def sim(lits:bytes, toks:list, lens:bytes, dists:list, recent_init=[1,1,1,1]):
    """toks: list of int; dists: list of int distances (already resolved); returns (output bytes, recents trace)"""
    recent=list(recent_init)
    out=bytearray()
    lit_cur=0; len_cur=0; dist_cur=0
    trace=[]
    # first-byte rule
    out.append(lits[lit_cur]); lit_cur+=1
    for ti,t in enumerate(toks):
        lit_short=(t>>6)&3; new=(t>>5)&1
        if new:
            ls=t&31; lim=31
        else:
            rep=(t>>3)&3; ls=t&7; lim=7
        # literal run
        if lit_short!=3:
            lr=lit_short
        else:
            e=lens[len_cur]; len_cur+=1
            if e==255:
                e=struct.unpack_from('<I',lens,len_cur)[0]; len_cur+=4
            lr=3+e
        for _ in range(lr):
            out.append(lits[lit_cur]); lit_cur+=1
        # match len
        if ls!=lim:
            mc=ls
        else:
            e=lens[len_cur]; len_cur+=1
            if e==255:
                e=struct.unpack_from('<I',lens,len_cur)[0]; len_cur+=4
            mc=lim+e
        ml=mc+2
        # distance
        if new:
            d=dists[dist_cur]; dist_cur+=1; sel=4
        else:
            sel=rep; d=recent[sel]
        trace.append((ti,t,lr,ml,d,sel,tuple(recent)))
        # mtf update H0
        for j in range(min(sel,3),0,-1):
            recent[j]=recent[j-1]
        recent[0]=d
        # copy (overlapping forward)
        for k in range(ml):
            out.append(out[len(out)-d])
    return bytes(out), trace, (lit_cur,len_cur,dist_cur)

def build_block(decoded_size, lits, toks, lens, dist_syms):
    tc=len(toks); lc=len(lens); litc=len(lits); dc=len(dist_syms)
    region=bytes(lits)+bytes(toks)+bytes(lens)+bytes(dist_syms)
    bso=9+len(region); fo=bso
    hdr=struct.pack('<B I H H',0x01,decoded_size,bso,fo)
    footer=struct.pack('<H H H H H',0,tc,lc,litc,dc)
    return hdr+region+footer

def apple_dec(enc, cap):
    open(D+"/forge.bin",'wb').write(enc)
    r=subprocess.run([F,D+"/forge.bin",str(cap)],capture_output=True,text=True)
    return r.stdout

def parse_apple(out):
    # returns (ret, bytes or None)
    lines=out.splitlines()
    ret=None; data=None
    for l in lines:
        if l.startswith("elen="):
            # elen=.. cap=.. ret=..
            ret=int(l.split("ret=")[1])
    if ret and ret>0:
        for l in lines:
            if l.startswith("out hex"):
                hexpart=l.split(":",1)[1].strip().split()
                # may contain "..." at end
                hb=[]
                for h in hexpart:
                    if h=="...": break
                    hb.append(int(h,16))
                data=bytes(hb[:ret])
    return ret,data

def test_case(name, lits, toks, lens, dist_syms, dist_vals):
    exp, trace, curs = sim(lits,toks,lens,dist_vals)
    print(f"=== {name} ===")
    print(f"lits={lits} toks={[hex(t) for t in toks]} lens={lens.hex()} dists={dist_vals}")
    for (ti,t,lr,ml,d,sel,bef) in trace:
        print(f"  T{ti} tok=0x{t:02x} litrun={lr} matchlen={ml} d={d} sel={sel} recent_before={bef}")
    print(f"  expected out len={len(exp)} hex={exp.hex()[:120]}")
    blk=build_block(len(exp),lits,toks,lens,dist_syms)
    enc=blk+b'\xff'
    out=apple_dec(enc,len(exp)+16)
    ret,data=parse_apple(out)
    print(f"  apple ret={ret} data={data.hex()[:120] if data else None}")
    if data==exp:
        print("  MATCH under H0")
    else:
        print("  MISMATCH under H0")
    print()
    return data==exp

# Test A: sel0 no-op. T0 new2, T1 new3, T2 rep0(3), T3 rep1(expect 2 under H0)
# tokens: T0 lit2 new len0 (0xA0), T1 lit2 new len0 (0xA0), T2 lit0 rep0 len0 (0x00), T3 lit0 rep1 len ESC
# T3 long to satisfy C6: rep1 len7 ESC extra 10 -> len 19
lits=b'ABCDE'
toks=[0xA0,0xA0,0x00,0x0F]  # 0x0F = lit0 new0 rep1 len7
lens=bytes([10])
dist_syms=bytes([0x01,0x02])  # d2,d3
dist_vals=[2,3]
test_case("A sel0-noop (T3 rep1=D1?)",lits,toks,lens,dist_syms,dist_vals)

# Test A-alt: same but T3 rep2 (expect 2 under H1 shift-duplicate)
toks_alt=[0xA0,0xA0,0x00,0x17]  # rep2 len7
test_case("A-alt T3 rep2 (H1 prediction)",lits,toks_alt,lens,dist_syms,dist_vals)

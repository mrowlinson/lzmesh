#!/usr/bin/env python3
# fliptest: for each lane final byte, flip each bit, trydec. own code.
import os, glob, subprocess, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
TRYDEC=D+"/trydec"
MUT=D+"/_mut.enc"
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
def walk(enc):
    pos=0; n=len(enc); out=[]
    while pos<n:
        tag=enc[pos]
        if tag==0xFF: out.append(("END",pos)); break
        elif tag==0x00:
            ds=u32le(enc,pos+1); out.append(("RAW",pos,ds)); pos+=5+ds
        elif tag==0x01:
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            out.append(("COMP",pos,ds,bo,fo)); pos+=fo+10
        else: break
    return out
def lanes_of(enc,bpos,bo,fo):
    rs=fo-bo
    if rs<=0: return None
    fb=enc[bpos+fo-1]; ib=fb>>3
    if ib<1 or ib>23: return None
    idx_sz=max(4,(7*ib+12)//8)
    if rs<=idx_sz: return None
    pay=rs-idx_sz; idx_off=bpos+bo+pay
    L=[]
    for i in range(7):
        boff=i*ib; byte_off=boff//8; bit_in=boff%8
        lo=idx_off+byte_off
        if lo+4>len(enc): return None
        v=u32le(enc,lo); L.append((v>>bit_in)&((1<<ib)-1))
    s=sum(L); l7=pay-s
    if s>pay or l7<0: return None
    L.append(l7)
    # starts
    starts=[]; acc=0
    for i in range(8):
        starts.append(acc); acc+=L[i]
    return (ib,idx_sz,pay,L,starts)
def trydec(mut_path, raw_path):
    # decode with E05 always (cross-decodes all per gen.log)
    p=subprocess.run([TRYDEC, mut_path, raw_path, "E05"], capture_output=True, text=True)
    out=(p.stdout+p.stderr).strip()
    return (p.returncode==0, out)
def main():
    encs=sorted(glob.glob(D+"/vec_*.enc"))
    total_lanes=0; total_flips=0; ok_flips=0
    # results per lane: (file,blk,lane,len,final_off,final_val, pattern[8] True=OK(PASS/unused) False=FAIL(used))
    results=[]
    # limit? do all 68 bs. progress.
    import sys
    nbs=0
    for ef in encs:
        rf=ef[:-4]+".raw"
        if not os.path.exists(rf): continue
        enc=open(ef,"rb").read()
        for b in walk(enc):
            if b[0]!="COMP": continue
            _,bpos,ds,bo,fo=b
            li=lanes_of(enc,bpos,bo,fo)
            if li is None: continue
            ib,idx,pay,L,starts=li
            nbs+=1
            for lane in range(8):
                ln=L[lane]
                if ln==0: continue
                # final byte absolute offset
                abs_off=bpos+bo+starts[lane]+ln-1
                orig=enc[abs_off]
                pat=[]
                for bit in range(8):
                    mut=bytearray(enc); mut[abs_off]^=(1<<bit)
                    open(MUT,"wb").write(mut)
                    ok,out=trydec(MUT,rf)
                    pat.append(ok)
                    total_flips+=1
                    if ok: ok_flips+=1
                total_lanes+=1
                results.append((os.path.basename(ef),bpos,lane,ln,abs_off,orig,pat,ib))
                # print per lane
                # pattern string bit7..0, P=PASS(OK/unused) F=FAIL(used)
                ps="".join("P" if pat[7-i] else "F" for i in range(8))
                # infer k: low k FAIL, high 8-k PASS? find k
                # k = number of low bits FAIL from bit0 upwards contiguous? check contiguity
                k=None; contig=True
                # expect pat[0..k-1]=False(FAIL), pat[k..7]=True(PASS)
                for kk in range(9):
                    exp=[False]*kk+[True]*(8-kk)
                    if pat==exp:
                        k=kk; break
                if k is None:
                    # non-contiguous
                    contig=False
                    # count PASS
                    k=sum(1 for x in pat if x)  # not meaningful
                # pad zero check if contig and k<8
                pad_ok="n/a"
                if contig and k is not None and k<8:
                    # top 8-k bits should be zero
                    mask=((0xFF>>k)<<k)  # top bits? Actually bits k..7 should be 0. mask = 0xFF ^ ((1<<k)-1)
                    mask2=0xFF ^ ((1<<k)-1) if k>0 else 0xFF
                    pad_ok="ZERO" if (orig & mask2)==0 else f"NZ orig={orig:02x} mask={mask2:02x}"
                elif contig and k==8:
                    pad_ok="FULL(no pad)"
                print(f"LANE {os.path.basename(ef)} blk@{bpos} lane{lane} len={ln} off={abs_off} orig={orig:02x} ib={ib} pat={ps} k={k} contig={contig} pad={pad_ok}", flush=True)
    print(f"SUM bs={nbs} lanes={total_lanes} flips={total_flips} ok(pass)={ok_flips}")
    # summary stats
    contig_n=0; noncontig=0; extra_byte=0; full=0; zero=0; nz=0
    for fn,bpos,lane,ln,off,orig,pat,ib in results:
        # check contig
        found=None
        for kk in range(9):
            if pat==[False]*kk+[True]*(8-kk):
                found=kk; break
        if found is None:
            noncontig+=1
        else:
            contig_n+=1
            if found==0: extra_byte+=1
            elif found==8: full+=1
            else:
                mask2=0xFF ^ ((1<<found)-1)
                if (orig & mask2)==0: zero+=1
                else: nz+=1
    print(f"SUMMARY contig={contig_n} noncontig={noncontig} extrabyte(k=0)={extra_byte} full(k=8)={full} padzero={zero} padNZ={nz}")
    # list noncontig + extra + NZ for inspection
    for fn,bpos,lane,ln,off,orig,pat,ib in results:
        found=None
        for kk in range(9):
            if pat==[False]*kk+[True]*(8-kk):
                found=kk; break
        if found is None or found==0 or (found not in (None,0,8) and (orig & (0xFF ^ ((1<<found)-1)))!=0):
            ps="".join("P" if pat[7-i] else "F" for i in range(8))
            print(f"ANOM {fn} blk@{bpos} lane{lane} len={ln} orig={orig:02x} pat={ps} k={found}")
if __name__=="__main__": main()

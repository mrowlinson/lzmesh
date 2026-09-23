#!/usr/bin/env python3
# parse framing + lane index, re-derive. own code.
import os, glob, struct, math
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
def walk(enc, raw_len):
    pos=0; n=len(enc); blocks=[]; raw_sum=0; err=None
    while pos<n:
        tag=enc[pos]
        if tag==0xFF:
            if pos!=n-1: err=f"END not final pos={pos} n={n}"
            blocks.append(("END",pos))
            pos+=1; break
        elif tag==0x00:
            if pos+5>n: err="raw trunc header"; break
            ds=u32le(enc,pos+1)
            bl=5+ds
            if ds==0: err="raw ds0"
            blocks.append(("RAW",pos,ds,bl))
            raw_sum+=ds; pos+=bl
        elif tag==0x01:
            if pos+9>n: err="comp trunc header"; break
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            bl=fo+10; rem=n-pos
            c1=rem>=9; c2=ds!=0; c3=ds<=0x7fffffff; c4=bo>=9; c5=bo<=fo; c6=fo<ds; c7=fo+10<rem
            ok=c1 and c2 and c3 and c4 and c5 and c6 and c7
            if not ok:
                err=f"comp C fail pos={pos} ds={ds} bo={bo} fo={fo} rem={rem} {[c1,c2,c3,c4,c5,c6,c7]}"
                blocks.append(("COMP-BAD",pos,ds,bo,fo,bl))
                break
            # footer
            fp=pos+fo
            flags=u16le(enc,fp); tc=u16le(enc,fp+2); lc=u16le(enc,fp+4); litc=u16le(enc,fp+6); dc=u16le(enc,fp+8)
            c8=tc!=0; c9=tc<=ds; c10=lc<=ds; c11=litc<=ds; c12=dc<=tc
            fok=c8 and c9 and c10 and c11 and c12
            if not fok:
                err=f"footer C fail pos={pos} flags={flags:04x} tc={tc} lc={lc} litc={litc} dc={dc} ds={ds}"
            blocks.append(("COMP",pos,ds,bo,fo,bl,flags,tc,lc,litc,dc))
            raw_sum+=ds; pos+=bl
        else:
            err=f"badtag {tag:02x} at {pos}"; break
    term_ok = (len(blocks)>0 and blocks[-1][0]=="END" and pos==n)
    sum_ok = (raw_sum==raw_len)
    return blocks, raw_sum, term_ok, sum_ok, err
def parse_index(enc, bpos, bo, fo):
    rs=fo-bo
    if rs<=0: return None
    reg=enc[bpos+bo:bpos+fo]
    fb=reg[-1]
    ib_top5=fb>>3
    ib_low5=fb&0x1F
    ib_full=fb
    out={}
    for name,ib in [("top5",ib_top5),("low5",ib_low5),("full",ib_full)]:
        if ib<1 or ib>31:
            out[name]=(ib,None,"ib range"); continue
        # formula hypothesis A: max(4,(7*ib+12)//8)
        idx_sz=max(4,(7*ib+12)//8)
        if rs<=idx_sz:
            out[name]=(ib,idx_sz,"rs<=idx"); continue
        pay=rs-idx_sz
        # read fields LSB-first from full enc (allow overread into footer)
        # index bytes start at bpos+bo+pay
        idx_off=bpos+bo+pay
        lanes=[]
        ok=True
        for i in range(7):
            boff=i*ib; byte_off=boff//8; bit_in=boff%8
            # load u32le at idx_off+byte_off from enc (need 4 bytes in file)
            lo=idx_off+byte_off
            if lo+4>len(enc):
                ok=False; break
            v=u32le(enc,lo)
            f=(v>>bit_in) & ((1<<ib)-1 if ib<32 else 0xFFFFFFFF)
            lanes.append(f)
        if not ok:
            out[name]=(ib,idx_sz,"load OOB"); continue
        s=sum(lanes); l7=pay-s
        plausible=(s<=pay and l7>=0)
        # spare check
        # build idx_val
        idx_bytes=enc[idx_off:idx_off+idx_sz]
        idx_val=0
        for b in range(idx_sz): idx_val|=(idx_bytes[b]<<(b*8))
        total=idx_sz*8
        spare_len=total-5-7*ib
        spare=None
        if spare_len>0:
            spare=(idx_val>>(7*ib)) & ((1<<spare_len)-1)
        elif spare_len==0:
            spare=0
        else:
            spare="neg"
        top5check=idx_val>>(total-5) if total>=5 else None
        out[name]=(ib,idx_sz,pay,lanes,l7,plausible,spare,top5check,fb)
    return {"rs":rs,"fb":fb,"hyps":out}
def main():
    encs=sorted(glob.glob(D+"/vec_*.enc"))
    print(f"FILES={len(encs)}")
    tot_blocks=0; tot_comp=0; tot_raw=0; tot_bs_nonempty=0
    walk_ok=0; sum_ok_n=0; term_ok_n=0
    ib_match=0; ib_total=0
    top5_pass=0; low5_pass=0; full_pass=0; bs_total=0
    spare_zero=0; spare_nonzero=0
    lane0_extra_list=[]
    msb_plaus=0
    # per-file
    for ef in encs:
        rf=ef[:-4]+".raw"
        enc=open(ef,"rb").read(); raw=open(rf,"rb").read() if os.path.exists(rf) else b""
        blocks,rsum,tok,sok,err=walk(enc,len(raw))
        tot_blocks+=len([b for b in blocks if b[0] in ("RAW","COMP")])
        tot_comp+=len([b for b in blocks if b[0]=="COMP"])
        tot_raw+=len([b for b in blocks if b[0]=="RAW"])
        if err is None and tok and sok: walk_ok+=1
        if sok: sum_ok_n+=1
        if tok: term_ok_n+=1
        if err: print(f"WALK-FAIL {os.path.basename(ef)} err={err} tok={tok} sok={sok} rsum={rsum} raw={len(raw)}")
        # lane parse per comp
        for b in blocks:
            if b[0]!="COMP": continue
            _,bpos,ds,bo,fo,bl,flags,tc,lc,litc,dc=b
            rs=fo-bo
            if rs==0: continue
            tot_bs_nonempty+=1
            pi=parse_index(enc,bpos,bo,fo)
            if pi is None: continue
            bs_total+=1
            hyps=pi["hyps"]
            # top5
            t=hyps["top5"]
            # t = (ib,idx_sz,pay,lanes,l7,plaus,l7?,spare,top5check,fb) or short
            if len(t)>=9 and t[5]==True:
                top5_pass+=1
                ib=t[0]; pay=t[2]; lanes=t[3]; l7=t[4]; spare=t[6]
                mx=max(max(lanes),l7) if lanes else l7
                if mx>0:
                    exp=math.floor(math.log2(mx))+1
                    ib_total+=1
                    if exp==ib: ib_match+=1
                    else:
                        print(f"IB-MISMATCH {os.path.basename(ef)} blk@{bpos} ib={ib} maxlane={mx} exp={exp} lanes={lanes+[l7]} rs={rs} idx={t[1]} pay={pay} flags={flags:04x}")
                # spare
                if spare==0: spare_zero+=1
                else: spare_nonzero+=1; print(f"SPARE-NZ {os.path.basename(ef)} blk@{bpos} ib={ib} spare={spare} idx_sz={t[1]} rs={rs} fb={pi['fb']:02x}")
                # lane0 extra
                H=sum(1 for m in [flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7] if m==2)
                l0=lanes[0]; others=lanes[1:]+[l7]
                avg=sum(others)/len(others) if others else 0
                lane0_extra_list.append((os.path.basename(ef),bpos,H,l0,others,round(l0-avg,1),rs,t[1],pay))
                # MSB-first alternative: parse fields MSB-first? quick check: interpret index bytes as big-endian bitstream
                # build bit array MSB-first: bit k = bit (7-(k%8)) of byte (k//8)? try, see if plausible
                idx_off=bpos+bo+pay; idx_sz=t[1]
                idx_bytes=enc[idx_off:idx_off+idx_sz]
                # MSB-first fields: field i starts at bit i*ib from MSB of byte0? i.e., bit pos from 0, byte=b//8, bit_in_byte=7-(b%8)
                def get_msb(i):
                    v=0
                    for k in range(ib):
                        bpos_bit=i*ib+k
                        by=bpos_bit//8; bi=7-(bpos_bit%8)
                        if by>=idx_sz: return None
                        bit=(idx_bytes[by]>>bi)&1
                        v=(v<<1)|bit
                    return v
                try:
                    mlanes=[get_msb(i) for i in range(7)]
                    if None not in mlanes:
                        ms=sum(mlanes); ml7=pay-ms
                        if ms<=pay and ml7>=0:
                            msb_plaus+=1
                except: pass
            # low5/full pass counts
            l=hyps["low5"]
            if len(l)>=9 and l[5]==True: low5_pass+=1
            f=hyps["full"]
            if len(f)>=9 and f[5]==True: full_pass+=1
            # print first few for inspection
            if bs_total<=5:
                print(f"BS {os.path.basename(ef)} blk@{bpos} ds={ds} bo={bo} fo={fo} rs={rs} fb={pi['fb']:02x} flags={flags:04x} tc={tc} lc={lc} litc={litc} dc={dc}")
                for hn in ["top5","low5","full"]:
                    print(f"  {hn}: {hyps[hn]}")
    print(f"SUM blocks={tot_blocks} comp={tot_comp} raw={tot_raw} bs_nonempty={tot_bs_nonempty} bs_parsed={bs_total}")
    print(f"SUM walk_ok={walk_ok}/{len(encs)} sum_ok={sum_ok_n} term_ok={term_ok_n}")
    print(f"SUM top5_plaus={top5_pass}/{bs_total} low5_plaus={low5_pass}/{bs_total} full_plaus={full_pass}/{bs_total} msb_plaus={msb_plaus}/{bs_total}")
    print(f"SUM ib_formula_match={ib_match}/{ib_total} spare_zero={spare_zero} spare_nz={spare_nonzero}")
    # lane0 extra stats by H
    from collections import defaultdict
    byH=defaultdict(list)
    for fn,bpos,H,l0,others,extra,rs,idx,pay in lane0_extra_list:
        byH[H].append(extra)
    for H in sorted(byH):
        vals=byH[H]
        vals_sorted=sorted(vals)
        avg=sum(vals)/len(vals)
        print(f"LANE0-EXTRA H={H} n={len(vals)} avg={avg:.1f} min={min(vals)} max={max(vals)} median={vals_sorted[len(vals)//2]}")
        # print few
        for row in [r for r in lane0_extra_list if r[2]==H][:3]:
            print(f"  ex {row[0]} blk@{row[1]} l0={row[3]} others={row[4]} extra={row[5]} rs={row[6]} idx={row[7]} pay={row[8]}")
    # dump all lane tables for PADDING.md evidence
    print("---LANE-TABLE---")
    for fn,bpos,H,l0,others,extra,rs,idx,pay in lane0_extra_list:
        print(f"{fn} blk@{bpos} H={H} l0={l0} oth={others} extra={extra} rs={rs} idx={idx} pay={pay}")
if __name__=="__main__": main()

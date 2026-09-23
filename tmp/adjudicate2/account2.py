#!/usr/bin/env python3
"""Account round2."""
import glob
from parse import walk, parse_comp, lane_bits_le
import math
def hexb(b): return " ".join(f"{x:02x}" for x in b)
for p in sorted(glob.glob("enc_single2_*.bin")) + sorted(glob.glob("enc_multi_[FGH]_*.bin")):
    src = open(p, "rb").read()
    blocks, epos, ok, reason = walk(src)
    print(f"\n=== {p} ===")
    for b in blocks:
        if b["tag"] != 1: continue
        c = parse_comp(src, b)
        print(f"modes L{c['mode_lit']}T{c['mode_tok']}N{c['mode_len']}D{c['mode_dis']} tok={c['tokc']} len={c['lenc']} lit={c['litc']} dis={c['disc']} bs={c['bs_len']} lanes={c.get('lane_lens')}")
        pays=c.get("pays",{}); dis_pay=pays.get("dis")
        if c["mode_dis"]==1 and dis_pay and len(dis_pay)==1:
            s=dis_pay[0]; print(f" dis-REPEAT sym={s:#04x} sb={s>>3} low={s&7} cnt={c['disc']}"); syms=[s]*c["disc"]
        elif c["mode_dis"]==0 and dis_pay is not None:
            syms=list(dis_pay); print(f" dis-RAW {len(syms)}: {[f'{s:#04x}/{s>>3}/{s&7}' for s in syms]}")
        else:
            print(f" dis mode {c['mode_dis']} cnt {c['disc']} (HUFFMAN or ?)"); syms=None
        lps=c.get("lane_payloads"); ll=c.get("lane_lens")
        if lps is not None and ll is not None and syms is not None and c['mode_lit']!=2 and c['mode_tok']!=2 and c['mode_len']!=2:
            # pure only
            N=len(syms)
            for j in range(8):
                idxs=[i for i in range(N) if i%8==j]
                ssum=sum(syms[i]>>3 for i in idxs) if idxs else 0
                obs=ll[j]; predU=0 if ssum==0 else math.ceil(ssum/8); predR=0 if ssum==0 else math.ceil((ssum+1)/8)
                mark="both-ok" if obs==predU==predR else ("U-only" if obs==predU else ("R-only" if obs==predR else "NEITHER"))
                print(f"  lane{j} k={len(idxs)} sum={ssum} obs={obs} U={predU} R={predR} {mark} pay={hexb(lps[j]) if obs else '-'}")
                if obs and ssum:
                    bits=lane_bits_le(lps[j])
                    print(f"    bit@{ssum}={bits[ssum] if ssum < len(bits) else 'oob'} padR={bits[ssum+1:obs*8]}")
        elif lps is not None:
            for j,(ln,pb) in enumerate(zip(ll,lps)):
                print(f"  lane{j} len{ln} pay={hexb(pb[:8])}{'...' if ln>8 else ''} (mixed, skip accounting)")

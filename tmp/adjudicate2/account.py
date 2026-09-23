#!/usr/bin/env python3
"""Detailed suffix accounting: symbols, sb, lanes, payload bits."""
import os, glob
from parse import walk, parse_comp, sb_low, suffix_of_d, lane_bits_le

def hexb(b): return " ".join(f"{x:02x}" for x in b)

for p in sorted(glob.glob("enc_single_*.bin")) + sorted(glob.glob("enc_multi_*.bin")):
    src = open(p, "rb").read()
    blocks, epos, ok, reason = walk(src)
    print(f"\n=== {p} walk={ok} nblk={len(blocks)} ===")
    for b in blocks:
        if b["tag"] != 1: continue
        c = parse_comp(src, b)
        print(f"blk ds={c['ds']} flags={c['flags']:#06x} modes=L{c['mode_lit']}T{c['mode_tok']}N{c['mode_len']}D{c['mode_dis']} tok={c['tokc']} len={c['lenc']} lit={c['litc']} dis={c['disc']} br={c['br_len']} bs={c['bs_len']} ib={c.get('index_bits')} lanes={c.get('lane_lens')} err={c.get('errors')}")
        # distance symbols
        pays = c.get("pays", {})
        dis_pay = pays.get("dis")
        if c["mode_dis"] == 0 and dis_pay is not None:
            syms = list(dis_pay)
            print(f"  dis-RAW syms={len(syms)}: {[f'{s:#04x}(sb={s>>3},low={s&7})' for s in syms[:20]]}{'...' if len(syms)>20 else ''}")
        elif c["mode_dis"] == 1 and dis_pay is not None and len(dis_pay) == 1:
            s = dis_pay[0]
            print(f"  dis-REPEAT sym={s:#04x} sb={s>>3} low={s&7} count={c['disc']}")
            syms = [s] * c["disc"]
        elif c["mode_dis"] == 2:
            print(f"  dis-HUFFMAN count={c['disc']} (symbols in lanes, need decode)")
            syms = None
        else:
            print(f"  dis-? pay={dis_pay}")
            syms = None
        # lane payloads
        lps = c.get("lane_payloads")
        ll = c.get("lane_lens")
        if lps is not None:
            for i, (ln, pb) in enumerate(zip(ll, lps)):
                if ln == 0:
                    print(f"  lane{i}: len0")
                else:
                    print(f"  lane{i}: len{ln} pay={hexb(pb)} bits={ ''.join(str(k) for k in lane_bits_le(pb)[:min(24,ln*8)]) }")
        # per-lane sb sums (if syms known)
        if syms is not None and lps is not None:
            N = len(syms)
            for j in range(8):
                idxs = [i for i in range(N) if i % 8 == j]
                if not idxs:
                    ssum = 0; k = 0
                else:
                    ssum = sum(syms[i] >> 3 for i in idxs); k = len(idxs)
                obs_len = ll[j]
                # predictions: UCLOSER ceil(sum/8) (0 if sum=0? 0 bytes), REPEATDIST ceil((sum+1)/8) if sum>0 else 0
                import math
                predU = 0 if ssum == 0 else math.ceil(ssum / 8)
                predR = 0 if ssum == 0 else math.ceil((ssum + 1) / 8)
                mark = ""
                if obs_len == predU == predR: mark = "both-ok"
                elif obs_len == predU: mark = "UCLOSER-only"
                elif obs_len == predR: mark = "REPEATDIST-only"
                else: mark = "NEITHER!"
                print(f"    lane{j}: k={k} sum={ssum} obs={obs_len} U={predU} R={predR} -> {mark}")
                # top-bit check if obs>0 and sum>0
                if obs_len > 0 and ssum > 0:
                    bits = lane_bits_le(lps[j])
                    # bit at position sum (0-indexed): bits[ssum] (if within byte)
                    if ssum < len(bits):
                        bsum = bits[ssum]
                    else:
                        bsum = "oob"
                    # pad above sum+1: bits[ssum+1 : obs_len*8] should be 0 (REPEATDIST) or ? (UCLOSER: bits[ssum:] pad?)
                    padR = bits[ssum+1 : obs_len*8] if ssum+1 < len(bits) else []
                    padU = bits[ssum : obs_len*8] if ssum < len(bits) else []
                    print(f"      bit@{ssum}={bsum} padR(sum+1..)={padR} padU(sum..)={padU}")

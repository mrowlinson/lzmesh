#!/usr/bin/env python3
"""tie1v2 — exact 1v2: 3-setup [D2,D1,Dx], Ls=D1-1, S1@last_start, S2 inside. Force ult equality."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen2a import filler_pool, run_enc, parse_one, replay_all, TAIL, SEP
from tie0v1 import check_tie

def build_1v2(D1, D2, Dx=32, L=4, pre=64, gap=8):
    assert D1 > D2, "need D1>D2 for S1<S2"
    Ls = D1 - 1
    assert Ls >= 9
    diff = D1 - D2
    assert diff + L <= Ls, f"diff+L {diff+L} > Ls {Ls}"
    order = [D2, D1, Dx]  # setup0 D2, setup1 D1, setup2 Dx
    # layout
    # prefix 0..pre-1
    # s0 pre..pre+Ls-1
    # g1 pre+Ls..pre+Ls+gap-1
    # s1 pre+Ls+gap..pre+2Ls+gap-1
    # g2 pre+2Ls+gap..pre+2Ls+2gap-1
    # s2 pre+2Ls+2gap..pre+3Ls+2gap-1 (last)
    s0 = pre; g1 = pre+Ls; s1 = pre+Ls+gap; g2 = pre+2*Ls+gap; s2 = pre+2*Ls+2*gap
    Pend = pre+3*Ls+2*gap  # sep at Pend, P=Pend+1
    P = Pend+1
    S1 = P-D1; S2 = P-D2
    assert S1 == s2, f"S1 {S1} != s2 {s2}"
    assert s2 < S2 < s2+Ls, f"S2 {S2} not inside last setup"
    # setup target ranges with their D
    ranges = [(s0, s0+Ls, order[0]), (s1, s1+Ls, order[1]), (s2, s2+Ls, order[2])]
    def ult(o):
        # resolve to filler (prefix/gap) by following setup copies
        while True:
            hit = None
            for (a,b,d) in ranges:
                if a <= o < b:
                    hit = (a,d); break
            if hit is None:
                return o
            o = o - hit[1]
            assert o >= 0
    # equality pairs: need buf[S1+k]==buf[S2+k] -> ult equal
    pairs = []
    for k in range(L):
        u1 = ult(S1+k); u2 = ult(S2+k)
        pairs.append((u1,u2))
    # filler assignment: offsets 0..Pend-1 that are filler (not in setup ranges)
    # assign in increasing order, copying for pairs.
    # Build map: filler offset -> value. For pairs, ensure equal by copying later from earlier.
    # Collect constraints: u2 must equal u1 (if u1<u2) else vice versa.
    copy_from = {}  # dest -> src
    for (u1,u2) in pairs:
        if u1 == u2: continue
        if u1 < u2: copy_from[u2] = u1
        else: copy_from[u1] = u2
    pool = filler_pool(); pi = 0
    buf = bytearray(b'\x00' * (Pend+1+L+len(TAIL)))  # over-alloc, trim later
    # We'll build sequentially 0..Pend (sep), using filler pool + copies + setup copies.
    # Need filler values dict for copy sources (must be assigned before dest since src<dest).
    for o in range(Pend+1):  # 0..Pend inclusive (Pend=sep)
        # check if setup target
        is_setup = None
        for (a,b,d) in ranges:
            if a <= o < b:
                is_setup = d; break
        if o == Pend:
            buf[o] = SEP
        elif is_setup is not None:
            buf[o] = buf[o - is_setup]
        else:
            # filler
            if o in copy_from:
                src = copy_from[o]
                # src must already be assigned (src<o, and src is filler? src could be setup? No, ult returns filler, so src filler, <o, assigned)
                buf[o] = buf[src]
            else:
                # check if this o is a src for later dest? Still assign fresh unique.
                buf[o] = pool[pi]; pi += 1
    # test L from S1 (==S2)
    for k in range(L):
        buf[P+k] = buf[S1+k]
    # tail
    for k,tb in enumerate(TAIL):
        buf[P+L+k] = tb
    total = P+L+len(TAIL)
    data = bytes(buf[:total])
    return data, P, S1, S2, Ls, pairs

if __name__ == "__main__":
    for (D1,D2) in [(28,24),(24,20),(20,16),(28,20)]:
        try:
            data,P,S1,S2,Ls,pairs = build_1v2(D1,D2,Dx=32,L=4)
            a0,a1,c0,c1,b0,b1 = check_tie(data,P,D1,D2,4)
            # also check Dx non-match (slot0 should NOT match)
            Dx=32
            ax = data[P:P+4] == data[P-Dx:P-Dx+4]
            print(f"1v2 {D1}vs{D2} Ls={Ls} P={P} S1={S1} S2={S2} pairs={pairs} tiechk=({a0},{a1},{c0},{c1},{b0},{b1}) Dxmatch={ax} len={len(data)}")
            enc,info = run_enc(data,f"T1v2_{D1}_{D2}")
            print(f"  {info} enc={len(enc)}")
            blks,comps,raws = parse_one(enc)
            print(f"  comps={len(comps)} raws={len(raws)}")
            for b,det in replay_all(blks):
                from parse2a import fmt_block
                print("  "+fmt_block(b).replace("\n","\n  "))
                for d in det: print(f"    {d}")
        except Exception as e:
            import traceback; print(f"1v2 {D1}vs{D2} ERR {e}\n{traceback.format_exc()}")

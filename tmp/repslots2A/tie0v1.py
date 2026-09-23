#!/usr/bin/env python3
"""tie2a — exact 0v1/1v2 builders. 0v1: 2-setup, Ls=D1-1, S1@setup1start, S0 gap=D28-safe."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen2a import filler_pool, run_enc, parse_one, replay_all, TAIL, SEP

def build_0v1(D0, D1, L=4, pre=64, gap=8):
    """Recent [D0,D1,1,1], tie D0vD1 L. Ls=D1-1 aligns S1@setup1start."""
    Ls = D1 - 1
    assert Ls >= 9, f"Ls {Ls} <9, D1 too small"
    assert L <= (D0 - D1) or (D0 > D1), "need D0>D1 for S0 gap room? diff>=L for full gap"
    # Actually max L full gap = D0-D1. Require L <= diff.
    pool = filler_pool(); pi = 0
    def nxt(n):
        nonlocal pi
        o = bytes(pool[pi:pi+n]); pi += n
        return bytearray(o)
    buf = bytearray()
    buf += nxt(pre)  # 0..pre-1
    # setup0 D1 Ls
    cur = len(buf)
    assert cur == pre
    for k in range(Ls):
        buf.append(buf[cur - D1 + k])
    # gap (will patch S0 part later after S1 known? S1=setup1start=pre+Ls+gap, S1 bytes=buf[S1-D0..] which is in setup0/prefix, known now)
    gap_start = len(buf)
    buf += nxt(gap)
    # setup1 D0 Ls
    s1_start = len(buf)  # == pre+Ls+gap
    for k in range(Ls):
        buf.append(buf[s1_start - D0 + k])
    # sep
    buf.append(SEP)
    P = len(buf)
    S0 = P - D0; S1 = P - D1
    # verify alignment: S1 should be s1_start
    # P=pre+2Ls+gap+1, S1=P-D1=pre+2Ls+gap+1-D1. s1_start=pre+Ls+gap. Equal iff Ls+1-D1=0 iff Ls=D1-1. Yes.
    assert S1 == s1_start, f"S1 {S1} != s1_start {s1_start}"
    # S0 should be in gap: gap_start <= S0 < s1_start
    assert gap_start <= S0 < s1_start, f"S0 {S0} not in gap [{gap_start},{s1_start})"
    assert S0 + L <= s1_start, f"S0+L {S0+L} overflows gap (need L<=diff={D0-D1})"
    # set S0 gap bytes = S1 bytes (S1 known: buf[S1:S1+L])
    s1_bytes = bytes(buf[S1:S1+L])
    for k in range(L):
        buf[S0 + k] = s1_bytes[k]
    # test L = S1 bytes
    for k in range(L):
        buf.append(buf[S1 + k])  # == s1_bytes[k], but use S1 to be explicit (S1<P, valid)
    buf += TAIL
    return bytes(buf), P, S0, S1, Ls

def check_tie(data, P, D0, D1, L):
    a0 = data[P:P+L] == data[P-D0:P-D0+L]
    a1 = data[P:P+L] == data[P-D1:P-D1+L]
    # caps: next byte differs for both (or end)
    c0 = True; c1 = True
    if P+L < len(data):
        if P-D0+L < len(data): c0 = data[P+L] != data[P-D0+L]
        if P-D1+L < len(data): c1 = data[P+L] != data[P-D1+L]
    # backward
    b0 = True; b1 = True
    if P > 0:
        if P-D0-1 >= 0: b0 = data[P-1] != data[P-D0-1]
        if P-D1-1 >= 0: b1 = data[P-1] != data[P-D1-1]
    return a0, a1, c0, c1, b0, b1

if __name__ == "__main__":
    for (D0, D1) in [(32,28),(28,24),(24,20),(32,24)]:
        try:
            data, P, S0, S1, Ls = build_0v1(D0, D1, L=4)
            print(f"0v1 {D0}vs{D1} Ls={Ls} P={P} S0={S0} S1={S1} chk={check_tie(data,P,D0,D1,4)} len={len(data)}")
            enc, info = run_enc(data, f"T0v1_{D0}_{D1}")
            print(f"  {info} enc={len(enc)}")
            blks, comps, raws = parse_one(enc)
            print(f"  comps={len(comps)} raws={len(raws)}")
            for b, det in replay_all(blks):
                from parse2a import fmt_block
                print("  " + fmt_block(b).replace("\n","\n  "))
                for d in det: print(f"    {d}")
        except Exception as e:
            import traceback; print(f"0v1 {D0}vs{D1} ERR {e}\n{traceback.format_exc()}")

#!/usr/bin/env python3
"""Rep-slot short-match probe. HEAD+P1+GAP+P2(=P1)+GAP2+P3(=P1[:L])+TAIL.
P2 (40B @D) establishes recent[0]=D. P3 (L bytes) is rep-0 candidate at same D."""
import os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk, parse_footer, split_byte_region, decode_token_byte
from sweep_gain import encode, analyze

HERE = os.path.dirname(os.path.abspath(__file__))

def gen_rep(L, D=512, seed=1234, H=256, P1N=40, TAILN=32, ctrl=False):
    assert D > P1N
    rng = random.Random(seed)
    head = b'A' * H
    p1 = bytes(rng.randrange(256) for _ in range(P1N))
    gap = bytes(rng.randrange(256) for _ in range(D - P1N))
    p2 = bytes(p1)  # full 40B copy
    gap2 = bytes(rng.randrange(256) for _ in range(D - P1N))
    if ctrl:
        p3 = bytes(rng.randrange(256) for _ in range(L))
        if L > 0 and p3 == p1[:L]:
            p3 = bytes([(p3[0] ^ 1)] + list(p3[1:])) if L > 1 else bytes([p3[0] ^ 1])
    else:
        p3 = p1[:L]
    tail = bytes(rng.randrange(256) for _ in range(TAILN))
    return head + p1 + gap + p2 + gap2 + p3 + tail

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--alg", default="e05")
    ap.add_argument("--D", type=int, default=512)
    ap.add_argument("--seed", type=int, default=1234)
    args = ap.parse_args()
    print(f"# rep probe alg=0x{args.alg} D={args.D} seed={args.seed}")
    print("# L test_size ctrl_size gain tc_test tc_ctrl dc_test toks_test")
    for L in list(range(0, 13)) + [16, 20, 32]:
        dt = gen_rep(L, D=args.D, seed=args.seed, ctrl=False)
        dc = gen_rep(L, D=args.D, seed=args.seed, ctrl=True)
        et, _, okt, bt = encode(dt, args.alg)
        ec, _, okc, bc = encode(dc, args.alg)
        it = analyze(bt, len(dt)); ic = analyze(bc, len(dc))
        print(f"{L} {et} {ec} {ec-et} {it.get('tc')} {ic.get('tc')} {it.get('dc')} {it.get('tokens_hex')}")
        if it.get('tokens_dec') is not None:
            print(f"#   dec={it['tokens_dec']} lens={it.get('lens_hex')} dists={it.get('dists_hex')}")

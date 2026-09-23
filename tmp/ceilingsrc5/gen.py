#!/usr/bin/env python3
"""ceilingsrc5 gen: alphaN random + adversarial shapes. Deterministic."""
import random, sys, os
def gen_alph(path, n, alph, seed):
    r = random.Random(seed)
    b = bytes(r.randrange(alph) for _ in range(n))
    open(path,'wb').write(b)
    print(f"wrote {path} n={n} alph={alph} seed={seed}")
def gen_period(path, n, period, seed=0):
    r = random.Random(seed)
    pat = bytes(r.randrange(256) for _ in range(period))
    b = (pat * ((n//period)+1))[:n]
    open(path,'wb').write(b)
    print(f"wrote {path} n={n} period={period}")
def gen_adv(path, nrand, alph, seed, tail_len, tail_dist_from_start=0):
    """rand[N] + rand[tail_dist:tail_dist+tail_len] (tail match at distance ~N)"""
    r = random.Random(seed)
    head = bytes(r.randrange(alph) for _ in range(nrand))
    tail = head[tail_dist_from_start:tail_dist_from_start+tail_len]
    open(path,'wb').write(head+tail)
    print(f"wrote {path} N={nrand} alph={alph} seed={seed} L={tail_len} off={tail_dist_from_start} total={nrand+tail_len}")
if __name__ == "__main__":
    # usage examples; called by run scripts
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("kind")
    ap.add_argument("path")
    ap.add_argument("--n", type=int, default=100000)
    ap.add_argument("--alph", type=int, default=96)
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument("--period", type=int, default=8)
    ap.add_argument("--tail", type=int, default=100)
    ap.add_argument("--tailoff", type=int, default=0)
    a = ap.parse_args()
    if a.kind=="alph": gen_alph(a.path, a.n, a.alph, a.seed)
    elif a.kind=="period": gen_period(a.path, a.n, a.period, a.seed)
    elif a.kind=="adv": gen_adv(a.path, a.n, a.alph, a.seed, a.tail, a.tailoff)
    else: sys.exit("unknown kind")

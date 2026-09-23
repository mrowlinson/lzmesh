#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def paired_trap(seed=10, plen=60, qlen_trap=60, gap1_len=20, gap2_len=20, prefix_len=200, anchor_len=300):
    random.seed(seed)
    prefix=bytes(random.randrange(256) for _ in range(prefix_len))
    pattern=bytes(random.randrange(256) for _ in range(max(plen,qlen_trap)+8))
    X=bytes([0xA0+seed%16])
    F=X+pattern[:8]
    gap1=bytes(random.randrange(256) for _ in range(gap1_len))
    N=pattern[:plen]
    gap2=bytes(random.randrange(256) for _ in range(gap2_len))
    anchor=(b"ANCHOR123456"*25)[:anchor_len]
    T_trap=X+pattern[:qlen_trap]
    div=bytes(random.randrange(256) for _ in range(qlen_trap))
    while len(div)>0 and div[0]==pattern[8]:
        div=bytes([random.randrange(256)])+div[1:]
    T_ctrl=X+pattern[:8]+div[:qlen_trap-8] if qlen_trap>8 else X+pattern[:8]
    suffix=bytes(random.randrange(256) for _ in range(40))
    base=anchor+prefix+F+gap1+N+gap2
    data_trap=base+T_trap+suffix
    data_ctrl=base+T_ctrl+suffix
    return (data_trap,data_ctrl,len(base))

def run_one(seed, qlen=60, plen=60, gap1=20, gap2=20, tag=""):
    dt,dc,ppos=paired_trap(seed=seed, plen=plen, qlen_trap=qlen, gap1_len=gap1, gap2_len=gap2)
    print(f"\n===== TRAP {tag} seed={seed} qlen={qlen} plen={plen} gap1={gap1} gap2={gap2} p={ppos} =====")
    print(f"--- TRAP ---")
    rt=compare(dt,f"{tag}-trap-s{seed}-q{qlen}")
    print(f"--- CTRL ---")
    rc=compare(dc,f"{tag}-ctrl-s{seed}-q{qlen}")
    # verdict: check L1 takes p (72,9,109 pattern) vs L5 defers (73,60,81)
    if rt and rc:
        s1t,s5t,s9t,_,_,_=rt
        s1c,s5c,_,_,_,_=rc
        # find token with dist 109 (p) in trap L1 vs absent in L5 trap
        l1_has_p=any(d==109 or (ml==9) for (_,ml,d,_,_,_,_) in s1t)
        l5_has_p=any(d==109 for (_,_,d,_,_,_,_) in s5t)
        print(f"VERDICT {tag}-s{seed}: L1trap_has_p9={l1_has_p} L5trap_has_p9={l5_has_p} L1ctrl_has_p9={any(d==109 for (_,_,d,_,_,_,_) in s1c)}")
    return rt,rc

if __name__=="__main__":
    # 10 base traps, varying seeds, same geometry
    for s in range(10,20):
        run_one(s, qlen=60, tag="T1")
    # varying qlen
    run_one(30, qlen=20, tag="T2-qlen20")
    run_one(31, qlen=40, tag="T2-qlen40")
    run_one(32, qlen=100, plen=100, tag="T2-qlen100")
    # varying gaps (distances)
    run_one(40, qlen=60, gap1=50, gap2=10, tag="T3-gap50-10")
    run_one(41, qlen=60, gap1=10, gap2=50, tag="T3-gap10-50")

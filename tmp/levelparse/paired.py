#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def paired_trap(seed=10, plen=60, qlen_trap=60, qlen_ctrl=8):
    """Common history, trap vs control differ only after p+8."""
    random.seed(seed)
    prefix=bytes(random.randrange(256) for _ in range(200))
    pattern=bytes(random.randrange(256) for _ in range(max(plen,qlen_trap)+8))
    X=bytes([0xA0+seed%16])
    # F: X + pattern[:8] (9 bytes)
    F=X+pattern[:8]
    gap1=bytes(random.randrange(256) for _ in range(20))
    N=pattern[:plen]  # source for q (plen bytes)
    gap2=bytes(random.randrange(256) for _ in range(20))
    # anchor to force compression: prepend compressible anchor
    anchor=(b"ANCHOR123456"*25)[:300]
    # T trap: X + pattern[:qlen_trap]
    T_trap=X+pattern[:qlen_trap]
    # T ctrl: X + pattern[:8] + random divergent (so q match only 8)
    # q at p+1: 8 bytes pattern[:8] matches N[:8] length 8, then diverges
    div=bytes(random.randrange(256) for _ in range(qlen_trap))  # ensure diverges from pattern[8:]
    # make sure div[0] != pattern[8] to limit q to 8
    while len(div)>0 and div[0]==pattern[8]:
        div=bytes([random.randrange(256)])+div[1:]
    T_ctrl=X+pattern[:8]+div[:qlen_trap-8] if qlen_trap>8 else X+pattern[:8]
    suffix=bytes(random.randrange(256) for _ in range(40))
    base=anchor+prefix+F+gap1+N+gap2
    data_trap=base+T_trap+suffix
    data_ctrl=base+T_ctrl+suffix
    # verify common prefix up to p+8
    p_pos=len(base)  # p at start of T
    assert data_trap[:p_pos+9]==data_ctrl[:p_pos+9], "common prefix mismatch"
    print(f"seed={seed} base={len(base)} p={p_pos} trap_len={len(data_trap)} ctrl_len={len(data_ctrl)}")
    print(f" F={F.hex()} N[:12]={N[:12].hex()} X={X.hex()}")
    print(f"--- TRAP (q long {qlen_trap}) ---")
    rt=compare(data_trap,f"trap-s{seed}")
    print(f"--- CTRL (q short) ---")
    rc=compare(data_ctrl,f"ctrl-s{seed}")
    return rt,rc

if __name__=="__main__":
    for s in [10,11,12]:
        paired_trap(seed=s)
        print()

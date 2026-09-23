#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def test_with_anchor():
    # anchor compressible: 300 bytes period 12 to force compressed block
    anchor=(b"hello world!"*25)[:300]  # period 12? "hello world!" 12 chars
    random.seed(3)
    prefix=bytes(random.randrange(256) for _ in range(100))
    pattern=bytes(random.randrange(256) for _ in range(16))
    X=b"\xBB"
    F=X+pattern[:8]
    gap=bytes(random.randrange(256) for _ in range(30))
    T=X+pattern[:8]
    suffix=bytes(random.randrange(256) for _ in range(40))
    data=anchor+prefix+F+gap+T+suffix
    print(f"anchor+short total={len(data)}")
    r=compare(data,"anchor-short9")
    if r:
        s1,s5,s9,i1,i5,i9=r
        from parse_raw import fmt_events
        print("--- L1 ---"); print(fmt_events(i1))
        print("--- L5 ---"); print(fmt_events(i5))

if __name__=="__main__":
    test_with_anchor()

#!/usr/bin/env python3
import os, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
def test_empty():
    p=os.path.join(ROOT,"inputs","smoke-empty.bin")
    open(p,"wb").write(b"")
    r=q.qh_encdec(p,"smoke-empty",trials=3)
    print(f"empty enc={r['enc']} bytes={r['enc_bytes'].hex(' ')} match={r['match']}")
    assert r['enc']==1 and r['enc_bytes']==b'\xff', "empty fail"
def test_A():
    p=os.path.join(ROOT,"inputs","smoke-A.bin")
    open(p,"wb").write(b"A")
    r=q.qh_encdec(p,"smoke-A",trials=3)
    print(f"A enc={r['enc']} bytes={r['enc_bytes'].hex(' ')} match={r['match']}")
    assert r['enc_bytes'].hex(' ')=="00 01 00 00 00 41 ff", "A fail"
def test_AB():
    p=os.path.join(ROOT,"inputs","smoke-AB.bin")
    open(p,"wb").write(b"AB")
    r=q.qh_encdec(p,"smoke-AB",trials=3)
    print(f"AB enc={r['enc']} bytes={r['enc_bytes'].hex(' ')} match={r['match']}")
    assert r['enc_bytes'].hex(' ')=="00 02 00 00 00 41 42 ff", "AB fail"
def test_single():
    buf,msg=q.build_single(8000,1000,12,12,seed_f=1,seed_isl=101,helpers=True)
    assert buf is not None, msg
    p=q.save_inp(buf,"smoke-P1000-d12-K12")
    r=q.qh_encdec(p,"smoke-P1000-d12-K12",trials=7)
    print(f"P1000 d12 K12 enc={r['enc']} min_ns={r['min_ns']} match={r['match']}")
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    print(f"solve ok={sol.get('ok')} msg={sol.get('msg')} nb={len(sol.get('blocks',[]))}")
    if sol.get('ok'):
        c=q.classify_P(sol,1000,12)
        print(f"classify {c}")
        print(f"matches {sol['matches'][:10]}")
        print(f"lit_runs {sol['lit_runs'][:5]}")
    else:
        print(f"blocks {sol.get('blocks')} foot {sol.get('foot')}")
test_empty(); test_A(); test_AB(); test_single()
print("smoke done")

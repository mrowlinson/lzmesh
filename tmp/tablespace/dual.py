#!/usr/bin/env python3
"""Own dual-poison diff. No sibling import."""
import sys
def load(p): return open(p,'rb').read()
def dual_extents(pre_a, post_a, pre_b, post_b, pa=0xA5, pb=0x5A):
    assert len(post_a)==len(post_b)==65536
    touched=[]  # dual-touched: not (a==pa and b==pb)
    for i in range(65536):
        a=post_a[i]; b=post_b[i]
        if not (a==pa and b==pb):
            touched.append(i)
    if not touched:
        return (0, None, None, touched)
    # extents: first, last, count, runs
    first=touched[0]; last=touched[-1]
    # runs of touched
    runs=[]
    s=touched[0]; p=touched[0]
    for x in touched[1:]:
        if x==p+1: p=x
        else: runs.append((s,p)); s=x; p=x
    runs.append((s,p))
    return (len(touched), first, last, runs)

def window_report(post_a, post_b, S, pa=0xA5, pb=0x5A):
    """Report per-offset status in [S,S+2576)."""
    n=2576
    untouched=0; touched=0
    single_blind_a=0; single_blind_b=0
    for i in range(n):
        a=post_a[S+i]; b=post_b[S+i]
        dual_unt=(a==pa and b==pb)
        if dual_unt: untouched+=1
        else: touched+=1
        if a==pa and b!=pb: single_blind_a+=1
        if b==pb and a!=pa: single_blind_b+=1
    return dict(S=S, touched=touched, untouched=untouched, blind_a=single_blind_a, blind_b=single_blind_b)

if __name__=='__main__':
    # usage: dual.py <pre_a> <post_a> <pre_b> <post_b> [S]
    pre_a=load(sys.argv[1]); post_a=load(sys.argv[2]); pre_b=load(sys.argv[3]); post_b=load(sys.argv[4])
    cnt,first,last,runs=dual_extents(pre_a,post_a,pre_b,post_b)
    print(f"dual_touched={cnt} first={first} last={last} nruns={len(runs)}")
    for s,e in runs[:20]:
        print(f" run [{s},{e}] len={e-s+1}")
    if len(sys.argv)>5:
        S=int(sys.argv[5])
        print(window_report(post_a,post_b,S))

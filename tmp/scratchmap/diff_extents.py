#!/usr/bin/env python3
"""diff scratch post bins: extents of written vs poison, dual-poison untouched test.
usage:
  diff_extents.py <postA.bin> <poisonA_hex> [<postB.bin> <poisonB_hex>]
prints: written ranges, untouched ranges, last-written offset, histograms.
own code.
"""
import sys

def load(p): return open(p,'rb').read()

def ranges_written(b, poison):
    out=[]; i=0; n=len(b)
    while i<n:
        if b[i]==poison:
            i+=1; continue
        j=i
        while j<n and b[j]!=poison: j+=1
        out.append((i,j-1,j-i))
        i=j
    return out

def ranges_poison(b, poison):
    out=[]; i=0; n=len(b)
    while i<n:
        if b[i]!=poison:
            i+=1; continue
        j=i
        while j<n and b[j]==poison: j+=1
        out.append((i,j-1,j-i))
        i=j
    return out

def main():
    a = load(sys.argv[1]); pa = int(sys.argv[2],16)
    print(f"A={sys.argv[1]} len={len(a)} poison=0x{pa:02x}")
    wa = ranges_written(a, pa)
    # compress print: merge nearby? no, raw but cap
    print(f"A written_runs={len(wa)}")
    tot=0
    for s,e,l in wa:
        tot+=l
    print(f"A written_bytes={tot} untouched={len(a)-tot}")
    if wa:
        print(f"A first_written={wa[0][0]} last_written={wa[-1][1]}")
        # longest 10
        for s,e,l in sorted(wa,key=lambda x:-x[2])[:10]:
            print(f"  big [{s},{e}] len={l}")
        # first 20 runs
        print("  first runs:")
        for s,e,l in wa[:20]:
            print(f"    [{s},{e}] len={l}")
        print("  last runs:")
        for s,e,l in wa[-20:]:
            print(f"    [{s},{e}] len={l}")
    # poison gaps inside written span
    if wa:
        s0=wa[0][0]; e1=wa[-1][1]
        print(f"A span=[{s0},{e1}] span_len={e1-s0+1}")
        # poison holes inside span
        holes=[(s,e,l) for s,e,l in ranges_poison(a,pa) if s>=s0 and e<=e1]
        print(f"A poison_holes_in_span={len(holes)}")
        for s,e,l in holes[:30]:
            print(f"    hole [{s},{e}] len={l}")
    if len(sys.argv) >= 5:
        b = load(sys.argv[3]); pb = int(sys.argv[4],16)
        print(f"B={sys.argv[3]} len={len(b)} poison=0x{pb:02x}")
        # untouched = A[i]==pa and B[i]==pb
        n=min(len(a),len(b))
        untouched=[i for i in range(n) if a[i]==pa and b[i]==pb]
        written_both=[i for i in range(n) if not (a[i]==pa and b[i]==pb)]
        print(f"dual untouched={len(untouched)} written_either={len(written_both)}")
        # check: where A written, does B agree?
        agree=sum(1 for i in range(n) if a[i]!=pa and b[i]!=pb and a[i]==b[i])
        dis=sum(1 for i in range(n) if a[i]!=pa and b[i]!=pb and a[i]!=b[i])
        aonly=sum(1 for i in range(n) if (a[i]!=pa)!=(b[i]!=pb))
        print(f"dual both_written_agree={agree} both_written_differ={dis} one_sided={aonly}")
        # untouched ranges
        if untouched:
            # compress to ranges
            rs=[]; s=untouched[0]; p=s
            for i in untouched[1:]:
                if i==p+1: p=i; continue
                rs.append((s,p,p-s+1)); s=i; p=i
            rs.append((s,p,p-s+1))
            print(f"dual untouched_runs={len(rs)}")
            for s,e,l in rs[:20]:
                print(f"    U [{s},{e}] len={l}")
            if len(rs)>20:
                print("    ...")
                for s,e,l in rs[-10:]:
                    print(f"    U [{s},{e}] len={l}")
        # last index where both agree-written
        last=-1
        for i in range(n-1,-1,-1):
            if a[i]!=pa or b[i]!=pb:
                last=i; break
        print(f"dual last_touched={last}")

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""diag — investigate L6D1000 accidental match3 at pos978."""
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
data=open(f"{D}/v_minL6D1000.bin","rb").read()
print(f"n={len(data)}")
# T1: after A-run (100), lit878 (100..977), match at 978 len3
p=978
print(f"input[{p}:{p+16}] = {data[p:p+16].hex(' ')}")
# find all prior occurrences of data[p:p+3] (3-byte prefix)
pref=data[p:p+3]
print(f"prefix3={pref.hex(' ')}")
hits=[]
for q in range(p):
    if data[q:q+3]==pref:
        # extend
        L=3
        while p+L < len(data) and q+L < p and data[p+L]==data[q+L]:
            L+=1
            if L>50: break
        hits.append((q, p-q, L))
print(f"nhits3={len(hits)}")
for q,d,L in hits[:20]:
    print(f"  q={q} d={d} L={L}")
# 4-byte?
pref4=data[p:p+4]
hits4=[q for q in range(p) if data[q:q+4]==pref4]
print(f"nhits4={len(hits4)} {hits4[:10]}")
# 7-byte (threshold)?
pref7=data[p:p+7]
hits7=[q for q in range(p) if data[q:q+7]==pref7]
print(f"nhits7={len(hits7)} {hits7[:10]}")
# what about our P at 1110? (should be unmatched, length6)
p2=1110
print(f"\nP at {p2}: {data[p2:p2+8].hex(' ')}")
prefP=data[p2:p2+6]
hitsP=[]
for q in range(p2):
    if data[q:q+6]==prefP:
        L=6
        while p2+L < len(data) and q+L < p2 and data[p2+L]==data[q+L]:
            L+=1
        hitsP.append((q,p2-q,L))
print(f"P6 hits={hitsP}")

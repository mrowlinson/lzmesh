#!/usr/bin/env python3
# U2 stale test: low-entropy filler (HUFFMAN lits, no rollback) vs high-entropy (RAW, rollback) D12 L7
import subprocess,struct
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
# high-entropy baseline already have u1_D12L7 (payload 02). Build low-entropy: filler binary 00/01, no 7B repeats, no P/A bytes, capping.
L=7; Dd=12
A=b"A"*100; P=bytes([0x50+i for i in range(L)])
# F0 10B binary 00/01, no 7B repeats internally + with A/P? A=41, P=50.., binary 00/01 distinct, no cross (different bytes). F0 internal 7B: 4 substrings (10-6=4), need unique + no 7B with F1? F1 5B (<7, no 7B). F0+F1? Cross-boundary 7B spanning F0-P0-F1? P0 distinct bytes, so cross 7B containing P bytes distinct. Only F0 internal 7B matter (4 unique). Easy: F0=00010111? 00/01, 10B, 7B substrings unique? Brute-force small search.
def has7rep(b):
  seen=set()
  for i in range(len(b)-6):
    s=b[i:i+7]
    if s in seen: return True
    seen.add(s)
  return False
# F0: try deterministic binary with unique 7B
import itertools
F0=None
for bits in itertools.product([0,1],repeat=10):
  b=bytes(bits)
  subs=[b[i:i+7] for i in range(4)]
  if len(set(subs))==4:
    F0=b; break
print(f"F0={F0.hex() if F0 else None}")
# F1 5B binary (<7, no 7B). Need F1[0]!=S[0], F0[-1]!=F1[-1], and no 3B repeats? Binary 00/01, 3B repeats unavoidable (2^3=8 possible 3B, F0 10B (8 trips) + F1 5B (3 trips) =11 trips, 8 possibilities, pigeonhole → repeats. 3B repeats length3 < threshold 7, NOT taken. OK (extras3 allowed for len3? Len3 threshold? Len3 <<7, NOT taken. Good. Our earlier x3=0 was strict (no 3B), but for stale test, 3B repeats OK (len3 not taken). Need no 7B repeats (to avoid matches ≥7). F1 5B <7, no 7B. F0 internal 7B unique (4). Cross F0-P0-F1? Contains P bytes (distinct), unique. Good. No 7B matches except A run + P match. Good.
# Choose F1 binary 5B, F1[0]!=S[0], F0[-1]!=F1[-1]. F0[-1]=? F0 last bit? F0 from search (first found? 00000000? Let's see: product order 0000000000 first. Subs: 0000000 (4x same, not unique). Next 0000000001? Subs: 0000000,0000000,0000000,0000001? First 3 same, not unique. ... Search finds first with 4 unique 7B? Binary 10B, 4 7B substrings unique? Possible? 2^7=128 possibilities, 4 unique, yes. First found? Likely 0000000111? Subs: 0000000,0000001,0000011,0000111 (4 unique). Yes. F0=0000000111 (bits). Bytes 00 00 00 00 00 00 01 01 01? Wait bits product [0,1] repeat10 → bytes 0x00/0x01. F0=00 00 00 00 00 00 01 01 01? Actually 0000000111 = 00,00,00,00,00,00,01,01,01? 10 bits: 0,0,0,0,0,0,0,1,1,1? 0000000 (7 zeros) +111 (3 ones) = 00 00 00 00 00 00 00 01 01 01. F0[-1]=01. Good.
# F1 5B: need F1[-1]!=F0[-1]=01 → F1[-1]=00. F1[0]!=S[0]. Pick F1=00 01 00 01 00? 5B binary, last 00. Good. No 7B (len5<7). 3B repeats? 001? 010? 100? 000? 101? Some repeats with F0? F0 trips: 000 (many), 001? 011? 111? F1 trips: 001? 010? 101? 010? 001 appears in both (F0 has 001? F0=0000000011? Trips: 000 (positions0..5?), 000,000,000,000,001? F0 bits 0,0,0,0,0,0,0,1,1,1. Trips (3B): 000 (0-2),000(1-3),000(2-4),000(3-5),000(4-6),001(5-7? bits5,6,7=0,0,1 →001),011(6-8? 0,1,1→011),111(7-9?1,1,1→111). F0 trips: 000,001,011,111. F1=00101? Bits 0,0,1,0,1? Trips:001,010,101. 001 repeats (F0 has 001). 3B repeat length3, NOT taken (threshold7). OK.
F1=bytes([0,1,0,1,0])
# S 2B: S[0]!=F1[0]=00 → S[0]=01. S[1] binary? S=01 00? Check capping: F1[0]=00, S[0]=01 (differ, good, match capped). F0[-1]=01, F1[-1]=00 (differ, good, no backward ext).
S=bytes([1,0])
full=A+F0+P+F1+P+S
print(f"n={len(full)} F0={F0.hex()} F1={F1.hex()} S={S.hex()}")
open(f"{D}/u2_low.bin","wb").write(full)
print(run([U,"enc",f"{D}/u2_low.bin",f"{D}/u2_low.enc","e05"]))
print(run([U,"walk",f"{D}/u2_low.enc",str(len(full))]))

#!/usr/bin/env python3
"""huffedge2 U2/U3/U4: meta_max 6/7, max-length edges, all-same-length."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from he2_grid_u1 import run_cell
HERE = os.path.dirname(os.path.abspath(__file__))

results = []
# ---- (b) U2 meta_max 6: main max5 complete, meta [1,2,3,4,5,6,6] max6 ----
ml = [0]*256
ml[60]=1; ml[56]=2; ml[57]=3; ml[58]=4; ml[59]=5; ml[61]=5
assert sum(1<<(10-l) for l in ml if l)==1024
meta6=[0]*11
meta6[0]=1; meta6[1]=2; meta6[2]=3; meta6[3]=4; meta6[4]=5; meta6[5]=6; meta6[6]=6
results.append(run_cell("len_metamax6", "len", ml, meta6, 1<<7, [60], expect="ACCEPT"))
# ---- meta_max 7 (main max5, packed 0..5, meta assigns 0..7) ----
meta7=[0]*11
meta7[0]=1; meta7[1]=2; meta7[2]=3; meta7[3]=4; meta7[4]=5; meta7[5]=6; meta7[6]=7; meta7[7]=7
results.append(run_cell("len_metamax7", "len", ml, meta7, 1<<7, [60], expect="ACCEPT"))
# ---- meta_max 7 with packed including 7 (main has len7 symbols) ----
ml7=[0]*256
ml7[60]=1; ml7[56]=2; ml7[57]=3; ml7[58]=4; ml7[59]=5
for s in (48,49,50,51): ml7[s]=7
assert sum(1<<(10-l) for l in ml7 if l)==1024, sum(1<<(10-l) for l in ml7 if l)
results.append(run_cell("len_metamax7_use7", "len", ml7, meta7, (1<<6)|(1<<7), [60], expect="ACCEPT"))
# ---- meta_max 8: UNCRAFTABLE ----
results.append({"name":"len_metamax8","substream":"len","verdict":"UNCRAFTABLE",
  "reason":"meta lengths are 3-bit (0..7); value 8 not encodable","expect":"N/A"})
print("len_metamax8: UNCRAFTABLE (3-bit cap)")
# ---- meta Kraft invalid supplementary ----
# meta under: single symbol len1 (sum1 vs 2)
mlu=[0]*256; mlu[60]=1; mlu[61]=1  # main complete 1024
metau=[0]*11; metau[0]=1  # only symbol0 assigned; packed needs 0,1 -> 1 unassigned AND kraft under
results.append(run_cell("len_meta_under", "len", mlu, metau, 1<<7, [60], expect="REJECT"))
# meta over: 3 symbols len1 (sum3 vs 2)
metao=[0]*11; metao[0]=1; metao[1]=1; metao[2]=1
results.append(run_cell("len_meta_over", "len", mlu, metao, 1<<7, [60], expect="REJECT"))

# ---- (c) len10: single symbol at 10 + dummies complete ----
ml10=[0]*256
# 512+256+128+64+32+16+8+4+2+1+1: lens 1,2,3,4,5,6,7,8,9,10,10
assign = [(56,1),(57,2),(58,3),(59,4),(61,5),(62,6),(63,7),(48,8),(49,9),(60,10),(50,10)]
for s,l in assign: ml10[s]=l
assert sum(1<<(10-l) for l in ml10 if l)==1024
# packed distinct: group6 (48..55): 48:8,49:9,50:10,51..55:0; group7: 56:1..63:7 etc -> {0..10} all
meta10=[0]*11
# lengths [1,2,3,4,6,7,7,7,7,7,7] for symbols 0..10 (assign len1 to 0 most frequent)
for v,l in zip(range(11), [1,2,3,4,6,7,7,7,7,7,7]): meta10[v]=l
from he2_craft import kraftM
print("meta10 kraft:", kraftM(meta10))
results.append(run_cell("len_maxlen10", "len", ml10, meta10, (1<<6)|(1<<7), [60], expect="ACCEPT"))
results.append({"name":"len_maxlen11","substream":"len","verdict":"UNCRAFTABLE",
  "reason":"meta alphabet 0..10; length value 11 not transmittable","expect":"N/A"})
results.append({"name":"len_maxlen12","substream":"len","verdict":"UNCRAFTABLE",
  "reason":"meta alphabet 0..10; length value 12 not transmittable","expect":"N/A"})
print("len_maxlen11/12: UNCRAFTABLE (alphabet cap 10)")

# ---- (d) all-same-length ----
# k=16 len4
ml16=[0]*256
for s in range(48,64): ml16[s]=4
assert sum(1<<(10-l) for l in ml16 if l)==1024
meta16=[0]*11; meta16[4]=1; meta16[0]=1  # degenerate per S3.8.d
results.append(run_cell("len_same16x4", "len", ml16, meta16, (1<<6)|(1<<7), [60], expect="ACCEPT"))
# k=256 len8
ml256=[8]*256
assert sum(1<<(10-l) for l in ml256 if l)==1024
meta256=[0]*11; meta256[8]=1; meta256[0]=1
results.append(run_cell("len_same256x8", "len", ml256, meta256, 0xFFFFFFFF, [60], expect="ACCEPT"))
# distances versions
md16=[0]*256
for s in range(0,16): md16[s]=4
assert sum(1<<(10-l) for l in md16 if l)==1024
results.append(run_cell("dist_same16x4", "dist", md16, meta16, (1<<0)|(1<<1), [0x00], expect="ACCEPT"))
md256=[8]*256
results.append(run_cell("dist_same256x8", "dist", md256, meta256, 0xFFFFFFFF, [0x00], expect="ACCEPT"))

json.dump(results, open(os.path.join(HERE,"grid_u2u3u4.json"),"w"), indent=1)
print(f"saved {len(results)} U2/U3/U4 records")

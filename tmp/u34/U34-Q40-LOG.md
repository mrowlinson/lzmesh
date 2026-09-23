# U34-Q40-LOG — BATTERY77: DET 77/77, RT 308/308 + 231/231, CONFIRMED

Lane: query-probe. Rig: tmp/queryprobe/oq.py FIXED (import-only, no new files).
Reads: oq.py full; U34-Q39-LOG.md full (§4 sketch executed verbatim);
MAILBOX.md tail (ends REFRESH153 + #110-staging + Q37-running-scope noted,
zero emission legs, no blocker). No commits. Single flush.

## §0 Verdict up front

CONFIRMED. All Q39-§4 bars MET, 385 encodes (= budget), 0 splits.
- DET 77/77 (bar 100%) — any wobble = FAIL; zero wobble.
- RT self 308/308 + cross 231/231 (bar 100%).
- E00 tc1 77/77 (pilot 50/50). E05/E09 tc>=94 154/154 (pilot 100/100).
- E01 spread recorded no bar (tc1-13 this run; pilot tc1-14).
- E05==E09 byte-eq 33/77 recorded no bar (pilot len+tc 23/50;
  this run len+tc 46/77 — bytes owed now PAID, G1 closed).
- G2 closed: 11 collapse cells shape-equal, byte-equal 11/11.
- G3 closed: lc/litc/dc censused §3. G4 closed: cross legs 231/231.
- G5 closed: end_ok 308/308, fo=len-11 308/308.
- NEW vs pilot (not a bar, recorded): E05/E09 bo NOT fixed —
  4 seeds show bo90/94/104 + modes1042 (pilot: bo9 + modes1170 fixed).

## §1 Design (Q39-§4 sketch verbatim)

Inputs: 77 × E5 construction (n=2645; multiset list(range(7))×200 +
list(range(7,256))×5, shuffle Random(400000+f), bytes). Fresh =
f14050-14126 (pilot owns 14000-14049; pool owns ≤13399; zero overlap).
Legs per seed: E01 ×2 determinism (byte compare); E00/E05/E09 ×1
census (framing/mode/tc/ib/len + lc/litc/dc ADD vs pilot); self-alg
roundtrip all 4 (rt = ok AND out==data); cross-decode X00/X05/X09
(Q38-style, decode-only, free).
Cross-leg interpretation (documented: Q38 NOT in read-allow, Q38-style
assumed): E01 blob decoded with E00/E05/E09, EQ = ok AND out==data.
3 legs/seed × 77 = 231. Verbatim invocation: python3 heredoc,
sys.path insert tmp/queryprobe, import oq. Encodes: 77×2 + 77×3 = 385.

## §2 Tallies

DET 77/77. RTself 308/308. RTcross 231/231 (X00 77/77, X05 77/77,
X09 77/77 — level decoders fully interchangeable on E01 blobs).
E00tc1 77/77. HI(tc>=94, E05+E09) 154/154. B05eq09 33/77.
LT05eq09 (len+tc) 46/77. COLLAPSE shape 11 byte 11.
ENDOK 308/308. FO=len-11 308/308. SAMETC 0/77. SAMELEN 0/77.
ib=9 universal across all 308 encodes (pilot: same, 200/200).

Per-level census (n=77 each):
- E00: tc1 77/77. bo15 fixed, modes10 fixed, lc5 fixed, litc2645
  fixed, dc0 fixed, len 2151-2154. Fully pinned shape.
- E01: tc {1:11 2:12 3:8 4:8 5:8 6:12 7:5 8:4 9:4 10:2 12:1 13:2}
  (no tc11 drawn; max 13 vs pilot 14). modes {2:20 10:55 18:2}
  (no 130/514 this run; pilot had them). bo15-45, lc5-29 spread,
  litc2620-2645 spread, dc0 fixed, len 2151-2173. Collapse to E00
  shape (L+tc+bo+m equal) on 11/77; byte-equality 11/11 — collapse
  cells are TRUE identicals, not shape twins.
- E05: tc99-136 spread (99:1 100:1 102:2 103:1 104:3 105:2 106:1
  107:3 108:3 109:6 110:3 111:5 112:3 113:5 114:8 115:3 116:3
  117:4 118:1 119:2 120:3 121:3 122:1 123:3 124:1 126:1 127:1
  129:1 132:1 133:1 136:1; max 136 > pilot 128). modes {1042:3
  1170:74}, bo9 except 3× modes1042 cells (bo90/104/94),
  lc81-113, litc2240-2350, dc95-131, len 2259-2288.
- E09: tc99-136 spread (99:1 100:1 102:2 103:1 104:4 105:2 106:2
  107:2 108:3 109:5 110:3 111:5 112:3 113:7 114:7 115:3 116:4
  117:3 119:2 120:3 121:3 122:2 123:2 124:1 126:1 127:1 129:1
  132:1 133:1 136:1). modes {1042:4 1170:73}, bo9 except 4×
  modes1042 cells (bo90/104/94/94), lc81-113, litc2240-2350,
  dc95-131, len 2259-2288.
E05-vs-E09 per input: byte-equal 33/77; len+tc equal 46/77 —
near-twins with per-input jitter (bytes now measured, G1 paid).
modes1042 cells: 14050 (both, bo90), 14061 (both, bo104), 14079
(both, bo94), 14086 (E09 only, bo94 — E05 stays bo9/m1170 there).
So the 1042-shape is level-jittered, not input-determined alone.

Per-seed rows (f det | per level L/tc/bo/fo/modes/ib/lc/litc/dc/endok/rt; X=cross-EQ on E01 blob):
14050 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc2/bo16/fo2142/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2260/tc99/bo90/fo2249/m1042/ib9/lc81/li2350/dc96/e1/rt1 09:L2259/tc99/bo90/fo2248/m1042/ib9/lc81/li2350/dc96/e1/rt1 X001 X051 X091 b05eq09=0
14051 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc3/bo21/fo2146/m10/ib9/lc11/li2641/dc0/e1/rt1 05:L2274/tc113/bo9/fo2263/m1170/ib9/lc100/li2307/dc110/e1/rt1 09:L2274/tc113/bo9/fo2263/m1170/ib9/lc100/li2307/dc110/e1/rt1 X001 X051 X091 b05eq09=1
14052 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2161/tc5/bo27/fo2150/m10/ib9/lc17/li2637/dc0/e1/rt1 05:L2266/tc115/bo9/fo2255/m1170/ib9/lc95/li2305/dc109/e1/rt1 09:L2266/tc115/bo9/fo2255/m1170/ib9/lc95/li2305/dc109/e1/rt1 X001 X051 X091 b05eq09=1
14053 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2171/tc9/bo43/fo2160/m2/ib9/lc25/li2628/dc0/e1/rt1 05:L2280/tc114/bo9/fo2269/m1170/ib9/lc100/li2302/dc112/e1/rt1 09:L2280/tc113/bo9/fo2269/m1170/ib9/lc100/li2304/dc111/e1/rt1 X001 X051 X091 b05eq09=0
14054 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc3/bo25/fo2149/m10/ib9/lc15/li2641/dc0/e1/rt1 05:L2265/tc100/bo9/fo2254/m1170/ib9/lc89/li2345/dc98/e1/rt1 09:L2265/tc100/bo9/fo2254/m1170/ib9/lc89/li2345/dc98/e1/rt1 X001 X051 X091 b05eq09=1
14055 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2164/tc5/bo31/fo2153/m10/ib9/lc21/li2637/dc0/e1/rt1 05:L2275/tc117/bo9/fo2264/m1170/ib9/lc101/li2293/dc113/e1/rt1 09:L2277/tc117/bo9/fo2266/m1170/ib9/lc101/li2293/dc113/e1/rt1 X001 X051 X091 b05eq09=0
14056 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2165/tc13/bo30/fo2154/m18/ib9/lc21/li2620/dc0/e1/rt1 05:L2272/tc112/bo9/fo2261/m1170/ib9/lc97/li2310/dc108/e1/rt1 09:L2272/tc112/bo9/fo2261/m1170/ib9/lc97/li2310/dc108/e1/rt1 X001 X051 X091 b05eq09=1
14057 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2166/tc5/bo31/fo2155/m10/ib9/lc21/li2637/dc0/e1/rt1 05:L2271/tc110/bo9/fo2260/m1170/ib9/lc98/li2320/dc103/e1/rt1 09:L2271/tc110/bo9/fo2260/m1170/ib9/lc98/li2320/dc103/e1/rt1 X001 X051 X091 b05eq09=1
14058 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2155/tc2/bo20/fo2144/m10/ib9/lc10/li2643/dc0/e1/rt1 05:L2266/tc109/bo9/fo2255/m1170/ib9/lc94/li2316/dc106/e1/rt1 09:L2268/tc110/bo9/fo2257/m1170/ib9/lc94/li2313/dc107/e1/rt1 X001 X051 X091 b05eq09=0
14059 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2281/tc112/bo9/fo2270/m1170/ib9/lc97/li2313/dc106/e1/rt1 09:L2279/tc112/bo9/fo2268/m1170/ib9/lc97/li2313/dc106/e1/rt1 X001 X051 X091 b05eq09=0
14060 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc6/bo24/fo2146/m10/ib9/lc14/li2635/dc0/e1/rt1 05:L2274/tc114/bo9/fo2263/m1170/ib9/lc92/li2303/dc110/e1/rt1 09:L2271/tc113/bo9/fo2260/m1170/ib9/lc92/li2305/dc109/e1/rt1 X001 X051 X091 b05eq09=0
14061 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2161/tc3/bo25/fo2150/m10/ib9/lc15/li2641/dc0/e1/rt1 05:L2279/tc110/bo104/fo2268/m1042/ib9/lc95/li2319/dc105/e1/rt1 09:L2279/tc110/bo104/fo2268/m1042/ib9/lc95/li2319/dc105/e1/rt1 X001 X051 X091 b05eq09=1
14062 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc2/bo16/fo2142/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2267/tc109/bo9/fo2256/m1170/ib9/lc92/li2317/dc105/e1/rt1 09:L2267/tc109/bo9/fo2256/m1170/ib9/lc92/li2317/dc105/e1/rt1 X001 X051 X091 b05eq09=1
14063 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2162/tc4/bo26/fo2151/m10/ib9/lc16/li2639/dc0/e1/rt1 05:L2274/tc111/bo9/fo2263/m1170/ib9/lc92/li2313/dc107/e1/rt1 09:L2274/tc111/bo9/fo2263/m1170/ib9/lc92/li2313/dc107/e1/rt1 X001 X051 X091 b05eq09=1
14064 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2155/tc2/bo20/fo2144/m10/ib9/lc10/li2643/dc0/e1/rt1 05:L2278/tc121/bo9/fo2267/m1170/ib9/lc100/li2290/dc113/e1/rt1 09:L2278/tc121/bo9/fo2267/m1170/ib9/lc100/li2290/dc113/e1/rt1 X001 X051 X091 b05eq09=1
14065 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc3/bo21/fo2146/m10/ib9/lc11/li2641/dc0/e1/rt1 05:L2288/tc133/bo9/fo2277/m1170/ib9/lc109/li2246/dc128/e1/rt1 09:L2288/tc133/bo9/fo2277/m1170/ib9/lc109/li2246/dc128/e1/rt1 X001 X051 X091 b05eq09=0
14066 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2154/tc3/bo19/fo2143/m2/ib9/lc7/li2640/dc0/e1/rt1 05:L2277/tc120/bo9/fo2266/m1170/ib9/lc103/li2285/dc116/e1/rt1 09:L2277/tc120/bo9/fo2266/m1170/ib9/lc103/li2285/dc116/e1/rt1 X001 X051 X091 b05eq09=1
14067 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc7/bo29/fo2149/m10/ib9/lc19/li2633/dc0/e1/rt1 05:L2272/tc113/bo9/fo2261/m1170/ib9/lc97/li2311/dc106/e1/rt1 09:L2273/tc113/bo9/fo2262/m1170/ib9/lc97/li2311/dc106/e1/rt1 X001 X051 X091 b05eq09=0
14068 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc2/bo16/fo2142/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2274/tc114/bo9/fo2263/m1170/ib9/lc103/li2309/dc109/e1/rt1 09:L2274/tc114/bo9/fo2263/m1170/ib9/lc103/li2309/dc109/e1/rt1 X001 X051 X091 b05eq09=1
14069 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2279/tc120/bo9/fo2268/m1170/ib9/lc103/li2281/dc116/e1/rt1 09:L2279/tc120/bo9/fo2268/m1170/ib9/lc103/li2281/dc116/e1/rt1 X001 X051 X091 b05eq09=0
14070 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc6/bo20/fo2142/m10/ib9/lc10/li2635/dc0/e1/rt1 05:L2273/tc105/bo9/fo2262/m1170/ib9/lc87/li2332/dc97/e1/rt1 09:L2273/tc105/bo9/fo2262/m1170/ib9/lc87/li2333/dc96/e1/rt1 X001 X051 X091 b05eq09=0
14071 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2154/tc4/bo18/fo2143/m10/ib9/lc8/li2639/dc0/e1/rt1 05:L2270/tc104/bo9/fo2259/m1170/ib9/lc96/li2333/dc101/e1/rt1 09:L2270/tc104/bo9/fo2259/m1170/ib9/lc96/li2333/dc101/e1/rt1 X001 X051 X091 b05eq09=1
14072 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2164/tc5/bo31/fo2153/m2/ib9/lc17/li2636/dc0/e1/rt1 05:L2272/tc111/bo9/fo2261/m1170/ib9/lc96/li2309/dc108/e1/rt1 09:L2272/tc111/bo9/fo2261/m1170/ib9/lc96/li2309/dc108/e1/rt1 X001 X051 X091 b05eq09=0
14073 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc6/bo28/fo2149/m10/ib9/lc18/li2635/dc0/e1/rt1 05:L2281/tc116/bo9/fo2270/m1170/ib9/lc99/li2299/dc110/e1/rt1 09:L2280/tc116/bo9/fo2269/m1170/ib9/lc99/li2299/dc110/e1/rt1 X001 X051 X091 b05eq09=0
14074 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2173/tc10/bo45/fo2162/m2/ib9/lc26/li2625/dc0/e1/rt1 05:L2278/tc116/bo9/fo2267/m1170/ib9/lc96/li2309/dc104/e1/rt1 09:L2276/tc115/bo9/fo2265/m1170/ib9/lc96/li2311/dc103/e1/rt1 X001 X051 X091 b05eq09=0
14075 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2155/tc5/bo23/fo2144/m2/ib9/lc9/li2635/dc0/e1/rt1 05:L2271/tc109/bo9/fo2260/m1170/ib9/lc94/li2321/dc101/e1/rt1 09:L2271/tc109/bo9/fo2260/m1170/ib9/lc94/li2321/dc101/e1/rt1 X001 X051 X091 b05eq09=1
14076 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2168/tc8/bo37/fo2157/m2/ib9/lc20/li2630/dc0/e1/rt1 05:L2277/tc111/bo9/fo2266/m1170/ib9/lc100/li2313/dc107/e1/rt1 09:L2277/tc111/bo9/fo2266/m1170/ib9/lc100/li2313/dc107/e1/rt1 X001 X051 X091 b05eq09=1
14077 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc13/bo31/fo2146/m10/ib9/lc21/li2621/dc0/e1/rt1 05:L2269/tc110/bo9/fo2258/m1170/ib9/lc96/li2317/dc105/e1/rt1 09:L2269/tc109/bo9/fo2258/m1170/ib9/lc96/li2319/dc104/e1/rt1 X001 X051 X091 b05eq09=0
14078 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2164/tc6/bo32/fo2153/m2/ib9/lc17/li2635/dc0/e1/rt1 05:L2277/tc114/bo9/fo2266/m1170/ib9/lc93/li2304/dc108/e1/rt1 09:L2277/tc114/bo9/fo2266/m1170/ib9/lc93/li2304/dc108/e1/rt1 X001 X051 X091 b05eq09=1
14079 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2161/tc6/bo28/fo2150/m10/ib9/lc18/li2635/dc0/e1/rt1 05:L2264/tc102/bo94/fo2253/m1042/ib9/lc85/li2338/dc100/e1/rt1 09:L2267/tc102/bo94/fo2256/m1042/ib9/lc85/li2338/dc100/e1/rt1 X001 X051 X091 b05eq09=0
14080 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2164/tc8/bo34/fo2153/m10/ib9/lc24/li2631/dc0/e1/rt1 05:L2274/tc111/bo9/fo2263/m1170/ib9/lc99/li2315/dc106/e1/rt1 09:L2274/tc111/bo9/fo2263/m1170/ib9/lc99/li2315/dc106/e1/rt1 X001 X051 X091 b05eq09=1
14081 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2284/tc124/bo9/fo2273/m1170/ib9/lc104/li2277/dc118/e1/rt1 09:L2283/tc124/bo9/fo2272/m1170/ib9/lc104/li2276/dc118/e1/rt1 X001 X051 X091 b05eq09=0
14082 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2156/tc2/bo20/fo2145/m10/ib9/lc10/li2643/dc0/e1/rt1 05:L2271/tc105/bo9/fo2260/m1170/ib9/lc91/li2332/dc98/e1/rt1 09:L2272/tc104/bo9/fo2261/m1170/ib9/lc91/li2334/dc97/e1/rt1 X001 X051 X091 b05eq09=0
14083 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2271/tc109/bo9/fo2260/m1170/ib9/lc98/li2316/dc103/e1/rt1 09:L2272/tc108/bo9/fo2261/m1170/ib9/lc98/li2318/dc102/e1/rt1 X001 X051 X091 b05eq09=0
14084 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2154/tc3/bo17/fo2143/m10/ib9/lc7/li2641/dc0/e1/rt1 05:L2265/tc102/bo9/fo2254/m1170/ib9/lc87/li2343/dc97/e1/rt1 09:L2265/tc102/bo9/fo2254/m1170/ib9/lc87/li2343/dc97/e1/rt1 X001 X051 X091 b05eq09=1
14085 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2271/tc114/bo9/fo2260/m1170/ib9/lc88/li2303/dc111/e1/rt1 09:L2271/tc114/bo9/fo2260/m1170/ib9/lc89/li2302/dc111/e1/rt1 X001 X051 X091 b05eq09=0
14086 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2163/tc5/bo31/fo2152/m2/ib9/lc17/li2636/dc0/e1/rt1 05:L2263/tc107/bo9/fo2252/m1170/ib9/lc85/li2325/dc102/e1/rt1 09:L2263/tc106/bo94/fo2252/m1042/ib9/lc85/li2327/dc101/e1/rt1 X001 X051 X091 b05eq09=0
14087 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2165/tc9/bo35/fo2154/m10/ib9/lc25/li2629/dc0/e1/rt1 05:L2277/tc121/bo9/fo2266/m1170/ib9/lc100/li2276/dc119/e1/rt1 09:L2279/tc121/bo9/fo2268/m1170/ib9/lc100/li2276/dc119/e1/rt1 X001 X051 X091 b05eq09=0
14088 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2267/tc108/bo9/fo2256/m1170/ib9/lc91/li2318/dc105/e1/rt1 09:L2269/tc108/bo9/fo2258/m1170/ib9/lc91/li2317/dc105/e1/rt1 X001 X051 X091 b05eq09=0
14089 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2163/tc7/bo31/fo2152/m2/ib9/lc15/li2632/dc0/e1/rt1 05:L2276/tc109/bo9/fo2265/m1170/ib9/lc87/li2320/dc103/e1/rt1 09:L2276/tc109/bo9/fo2265/m1170/ib9/lc87/li2320/dc103/e1/rt1 X001 X051 X091 b05eq09=1
14090 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc6/bo29/fo2149/m2/ib9/lc14/li2634/dc0/e1/rt1 05:L2261/tc104/bo9/fo2250/m1170/ib9/lc91/li2342/dc95/e1/rt1 09:L2261/tc104/bo9/fo2250/m1170/ib9/lc91/li2342/dc95/e1/rt1 X001 X051 X091 b05eq09=0
14091 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2166/tc7/bo35/fo2155/m2/ib9/lc19/li2632/dc0/e1/rt1 05:L2268/tc113/bo9/fo2257/m1170/ib9/lc91/li2307/dc105/e1/rt1 09:L2268/tc113/bo9/fo2257/m1170/ib9/lc91/li2307/dc105/e1/rt1 X001 X051 X091 b05eq09=1
14092 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2168/tc9/bo39/fo2157/m10/ib9/lc29/li2629/dc0/e1/rt1 05:L2269/tc107/bo9/fo2258/m1170/ib9/lc91/li2326/dc101/e1/rt1 09:L2269/tc107/bo9/fo2258/m1170/ib9/lc91/li2326/dc101/e1/rt1 X001 X051 X091 b05eq09=1
14093 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2156/tc4/bo22/fo2145/m10/ib9/lc12/li2639/dc0/e1/rt1 05:L2270/tc113/bo9/fo2259/m1170/ib9/lc98/li2312/dc104/e1/rt1 09:L2268/tc113/bo9/fo2257/m1170/ib9/lc98/li2311/dc104/e1/rt1 X001 X051 X091 b05eq09=0
14094 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc7/bo29/fo2149/m10/ib9/lc19/li2633/dc0/e1/rt1 05:L2259/tc103/bo9/fo2248/m1170/ib9/lc87/li2331/dc102/e1/rt1 09:L2259/tc103/bo9/fo2248/m1170/ib9/lc87/li2331/dc102/e1/rt1 X001 X051 X091 b05eq09=1
14095 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2165/tc8/bo34/fo2154/m10/ib9/lc24/li2631/dc0/e1/rt1 05:L2267/tc111/bo9/fo2256/m1170/ib9/lc90/li2310/dc109/e1/rt1 09:L2267/tc111/bo9/fo2256/m1170/ib9/lc90/li2310/dc109/e1/rt1 X001 X051 X091 b05eq09=1
14096 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2158/tc2/bo20/fo2147/m10/ib9/lc10/li2643/dc0/e1/rt1 05:L2276/tc119/bo9/fo2265/m1170/ib9/lc109/li2289/dc115/e1/rt1 09:L2276/tc119/bo9/fo2265/m1170/ib9/lc109/li2289/dc115/e1/rt1 X001 X051 X091 b05eq09=1
14097 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2162/tc9/bo31/fo2151/m10/ib9/lc21/li2629/dc0/e1/rt1 05:L2275/tc117/bo9/fo2264/m1170/ib9/lc92/li2296/dc111/e1/rt1 09:L2276/tc116/bo9/fo2265/m1170/ib9/lc92/li2299/dc110/e1/rt1 X001 X051 X091 b05eq09=0
14098 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2158/tc4/bo22/fo2147/m10/ib9/lc12/li2639/dc0/e1/rt1 05:L2276/tc123/bo9/fo2265/m1170/ib9/lc92/li2275/dc119/e1/rt1 09:L2271/tc122/bo9/fo2260/m1170/ib9/lc93/li2277/dc118/e1/rt1 X001 X051 X091 b05eq09=0
14099 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc5/bo27/fo2149/m10/ib9/lc17/li2637/dc0/e1/rt1 05:L2270/tc117/bo9/fo2259/m1170/ib9/lc104/li2292/dc113/e1/rt1 09:L2270/tc117/bo9/fo2259/m1170/ib9/lc104/li2292/dc113/e1/rt1 X001 X051 X091 b05eq09=1
14100 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2155/tc7/bo25/fo2144/m10/ib9/lc15/li2633/dc0/e1/rt1 05:L2286/tc123/bo9/fo2275/m1170/ib9/lc105/li2277/dc116/e1/rt1 09:L2286/tc123/bo9/fo2275/m1170/ib9/lc105/li2276/dc116/e1/rt1 X001 X051 X091 b05eq09=0
14101 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2156/tc8/bo26/fo2145/m10/ib9/lc16/li2631/dc0/e1/rt1 05:L2270/tc114/bo9/fo2259/m1170/ib9/lc95/li2306/dc110/e1/rt1 09:L2270/tc114/bo9/fo2259/m1170/ib9/lc95/li2306/dc110/e1/rt1 X001 X051 X091 b05eq09=1
14102 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2169/tc6/bo37/fo2158/m2/ib9/lc22/li2634/dc0/e1/rt1 05:L2285/tc121/bo9/fo2274/m1170/ib9/lc98/li2288/dc114/e1/rt1 09:L2286/tc121/bo9/fo2275/m1170/ib9/lc98/li2288/dc114/e1/rt1 X001 X051 X091 b05eq09=0
14103 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2287/tc132/bo9/fo2276/m1170/ib9/lc105/li2251/dc124/e1/rt1 09:L2288/tc132/bo9/fo2277/m1170/ib9/lc105/li2250/dc124/e1/rt1 X001 X051 X091 b05eq09=0
14104 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2154/tc2/bo16/fo2143/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2273/tc120/bo9/fo2262/m1170/ib9/lc103/li2287/dc116/e1/rt1 09:L2273/tc120/bo9/fo2262/m1170/ib9/lc103/li2287/dc116/e1/rt1 X001 X051 X091 b05eq09=1
14105 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2171/tc12/bo33/fo2160/m18/ib9/lc24/li2622/dc0/e1/rt1 05:L2259/tc108/bo9/fo2248/m1170/ib9/lc87/li2319/dc103/e1/rt1 09:L2260/tc105/bo9/fo2249/m1170/ib9/lc86/li2325/dc102/e1/rt1 X001 X051 X091 b05eq09=0
14106 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2163/tc4/bo30/fo2152/m10/ib9/lc20/li2639/dc0/e1/rt1 05:L2269/tc112/bo9/fo2258/m1170/ib9/lc97/li2314/dc104/e1/rt1 09:L2269/tc112/bo9/fo2258/m1170/ib9/lc97/li2314/dc104/e1/rt1 X001 X051 X091 b05eq09=1
14107 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2160/tc5/bo27/fo2149/m10/ib9/lc17/li2637/dc0/e1/rt1 05:L2268/tc116/bo9/fo2257/m1170/ib9/lc100/li2298/dc113/e1/rt1 09:L2268/tc116/bo9/fo2257/m1170/ib9/lc100/li2298/dc113/e1/rt1 X001 X051 X091 b05eq09=0
14108 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2156/tc3/bo21/fo2145/m10/ib9/lc11/li2641/dc0/e1/rt1 05:L2281/tc123/bo9/fo2270/m1170/ib9/lc93/li2276/dc120/e1/rt1 09:L2281/tc123/bo9/fo2270/m1170/ib9/lc93/li2276/dc120/e1/rt1 X001 X051 X091 b05eq09=0
14109 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2158/tc4/bo22/fo2147/m10/ib9/lc12/li2639/dc0/e1/rt1 05:L2277/tc114/bo9/fo2266/m1170/ib9/lc100/li2304/dc109/e1/rt1 09:L2277/tc114/bo9/fo2266/m1170/ib9/lc100/li2304/dc109/e1/rt1 X001 X051 X091 b05eq09=0
14110 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc2/bo16/fo2142/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2274/tc117/bo9/fo2263/m1170/ib9/lc94/li2298/dc110/e1/rt1 09:L2280/tc116/bo9/fo2269/m1170/ib9/lc94/li2298/dc109/e1/rt1 X001 X051 X091 b05eq09=0
14111 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc2/bo16/fo2141/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2280/tc119/bo9/fo2269/m1170/ib9/lc102/li2289/dc117/e1/rt1 09:L2280/tc119/bo9/fo2269/m1170/ib9/lc102/li2289/dc117/e1/rt1 X001 X051 X091 b05eq09=0
14112 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2282/tc118/bo9/fo2271/m1170/ib9/lc98/li2290/dc115/e1/rt1 09:L2283/tc117/bo9/fo2272/m1170/ib9/lc98/li2292/dc114/e1/rt1 X001 X051 X091 b05eq09=0
14113 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2274/tc126/bo9/fo2263/m1170/ib9/lc99/li2271/dc121/e1/rt1 09:L2273/tc126/bo9/fo2262/m1170/ib9/lc99/li2270/dc121/e1/rt1 X001 X051 X091 b05eq09=0
14114 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2165/tc6/bo33/fo2154/m2/ib9/lc18/li2634/dc0/e1/rt1 05:L2271/tc109/bo9/fo2260/m1170/ib9/lc91/li2322/dc104/e1/rt1 09:L2271/tc109/bo9/fo2260/m1170/ib9/lc91/li2322/dc104/e1/rt1 X001 X051 X091 b05eq09=0
14115 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2161/tc6/bo29/fo2150/m2/ib9/lc14/li2634/dc0/e1/rt1 05:L2286/tc136/bo9/fo2275/m1170/ib9/lc113/li2240/dc131/e1/rt1 09:L2286/tc136/bo9/fo2275/m1170/ib9/lc113/li2240/dc131/e1/rt1 X001 X051 X091 b05eq09=1
14116 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2168/tc4/bo33/fo2157/m2/ib9/lc20/li2638/dc0/e1/rt1 05:L2275/tc115/bo9/fo2264/m1170/ib9/lc94/li2305/dc110/e1/rt1 09:L2275/tc114/bo9/fo2264/m1170/ib9/lc94/li2306/dc109/e1/rt1 X001 X051 X091 b05eq09=0
14117 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2168/tc6/bo37/fo2157/m2/ib9/lc22/li2633/dc0/e1/rt1 05:L2276/tc122/bo9/fo2265/m1170/ib9/lc99/li2283/dc116/e1/rt1 09:L2275/tc122/bo9/fo2264/m1170/ib9/lc99/li2283/dc116/e1/rt1 X001 X051 X091 b05eq09=0
14118 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2156/tc2/bo20/fo2145/m10/ib9/lc10/li2643/dc0/e1/rt1 05:L2260/tc106/bo9/fo2249/m1170/ib9/lc88/li2328/dc103/e1/rt1 09:L2259/tc106/bo9/fo2248/m1170/ib9/lc88/li2327/dc103/e1/rt1 X001 X051 X091 b05eq09=0
14119 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2159/tc4/bo25/fo2148/m2/ib9/lc12/li2638/dc0/e1/rt1 05:L2275/tc115/bo9/fo2264/m1170/ib9/lc103/li2307/dc107/e1/rt1 09:L2275/tc115/bo9/fo2264/m1170/ib9/lc103/li2307/dc107/e1/rt1 X001 X051 X091 b05eq09=1
14120 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc2/bo16/fo2141/m10/ib9/lc6/li2643/dc0/e1/rt1 05:L2267/tc104/bo9/fo2256/m1170/ib9/lc88/li2337/dc99/e1/rt1 09:L2267/tc104/bo9/fo2256/m1170/ib9/lc88/li2337/dc99/e1/rt1 X001 X051 X091 b05eq09=1
14121 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2275/tc114/bo9/fo2264/m1170/ib9/lc99/li2303/dc111/e1/rt1 09:L2275/tc114/bo9/fo2264/m1170/ib9/lc99/li2303/dc111/e1/rt1 X001 X051 X091 b05eq09=1
14122 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2168/tc6/bo37/fo2157/m2/ib9/lc22/li2633/dc0/e1/rt1 05:L2280/tc129/bo9/fo2269/m1170/ib9/lc107/li2261/dc123/e1/rt1 09:L2279/tc129/bo9/fo2268/m1170/ib9/lc106/li2260/dc123/e1/rt1 X001 X051 X091 b05eq09=0
14123 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2151/tc1/bo15/fo2140/m10/ib9/lc5/li2645/dc0/e1/rt1 05:L2274/tc108/bo9/fo2263/m1170/ib9/lc88/li2326/dc103/e1/rt1 09:L2274/tc108/bo9/fo2263/m1170/ib9/lc88/li2326/dc103/e1/rt1 X001 X051 X091 b05eq09=1
14124 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc6/bo25/fo2146/m2/ib9/lc10/li2632/dc0/e1/rt1 05:L2280/tc107/bo9/fo2269/m1170/ib9/lc96/li2326/dc101/e1/rt1 09:L2279/tc107/bo9/fo2268/m1170/ib9/lc96/li2326/dc101/e1/rt1 X001 X051 X091 b05eq09=0
14125 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2169/tc10/bo41/fo2158/m2/ib9/lc22/li2626/dc0/e1/rt1 05:L2274/tc113/bo9/fo2263/m1170/ib9/lc99/li2306/dc107/e1/rt1 09:L2274/tc113/bo9/fo2263/m1170/ib9/lc99/li2306/dc107/e1/rt1 X001 X051 X091 b05eq09=1
14126 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/lc5/li2645/dc0/e1/rt1 01:L2157/tc3/bo21/fo2146/m10/ib9/lc11/li2641/dc0/e1/rt1 05:L2274/tc127/bo9/fo2263/m1170/ib9/lc98/li2265/dc123/e1/rt1 09:L2274/tc127/bo9/fo2263/m1170/ib9/lc98/li2265/dc123/e1/rt1 X001 X051 X091 b05eq09=0

## §3 lc/litc/dc distributions (G3 paid)

- E00: lc{5:77} litc{2645:77} dc{0:77} — fully fixed.
- E01: dc{0:77} fixed. lc {5:11 6:7 7:2 8:1 9:1 10:7 11:4 12:4
  14:3 15:4 16:2 17:6 18:3 19:3 20:3 21:5 22:4 24:3 25:2 26:1
  29:1}. litc {2620:1 2621:1 2622:1 2625:1 2626:1 2628:1 2629:3
  2630:1 2631:3 2632:3 2633:5 2634:4 2635:6 2636:2 2637:5
  2638:2 2639:6 2640:1 2641:7 2643:12 2645:11}. lc+litc move
  opposite (litc≈2650−2·lc family); dc pinned 0 at E00/E01.
- E05: lc81-113 (100:7 modal), litc2240-2350, dc95-131.
- E09: lc81-113 (100:7 modal), litc2240-2350, dc95-131.
  E05/E09 lc+litc+dc bands near-identical (twin levels).

## §4 Verdict vs sketch bar

| Bar (Q39-§4) | Result | Met |
| DET 77/77 100% | 77/77 | YES |
| RT self 308/308 | 308/308 | YES |
| RT cross 231/231 | 231/231 | YES |
| E00 tc1 77/77 | 77/77 | YES |
| E05/E09 tc>=94 154/154 | 154/154 | YES |
| E01 spread (record) | tc1-13, modes{2,10,18} | RECORDED |
| E05==E09 bytes (record) | 33/77 | RECORDED |
Counter-examples: none. Splits: 0. Verdict: CONFIRMED.

## §5 Gaps / next

- H1 modes1042 sub-shape (NEW this run, 4 seeds): bo90/94/104 +
  modes1042 + tc99-110 at E05/E09; E05/E09 bo NOT fixed (pilot said
  fixed). Trigger unknown; 14086 splits E05/E09 (E09-1042 only).
  Hunter lane: census trigger (bo vs tc vs litc gate?).
- H2 E05 tc ceiling 136 > pilot 128; E01 modes130/514 absent this
  run (sampling, not contradiction — combined pool now 127 seeds).
- H3 Cross-leg definition assumed (E01 blob × other-level decoders);
  if Q38-style meant another matrix (e.g. every blob × every other
  decoder = 924 legs), that matrix is UNRUN — decode-only, free,
  owed next if coordinator rules so. Self+reported-cross 100% stands
  regardless.
- Drivers: one heredoc via sys.path import (no new files). Zero
  writes except this log. No LZMESH contact. No commits.

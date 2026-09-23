# U34-Q39-LOG — ENCPILOT: determinism 50/50, level-delta census, roundtrip 200/200

Lane: query-probe. Rig: tmp/queryprobe/oq.py FIXED (import-only, no new files).
Reads: oq.py full; U34-Q38-LOG.md full; MAILBOX.md tail (ends L5252
pre-read: REFRESH151; #110-staging + Q37-running-scope noted, no blocker,
zero emission legs). Coordinator finding adopted: LZMESH = Apple
0xE00/0xE01/0xE05/0xE09 ONLY (low byte = level); 0x200 thread DROPPED.
No commits. Single flush.

## §0 Verdict up front

PILOT-GREEN. All four legs MET, 250 encodes (≤500 bar).
- Determinism: 50/50 byte-identical (E01 × 2 encodes each, 0 wobble).
- Level effect: 0/50 same-tc across levels, 0/50 same-enclen; per-level
  tc bands DISJOINT except E05/E09 overlap (E00: tc1 fixed; E01: tc1-14
  spread; E05/E09: tc94-128; E05==E09 len+tc on 23/50).
- Roundtrip: 200/200 decode-exact (50 inputs × 4 levels, self-alg legs).
- 77-seed protocol sketch for Q40: §4. Gaps: §5.

## §1 Design (Q38-method verbatim, fresh seeds)

Inputs: 50 × E5 construction (n=2645; multiset list(range(7))×200 +
list(range(7,256))×5, shuffle Random(400000+f), bytes). Fresh =
f14000-14049 (Q37 max 11499, Q38 max 13399; zero overlap with pool).
Legs per input: E01 encode ×2 (determinism, byte compare); E00/E05/E09
encode ×1 each (level census, oq.parse_comp framing/mode/tc/ib + len);
self-alg roundtrip via oq.verdict (rt = ok AND out==data).
Verbatim invocation (audit rule): python3 heredoc, sys.path insert
tmp/queryprobe, import oq. Encodes: 50×2 + 50×3 = 250 total.

## §2 Determinism (E01, 50 fixed inputs × 2)

50/50 byte-identical, 0 bad, bad-list empty. Encoder is a pure function
of (input, level) on this host at this N — no salt, no time, no ASLR
leak into bytes (byte-level; Q38 §5c len-wobble is cross-run/cross-N,
not same-input).

## §3 Level effect (same 50 inputs × E00/E01/E05/E09)

Per-level tc census (n=50 each):
- E00: tc1 = 50/50. bo15 fixed, modes10 fixed, ib9 fixed, len 2151-2154.
- E01: tc1:4 2:5 3:4 4:8 5:10 6:6 7:5 8:2 9:2 11:1 12:2 14:1 (no
  tc10/13 drawn). modes in {2,10,18,130,514}, bo14-41, ib9 fixed,
  len 2151-2172. E01 collapses to E00 shape (L+tc+bo+m equal) on 4/50
  (14006/14009/14012/14043); byte-equality there UNMEASURED (gap §5).
- E05: tc94-128 spread (94:1 98:1 100:1 101:2 102:1 103:1 104:1 106:1
  107:2 108:5 109:3 110:5 111:1 112:1 113:3 114:2 115:5 116:1 117:1
  118:2 119:1 120:2 121:1 123:1 125:1 126:1 127:1 128:2). bo9 fixed,
  modes1170 fixed, ib9 fixed, len 2260-2285.
- E09: tc95-128 spread (95:1 98:1 100:1 101:3 103:1 104:1 106:1 107:4
  108:4 109:4 110:3 111:1 112:2 113:2 114:2 115:6 117:2 118:1 119:1
  120:2 121:1 123:1 125:1 126:1 127:2 128:1). bo9 fixed, modes1170
  fixed, ib9 fixed, len 2260-2285.
Cross-level: same-tc 0/50, same-enclen 0/50. E05-vs-E09 per input:
both len+tc equal 23/50, tc-only equal 39/50, len-only equal 25/50 —
E05/E09 near-twins with per-input jitter (byte-equality UNMEASURED).
ib=9 universal across all 200 encodes. Framing invariant: bo fixed per
level (15/14-41/9/9), fo = len-11 throughout (single-COMP shape).

Per-input rows (f det | per level L/tc/bo/fo/modes/ib/rt; 00=E00…):
14000 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2164/tc14/bo40/fo2153/m10/ib9/rt1 05:L2270/tc115/bo9/fo2259/m1170/ib9/rt1 09:L2270/tc115/bo9/fo2259/m1170/ib9/rt1
14001 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2158/tc3/bo21/fo2147/m10/ib9/rt1 05:L2266/tc109/bo9/fo2255/m1170/ib9/rt1 09:L2266/tc108/bo9/fo2255/m1170/ib9/rt1
14002 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2168/tc6/bo36/fo2157/m2/ib9/rt1 05:L2267/tc110/bo9/fo2256/m1170/ib9/rt1 09:L2267/tc110/bo9/fo2256/m1170/ib9/rt1
14003 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2164/tc8/bo34/fo2153/m10/ib9/rt1 05:L2280/tc117/bo9/fo2269/m1170/ib9/rt1 09:L2280/tc117/bo9/fo2269/m1170/ib9/rt1
14004 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2166/tc12/bo29/fo2155/m18/ib9/rt1 05:L2274/tc114/bo9/fo2263/m1170/ib9/rt1 09:L2269/tc114/bo9/fo2258/m1170/ib9/rt1
14005 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2170/tc6/bo37/fo2159/m2/ib9/rt1 05:L2283/tc127/bo9/fo2272/m1170/ib9/rt1 09:L2284/tc127/bo9/fo2273/m1170/ib9/rt1
14006 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2153/tc1/bo15/fo2142/m10/ib9/rt1 05:L2272/tc110/bo9/fo2261/m1170/ib9/rt1 09:L2274/tc109/bo9/fo2263/m1170/ib9/rt1
14007 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2172/tc5/bo14/fo2161/m130/ib9/rt1 05:L2263/tc103/bo9/fo2252/m1170/ib9/rt1 09:L2263/tc103/bo9/fo2252/m1170/ib9/rt1
14008 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2161/tc7/bo29/fo2150/m10/ib9/rt1 05:L2283/tc126/bo9/fo2272/m1170/ib9/rt1 09:L2282/tc126/bo9/fo2271/m1170/ib9/rt1
14009 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2153/tc1/bo15/fo2142/m10/ib9/rt1 05:L2272/tc113/bo9/fo2261/m1170/ib9/rt1 09:L2272/tc113/bo9/fo2261/m1170/ib9/rt1
14010 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2157/tc2/bo20/fo2146/m10/ib9/rt1 05:L2277/tc120/bo9/fo2266/m1170/ib9/rt1 09:L2277/tc120/bo9/fo2266/m1170/ib9/rt1
14011 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2157/tc4/bo22/fo2146/m10/ib9/rt1 05:L2276/tc112/bo9/fo2265/m1170/ib9/rt1 09:L2276/tc112/bo9/fo2265/m1170/ib9/rt1
14012 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2153/tc1/bo15/fo2142/m10/ib9/rt1 05:L2269/tc101/bo9/fo2258/m1170/ib9/rt1 09:L2269/tc101/bo9/fo2258/m1170/ib9/rt1
14013 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/rt1 01:L2161/tc5/bo27/fo2150/m10/ib9/rt1 05:L2270/tc107/bo9/fo2259/m1170/ib9/rt1 09:L2270/tc107/bo9/fo2259/m1170/ib9/rt1
14014 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2156/tc4/bo22/fo2145/m10/ib9/rt1 05:L2273/tc107/bo9/fo2262/m1170/ib9/rt1 09:L2272/tc107/bo9/fo2261/m1170/ib9/rt1
14015 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2161/tc7/bo29/fo2150/m10/ib9/rt1 05:L2275/tc114/bo9/fo2264/m1170/ib9/rt1 09:L2274/tc114/bo9/fo2263/m1170/ib9/rt1
14016 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2164/tc5/bo32/fo2153/m514/ib9/rt1 05:L2282/tc118/bo9/fo2271/m1170/ib9/rt1 09:L2279/tc117/bo9/fo2268/m1170/ib9/rt1
14017 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2170/tc11/bo32/fo2159/m18/ib9/rt1 05:L2285/tc123/bo9/fo2274/m1170/ib9/rt1 09:L2285/tc123/bo9/fo2274/m1170/ib9/rt1
14018 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2157/tc5/bo23/fo2146/m10/ib9/rt1 05:L2264/tc100/bo9/fo2253/m1170/ib9/rt1 09:L2264/tc100/bo9/fo2253/m1170/ib9/rt1
14019 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2163/tc4/bo29/fo2152/m2/ib9/rt1 05:L2272/tc118/bo9/fo2261/m1170/ib9/rt1 09:L2274/tc118/bo9/fo2263/m1170/ib9/rt1
14020 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2164/tc5/bo31/fo2153/m2/ib9/rt1 05:L2274/tc115/bo9/fo2263/m1170/ib9/rt1 09:L2274/tc115/bo9/fo2263/m1170/ib9/rt1
14021 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2157/tc6/bo24/fo2146/m10/ib9/rt1 05:L2280/tc125/bo9/fo2269/m1170/ib9/rt1 09:L2279/tc125/bo9/fo2268/m1170/ib9/rt1
14022 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2166/tc5/bo31/fo2155/m2/ib9/rt1 05:L2270/tc113/bo9/fo2259/m1170/ib9/rt1 09:L2273/tc112/bo9/fo2262/m1170/ib9/rt1
14023 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2160/tc4/bo26/fo2149/m10/ib9/rt1 05:L2268/tc111/bo9/fo2257/m1170/ib9/rt1 09:L2268/tc111/bo9/fo2257/m1170/ib9/rt1
14024 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2153/tc7/bo21/fo2142/m10/ib9/rt1 05:L2282/tc128/bo9/fo2271/m1170/ib9/rt1 09:L2281/tc127/bo9/fo2270/m1170/ib9/rt1
14025 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2160/tc5/bo27/fo2149/m2/ib9/rt1 05:L2260/tc94/bo9/fo2249/m1170/ib9/rt1 09:L2262/tc95/bo9/fo2251/m1170/ib9/rt1
14026 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2168/tc9/bo39/fo2157/m2/ib9/rt1 05:L2264/tc108/bo9/fo2253/m1170/ib9/rt1 09:L2264/tc108/bo9/fo2253/m1170/ib9/rt1
14027 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/rt1 01:L2168/tc6/bo37/fo2157/m2/ib9/rt1 05:L2274/tc110/bo9/fo2263/m1170/ib9/rt1 09:L2276/tc110/bo9/fo2265/m1170/ib9/rt1
14028 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/rt1 01:L2170/tc8/bo41/fo2159/m2/ib9/rt1 05:L2284/tc119/bo9/fo2273/m1170/ib9/rt1 09:L2284/tc119/bo9/fo2273/m1170/ib9/rt1
14029 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2157/tc4/bo22/fo2146/m10/ib9/rt1 05:L2270/tc110/bo9/fo2259/m1170/ib9/rt1 09:L2267/tc110/bo9/fo2256/m1170/ib9/rt1
14030 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2152/tc6/bo20/fo2141/m10/ib9/rt1 05:L2276/tc128/bo9/fo2265/m1170/ib9/rt1 09:L2276/tc128/bo9/fo2265/m1170/ib9/rt1
14031 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2155/tc7/bo25/fo2144/m10/ib9/rt1 05:L2265/tc104/bo9/fo2254/m1170/ib9/rt1 09:L2265/tc104/bo9/fo2254/m1170/ib9/rt1
14032 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2155/tc2/bo16/fo2144/m10/ib9/rt1 05:L2261/tc98/bo9/fo2250/m1170/ib9/rt1 09:L2262/tc98/bo9/fo2251/m1170/ib9/rt1
14033 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2161/tc6/bo28/fo2150/m10/ib9/rt1 05:L2277/tc108/bo9/fo2266/m1170/ib9/rt1 09:L2276/tc108/bo9/fo2265/m1170/ib9/rt1
14034 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2164/tc5/bo31/fo2153/m2/ib9/rt1 05:L2262/tc108/bo9/fo2251/m1170/ib9/rt1 09:L2260/tc107/bo9/fo2249/m1170/ib9/rt1
14035 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2161/tc3/bo25/fo2150/m10/ib9/rt1 05:L2275/tc109/bo9/fo2264/m1170/ib9/rt1 09:L2277/tc109/bo9/fo2266/m1170/ib9/rt1
14036 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2152/tc4/bo18/fo2141/m10/ib9/rt1 05:L2275/tc113/bo9/fo2264/m1170/ib9/rt1 09:L2275/tc113/bo9/fo2264/m1170/ib9/rt1
14037 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/rt1 01:L2163/tc5/bo31/fo2152/m2/ib9/rt1 05:L2278/tc115/bo9/fo2267/m1170/ib9/rt1 09:L2278/tc115/bo9/fo2267/m1170/ib9/rt1
14038 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2152/tc2/bo16/fo2141/m10/ib9/rt1 05:L2262/tc102/bo9/fo2251/m1170/ib9/rt1 09:L2261/tc101/bo9/fo2250/m1170/ib9/rt1
14039 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2165/tc12/bo38/fo2154/m10/ib9/rt1 05:L2279/tc116/bo9/fo2268/m1170/ib9/rt1 09:L2279/tc115/bo9/fo2268/m1170/ib9/rt1
14040 d1 00:L2152/tc1/bo15/fo2141/m10/ib9/rt1 01:L2153/tc2/bo16/fo2142/m10/ib9/rt1 05:L2264/tc108/bo9/fo2253/m1170/ib9/rt1 09:L2266/tc107/bo9/fo2255/m1170/ib9/rt1
14041 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2168/tc9/bo39/fo2157/m10/ib9/rt1 05:L2277/tc109/bo9/fo2266/m1170/ib9/rt1 09:L2275/tc109/bo9/fo2264/m1170/ib9/rt1
14042 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/rt1 01:L2160/tc5/bo27/fo2149/m2/ib9/rt1 05:L2271/tc106/bo9/fo2260/m1170/ib9/rt1 09:L2268/tc106/bo9/fo2257/m1170/ib9/rt1
14043 d1 00:L2151/tc1/bo15/fo2140/m10/ib9/rt1 01:L2151/tc1/bo15/fo2140/m10/ib9/rt1 05:L2278/tc121/bo9/fo2267/m1170/ib9/rt1 09:L2278/tc121/bo9/fo2267/m1170/ib9/rt1
14044 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2156/tc4/bo22/fo2145/m10/ib9/rt1 05:L2272/tc101/bo9/fo2261/m1170/ib9/rt1 09:L2272/tc101/bo9/fo2261/m1170/ib9/rt1
14045 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2152/tc2/bo16/fo2141/m10/ib9/rt1 05:L2275/tc110/bo9/fo2264/m1170/ib9/rt1 09:L2277/tc109/bo9/fo2266/m1170/ib9/rt1
14046 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2157/tc4/bo22/fo2146/m10/ib9/rt1 05:L2273/tc115/bo9/fo2262/m1170/ib9/rt1 09:L2276/tc115/bo9/fo2265/m1170/ib9/rt1
14047 d1 00:L2154/tc1/bo15/fo2143/m10/ib9/rt1 01:L2158/tc3/bo21/fo2147/m10/ib9/rt1 05:L2278/tc120/bo9/fo2267/m1170/ib9/rt1 09:L2278/tc120/bo9/fo2267/m1170/ib9/rt1
14048 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2156/tc3/bo21/fo2145/m10/ib9/rt1 05:L2279/tc115/bo9/fo2268/m1170/ib9/rt1 09:L2279/tc115/bo9/fo2268/m1170/ib9/rt1
14049 d1 00:L2153/tc1/bo15/fo2142/m10/ib9/rt1 01:L2165/tc7/bo34/fo2154/m2/ib9/rt1 05:L2267/tc108/bo9/fo2256/m1170/ib9/rt1 09:L2268/tc108/bo9/fo2257/m1170/ib9/rt1

## §4 77-seed protocol sketch (for Q40)

Seed construction: E5 verbatim (Random(400000+f)), fresh f≥14050
(pilot owns 14000-14049; pool owns ≤13399). N = 77 seeds.
Legs per seed (budget 77×(2+3)=385 encodes): E01 ×2 determinism
(byte-identical bar); E00/E05/E09 ×1 census (framing/mode/tc/ib/len
+ lc/litc/dc — ADD vs pilot); self-alg roundtrip all 4; cross-decode
X00/X05/X09 EQ legs (Q38-style, decode-only, free).
Verdict bar proposal: DET 77/77 (bar: 100%, any wobble = FAIL);
RT 308/308 self + 231/231 cross (bar: 100%); level census bars —
E00 tc1 77/77 (pilot 50/50), E05/E09 tc≥94 154/154 (pilot 100/100),
E01 spread recorded no bar (pilot tc1-14); E05==E09 byte-equality rate
recorded no bar (pilot len+tc 23/50 — bytes owed). Counter-example =
any bar miss; verdict CONFIRMED iff all bars MET + 0 splits.

## §5 Gaps / next

- G1 E05/E09 byte-equality: only len+tc compared (23/50 both-equal).
  Byte compare owed Q40 (free: blobs already in hand there).
- G2 E01==E00 collapse cells (4/50 shape-equal): byte-equality
  unmeasured; fold into Q40 determinism leg.
- G3 lc/litc/dc deltas per level: collected-not-printed this run
  (storm budget); Q40 prints + censuses them.
- G4 Cross-decode legs (X00/X05/X09): pilot ran self-alg only;
  Q40 adds Q38-style cross EQ (decode-only, 0 encodes).
- G5 end_ok/gate per cell: collected-not-printed; roundtrip 200/200
  covers correctness, gate census owed Q40.
- Drivers: one heredoc via sys.path import (no new files). Zero writes
  except this log. No LZMESH/contact. No commits.

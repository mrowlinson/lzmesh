# U34-Q37-LOG — POOLSCALE FINAL: 348 fresh tc7 (SHORTFALL on count, arms green)

Lane: query-probe. Rig: tmp/queryprobe/oq.py FIXED (import-only, no new files).
Reads: oq.py full; U34-Q36-LOG.md full; TWIN-BLESSED-R2.md full; T5-RIDERS-R4.md
full (R2 lift = Q36-body LANDED + ≥500 pool THIS RUN); MAILBOX.md tail (through
L1999 = refresh #43 in progress; file append-only, end unread, storm budget).
No commits. FINAL flush (overwrites FLUSH1 partial).

## §0 Verdict up front

SHORTFALL on count; arms green; NO refutation.
- Pooled fresh tc7: 348/500 (69.6%) — 22 clean + 326 smear (class).
- Clean arm: 22/22 PASS-clean (100%, bar ≥95% MET).
- Smear arm: 326/326 PASS-smear class (100%, bar MET); in-scope 324-325/324-325.
- Dist: 2 (E5-9887 smear dc1 + census-1 arm-unrecorded); in-scope pooled 346.
- Self rt-ok 348/348; cross X00/X05/X09 1044/1044 EQ; 0 splits; 0 refuses;
  0 gatefail; 0 counter-examples (no clean-predicted-smear, no smear-predicted-clean).
- Harvest: 4000 encodes exactly (cap MET) + 4 validation pins. tc7 yield 9.95%
  overall (398 found / 4000; 50 dropped rate-probe w/o verdicts → 348 pooled).
  500 needed 12.5% — rate shortfall, not method failure.
- R2 lift: Q36-body + Q37-pool(348) = still <500-scale → R2 stays PROBABLE.
  TWIN-G2 tc7+nff1 now FILLED (Q36 19 + Q37 15 nff1; plus 8 nff0 total).

Per-cell verdict def (oracle-only, Q36-identical): PASS-clean = tc==7 AND nff≤1
AND single-COMP gate AND self rt-ok; PASS-smear = tc==7 AND nff≥2 AND gate AND
self rt-ok. V2 cross legs secondary (reported, all EQ).

## §1 Design (Q36-method verbatim)

Recipe: E3 = 7×200+249×3 (n=2147), E5 = 7×200+249×5 (n=2645); multiset
list(range(7))×200 + list(range(7,256))×rep, shuffle Random(400000+f),
bytes; encode 0xE01; parse oq.parse_comp; nff = blob[9:bo] ff-count (S5.6
operational); gate = end_ok AND len==blklen+1; self rt-ok via oq.verdict;
cross X00/X05/X09 EQ vs data. Pool rule (R2 dual-sourced): band tc3-7,
clean IFF nff≤1, smear IFF nff≥2. Fresh = f≥8000 (Q36 max 7174; zero overlap).
Verbatim invocation (audit rule): python3 heredoc, sys.path insert
tmp/queryprobe, import oq, make(chunk,f) as above, oq.encode(data,0xE01),
oq.parse_comp, nff=sum(1 for b in blob[9:bo] if b==0xFF), oq.verdict self
0xE01 + cross 0xE00/0xE05/0xE09. Ranges: census f8000-8249 E3+E5; perch
f8250-8499 E3+E5 (rate-probe, dropped); b1 E5 f8500-9499; b2a E5 f9500-10499;
b2b E5 f10500-11499.

§1b pins (hypothesis A, first try, 4/4 CAT-EXACT): E3-6206 len1592 tc7 bo27
nff1 dc0 m2 lc11 litc2134 (Q36 len1593); E5-6788 len2174 tc7 bo16 nff0 dc0 m130
lc27 litc2631 (Q36 2173); E3-6213 len1597 tc7 bo29 nff3 (Q36 1596); E5-6209
len2171 tc7 bo39 nff4 (Q36 2170). All gate1 rt1 X EQ/EQ/EQ. Len ±1 = Q36 §5a
wobble, verdict-immune.

## §2 Census + rate-probe (1000 encodes, f8000-8499)

Census f8000-8249 E3+E5 (500): tc7=55 (11.0%), clean=6 smear=49, dist=1,
gatefail=0, rtfail=0, splits=0. tc: 1:30 2:39 3:33 4:39 5:41 6:44 7:55 8:35
9:40 10:27 11:29 12:28 13:17 14:16 15:9 16:7 17:5 18:2 19:3 20:1.
nff(tc7): 1:6 2:14 3:23 4:10 5:2. Per-cell f/rows NOT recorded (counts only)
— pooled with caveat (§5a).
Per-chunk f8250-8499 (500): E3 enc250 tc7=17 clean=0 smear=17 (6.8%);
E5 enc250 tc7=33 clean=2 smear=31 (13.2%). No gate/rt/cross, no f/rows —
DROPPED from pool (rate-probe only, 500 encodes sunk). E5 selected for harvest.

## §3 Harvest E5 (3000 encodes, f8500-11499, full rows)

B1 E5 f8500-9499 (1000): tc7=96 (9.6%) clean=6 smear=90 dist=0 gf=0 rf=0 sp=0.
tc: 1:98 2:125 3:137 4:120 5:130 6:101 7:96 8:66 9:46 10:32 11:20 12:14 13:8
14:2 15:2 16:3.
B2a E5 f9500-10499 (1000): tc7=110 (11.0%) clean=5 smear=105 dist=1 gf=0 rf=0
sp=0. nff: 0:4 1:1 2:30 3:41 4:27 5:7.
B2b E5 f10500-11499 (1000): tc7=87 (8.7%) clean=5 smear=82 dist=0 gf=0 rf=0
sp=0. nff: 0:2 1:3 2:20 3:39 4:20 5:3.
Harvest subtotal: 293 tc7 (16C/277S), dist=1 (E5-9887), 0 fails, 0 splits.

Clean arm full rows (16 with detail; +6 census nff1 f-unrecorded = 22):
E5 8667: len2153 tc7 bo21 nff1 dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 8684: len2158 tc7 bo26 nff1 dc0 m2 lc10 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9161: len2171 tc7 bo16 nff0 dc0 m130 lc27 litc2631 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9287: len2153 tc7 bo21 nff1 dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9342: len2158 tc7 bo27 nff1 dc0 m2 lc11 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9465: len2153 tc7 bo21 nff1 dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9537: len2168 tc7 bo10 nff0 dc0 m138 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 9844: len2171 tc7 bo16 nff0 dc0 m130 lc26 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10339: len2166 tc7 bo10 nff0 dc0 m138 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10436: len2158 tc7 bo27 nff1 dc0 m2 lc11 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10494: len2174 tc7 bo16 nff0 dc0 m130 lc27 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10510: len2152 tc7 bo21 nff1 dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10780: len2166 tc7 bo10 nff0 dc0 m138 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 10919: len2168 tc7 bo10 nff0 dc0 m138 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 11185: len2158 tc7 bo27 nff1 dc0 m2 lc11 litc2631 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 11396: len2158 tc7 bo27 nff1 dc0 m2 lc11 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
nff0 (7): 9161/9537/9844/10339/10494/10780/10919 (bo10/m138 or bo16/m130).
nff1 (9 listed + 6 census = 15).

Smear arm f-lists (277 with rows; all gate1 rt1 X EQ/EQ/EQ PASS-smear; nff 2..5):
B1-90: 8521 8524 8536 8538 8546 8586 8588 8595 8611 8616 8619 8629 8634 8637 8646
8652 8663 8668 8674 8676 8707 8720 8724 8726 8749 8773 8783 8799 8805 8809 8818
8850 8854 8869 8871 8875 8884 8901 8935 8945 8959 8961 8982 8985 8986 9001 9019
9029 9032 9038 9051 9060 9087 9090 9092 9117 9121 9127 9142 9159 9180 9182 9187
9204 9231 9232 9239 9277 9290 9291 9319 9322 9330 9366 9370 9378 9391 9393 9396
9403 9422 9425 9437 9446 9458 9462 9479 9486 9493 9494.
B2a-105: 9517 9525 9533 9538 9539 9548 9550 9556 9564 9574 9583 9608 9628 9633 9637
9643 9666 9668 9671 9688 9698 9722 9725 9734 9740 9743 9753 9782 9815 9827 9830
9847 9863 9871 9880 9887(DIST-dc1) 9910 9921 9934 9942 9944 9959 9963 9967 9984
9986 10006 10028 10030 10039 10043 10061 10066 10068 10074 10075 10085 10116 10120
10121 10127 10131 10147 10151 10161 10170 10179 10180 10183 10192 10198 10202 10220
10227 10229 10233 10234 10240 10242 10251 10269 10282 10283 10305 10309 10312 10313
10330 10351 10355 10358 10362 10384 10406 10407 10410 10417 10421 10437 10442 10447
10461 10470 10473 10480.
B2b-82: 10501 10508 10517 10542 10558 10563 10565 10570 10573 10610 10624 10643 10649
10653 10661 10703 10717 10727 10739 10767 10771 10787 10806 10809 10840 10871 10883
10888 10921 10939 10951 10958 10972 10976 10990 10992 11000 11016 11044 11071 11123
11136 11142 11144 11148 11160 11169 11173 11181 11182 11190 11199 11210 11217 11222
11229 11233 11246 11261 11277 11279 11298 11304 11345 11355 11357 11359 11378 11381
11382 11391 11395 11397 11406 11416 11422 11442 11456 11459 11468 11478 11489.
Census-49 smear: f unrecorded (counts + nff dist §2 only).
DIST row: E5 9887: len2162 tc7 bo32 nff2 dc1 m514 lc15 litc2628 gate1 rt1 X EQ/EQ/EQ PASS-smear/DIST.

## §4 Tally + verdict

Encodes: 4000 harvest (cap MET) + 4 pins = 4004 oracle encodes. tc7 found 398
(9.95%); pooled 348 (perch-50 dropped); in-scope 346.
Clean 22/22 (100%) incl 7 nff0 + 15 nff1; smear 326/326 class (100%),
324-325 in-scope (census-dist arm unrecorded). Self 348/348 rt-ok; cross
1044/1044 EQ; 0 splits; 0 refuses; 0 FAILs; 0 counter-examples.
Bar ≥95% both arms + 0 splits: MET on arms. Count 348 < 500: SHORTFALL.
Verdict: SHORTFALL (pool-scale missed; pool rule UNREFUTED, 348/348 consistent).
Q28 standing carried CONFIRMED (Q36 §0; untouched). Q36 BAND-CONFIRMED carried.

## §5 Caveats (verdict-immune except count)

(a) Census-55 rows unrecorded (f/nff-per-cell unknown beyond dists) — counted
with summary evidence only; re-derivable via verbatim recipe + range.
(b) Perch-50 dropped (no gate/rt/cross) — 500 encodes sunk on E3-vs-E5 decision.
(c) Census-dist arm unrecorded → in-scope clean/smear split 21-22/324-325 (total
346 exact). Class rates exact either way.
(d) Len ±1 vs hypothetical re-runs (Q36 §5a wobble) — rule consumes tc+nff only.
(e) Mailbox end unread past L1999 (#43 in progress, append-only, storm budget).
(f) G2 decoder grade still OWED (Q36 §5c carried) — framing-side only here.

## §6 Gaps / next

- G3 pool: +152 tc7 (≈1500 encodes @10%) to hit 500-scale; recommend E5 f11500+.
- G2: decoder-lane grade of 22 clean candidates (16 rows §3 + 6 census via re-run).
- No re-probe owed on pooled 348: 348/348 PASS, 1392/1392 decode legs green.
- Drivers: heredoc via sys.path import (no new files). Zero writes except this log.
  No LZMESH/contact. No commits.

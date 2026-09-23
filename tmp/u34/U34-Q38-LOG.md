# U34-Q38-LOG — POOLTOPUP FINAL: 171 fresh tc7, pool 519/500 POOL-CONFIRMED

Lane: query-probe. Rig: tmp/queryprobe/oq.py FIXED (import-only, no new files).
Reads: oq.py full; U34-Q37-LOG.md full; TWIN-BLESSED-R2.md full; MAILBOX.md tail
(ends L5252 pre-read: #110-staging + REFRESH151; Q37-running-scope noted, no
blocker, zero emission legs). No commits. Single flush.

## §0 Verdict up front

POOL-CONFIRMED. Count bar + both arm bars + 0 splits all MET.
- Q38 fresh tc7: 171 (2 clean + 169 smear), all full rows, 0 fails, 0 dist.
- Pooled Q37+Q38: 519/500 (103.8%) — 24 clean + 495 smear (class).
- Clean arm: 24/24 PASS-clean (100%, bar ≥95% MET).
- Smear arm: 495/495 PASS-smear class (100%, bar MET); in-scope 493-494
  (Q37 census-dist arm unrecorded; Q38 dist-free).
- Self rt-ok 171/171 Q38 (519/519 pooled); cross X00/X05/X09 513/513 EQ Q38
  (1557/1557 pooled); 0 splits; 0 refuses; 0 gatefail; 0 counter-examples.
- Harvest: 1900 encodes exactly + 2 validation pins. tc7 yield 9.0% Q38
  (171/1900); pooled yield 519/5900 = 8.8% over Q37+Q38 harvest.
- R2 lift leg-2 (≥500 pool THIS RUN): SATISFIED 519 ≥ 500 — R2 lift now
  Q36-body + Q37/Q38-pool complete; promotion rides verdict/spec lanes.

Per-cell verdict def (oracle-only, Q36/Q37-identical): PASS-clean = tc==7 AND
nff≤1 AND single-COMP gate AND self rt-ok; PASS-smear = tc==7 AND nff≥2 AND
gate AND self rt-ok. V2 cross legs secondary (reported, all EQ).

## §1 Design (Q37-method verbatim, fresh seeds)

Recipe: E5 = 7×200+249×5 (n=2645); multiset list(range(7))×200 +
list(range(7,256))×5, shuffle Random(400000+f), bytes; encode 0xE01; parse
oq.parse_comp; nff = blob[9:bo] ff-count (S5.6 operational); gate = end_ok AND
len==blklen+1; self rt-ok via oq.verdict; cross X00/X05/X09 EQ vs data. Pool
rule (R2 dual-sourced): band tc3-7, clean IFF nff≤1, smear IFF nff≥2.
Fresh = f≥11500 (Q37 max 11499; zero overlap). E5-only (Q37 §2 showed
E5 13.2% vs E3 6.8%; no rate-probe repeated — 0 encodes sunk).
Verbatim invocation (audit rule): python3 heredoc, sys.path insert
tmp/queryprobe, import oq, make/size/parse/nff/legs as Q37 §1. Ranges: b3 E5
f11500-13099 (1600); b4 E5 f13100-13399 (300 top-up).

§1b pins (Q37 §1b reproducibility, 2/2 CAT-EXACT first try): E5-6788 len2174
tc7 bo16 nff0 dc0 (Q37 len2174 EXACT); E3-6206 len1592 tc7 bo27 nff1 (Q37
len1592 EXACT). Zero wobble this run; method continuity confirmed.

## §2 Harvest E5 (1900 encodes, f11500-13399, full rows)

B3 E5 f11500-13099 (1600): tc7=148 (9.25%) clean=2 smear=146 dist=0 gf=0
rf=0 sp=0.
tc: 1:147 2:202 3:236 4:177 5:197 6:186 7:148 8:106 9:82 10:43 11:45 12:13
13:8 14:2 15:3 16:3 17:1 18:1.
nff(tc7): 0:1 1:1 2:46 3:60 4:33 5:7.
B4 E5 f13100-13399 (300): tc7=23 (7.7%) clean=0 smear=23 dist=0 gf=0 rf=0
sp=0.
tc: 1:32 2:42 3:34 4:33 5:35 6:43 7:23 8:19 9:11 10:16 11:7 12:2 13:1 15:1
16:1.
nff(tc7): 2:4 3:12 4:5 5:2.
Harvest subtotal: 171 tc7 (2C/169S), dist=0, 0 fails, 0 splits.

Clean arm full rows (2; +Q37 22 = 24 pooled):
E5 12693: len2152 tc7 bo21 nff1 dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 12942: len2174 tc7 bo16 nff0 dc0 m130 lc27 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
Shapes match Q37 clean families (bo21/m10/nff1; bo16/m130/nff0).

Smear arm f-lists (169 with rows; all gate1 rt1 X EQ/EQ/EQ PASS-smear; nff 2..5):
B3-146: 11507 11517 11521 11526 11527 11528 11530 11554 11555 11560 11569 11571
11611 11621 11624 11637 11690 11691 11696 11719 11723 11726 11729 11734 11735
11739 11781 11791 11815 11818 11819 11845 11846 11847 11856 11857 11873 11877
11897 11900 11910 11923 11937 11952 11953 11954 11955 11996 11999 12000 12013
12022 12037 12040 12041 12046 12081 12082 12086 12098 12100 12124 12131 12187
12189 12195 12199 12208 12219 12232 12252 12260 12267 12271 12296 12300 12330
12332 12348 12376 12380 12386 12389 12392 12409 12410 12415 12416 12428 12434
12449 12454 12460 12483 12504 12509 12544 12546 12563 12578 12596 12599 12605
12617 12618 12622 12628 12642 12676 12684 12697 12698 12728 12734 12735 12757
12760 12777 12786 12788 12794 12797 12811 12822 12873 12881 12882 12884 12889
12904 12909 12917 12941 12946 12956 12958 12963 12980 13004 13022 13030 13037
13039 13051 13081 13087.
B4-23: 13130 13134 13141 13161 13164 13177 13187 13192 13205 13220 13234 13240
13253 13291 13294 13297 13318 13346 13347 13355 13364 13392 13394.

## §3 Tally + combined verdict

Encodes: 1900 harvest + 2 pins = 1902 oracle encodes. tc7 found 171 (9.0%);
pooled 171 (nothing dropped — every tc7 carried full gate/rt/cross).
Clean 2/2 (100%) incl 1 nff0 + 1 nff1; smear 169/169 class (100%), all
in-scope (dist 0). Self 171/171 rt-ok; cross 513/513 EQ; 0 splits; 0 refuses;
0 FAILs; 0 counter-examples.
Pooled Q37+Q38: 519 tc7 (24C/495S class); clean 24/24; smear 495/495 class,
493-494 in-scope; self 519/519; cross 1557/1557; 0 splits.
Bar (total ≥500 tc7 at ≥95% both arms + 0 splits): MET on all three.
Verdict: POOL-CONFIRMED (pool rule holds at 500-scale, 519/519 consistent).
Q28 standing carried CONFIRMED (Q36 §0 via Q37 §4; untouched). Q36
BAND-CONFIRMED carried. TWIN-G2 tc7+nff1: +1 (E5-12693; pooled nff1 now
Q36 19 + Q37 15 + Q38 1 = 35).

## §4 Caveats (verdict-immune)

(a) Q38 rows fully recorded (§2) — no Q37-§5a-style census caveat on new
cells; pooled in-scope split 517-518 carries Q37 §5c only.
(b) Q38 clean arm thin (2 cells) — pooled clean 24/24 still ≥95% with margin;
no clean-side stress added.
(c) Len values run-local (Q36 §5a wobble) — rule consumes tc+nff only.
(d) Mailbox read = tail only (ends L5252); file append-only, end verified
intact, storm budget.
(e) G2 decoder grade still OWED (Q36 §5c via Q37 §5f carried) — framing-side
only here.

## §5 Gaps / next

- G3 pool: CLOSED 519/500 — no further harvest owed for R2 lift leg-2.
- G2: decoder-lane grade of 24 clean candidates (Q37 22 + Q38 2 rows §2).
- No re-probe owed on pooled 519: 519/519 PASS, 2076/2076 decode legs green.
- Drivers: heredoc via sys.path import (no new files). Zero writes except
  this log. No LZMESH/contact. No commits.

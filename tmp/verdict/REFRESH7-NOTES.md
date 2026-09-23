# REFRESH7-NOTES.md — verdict refresh7 checkpoint log

Task: refresh VERDICT-DRAFT.md with M24 + COMP-R8 + FUZZDEC-R8(absent) +
APPENDIX-G + triage8 + u21 + re-grade gates (G2 re-green?) + percent +
done-def.
Wall: read_file ONLY on allowed lanes (verdict/portrepo-DECISIONS/
compverify-round8/triage/derivation/specfinal/implenc-u21-headers).
GAPLOG-u21 headers-only per brief (80-line window: Tasks 1+2a+2b
headers; code sections unread). No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: NO M25 — DECISIONS.md ends at M24 close (absent, not
skipped); zero merge-pending. COMP-R8 read DIRECT. FUZZDEC-R8
ABSENT at verdict read time (not skipped — decode row-flips
undecided). Triage refresh8 "no new compverify" is STALE —
COMP-R8.md EXISTS (M24 DUT, E2a 34/36 ceiling + sliver-8 + spots,
graded direct).

## Flush 1 (reads complete + header — task 1)

- DECISIONS M24 (round-12 dec-u6q + enc-u22): u6q Final (FLUSH5,
  5/5 forged, 2 hunks: e00 5B-overlong u<=254 -> C16-FAIL + ZA
  [9,bo)-slack tolerance) + u22 VERDICT (Tasks 1-5, 1787/0 probe,
  13-edit TEST2-only + RAW tiny-tail set lane-side); u6s/u21
  planning-only ignored. Dec: 2 surgical hunks onto port file
  (no wholesale cp; residual 1 comment line where PORT newer kept,
  code identical). Enc: 11 edits applied (SPLITMIN/RAWMAX + sched
  floors + u22_tail_raw + RAW-tail branches), post-diff EMPTY.
  Gates: build zero-warning, unit 649/5 (5 = m22-e2a sliver pins
  flipped to NEW R7-oracle shapes BY DESIGN; other 18 green incl
  m19-m12 9/0 + m21-wrap 8/0 FIXED lane-side + roundtrip 127/0),
  selftest OK, smoke PASS 1232/0. Proofs transient: u6q 5/5
  (P1 overlong REFUSE / P2 minimal 259xA / P3 slack 20xA / P4
  exact 20xA / P5 underlong REFUSE) + u22 9/9 (16394-16397
  2-block + 49162-49165 3-block + 16393 27B freeze, roundtrip-ok).
- COMP-VERIFY-R8 (M24 DUT beef761f, built 08:45; oracle pinned
  R3-R7-identical; frozen bin, ALL probes vs freeze; no source
  read, no commits, no make clean): E2a 29->34 (EXACTLY 5 sliver
  rows flip at R7-oracle sizes, other 31 frozen; port COMP 34/34
  self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36, 0 crash/nondet);
  sliver-8 forensics 8/8 ident/self/o_dec_p/p_dec_o/END-exact
  (incl 3 out-of-corpus windows; ds chains exact; tail-12 hex
  tag00 exact); TARGET CORRECTION 34/36 = true ceiling (2 U10-CNT
  cells 65536/100000 port-RAW vs oracle-COMP 79B, u22 leaves
  n>65535 RAW by design, frozen; u22 "7 flips" text miscounts,
  code exactly right); e00/ZA spots Part A 37/37 valid ident
  (u6q valid-shape no-op) + Part B 246/246 mutant differential
  agree (fetch/slack paths); 179-corpus ROW-IDENTICAL (166 ident,
  EXP/M12 identical); SHAPE-R 124 + SHAPE-P-SUF 175 reruns
  ROW-IDENTICAL; unit 649/5 confirms M24 T5 exact (m23-match-wrap
  12/0 new green). Verdict: M24 CONFIRMED both halves.
- FUZZDEC-R8: ABSENT (read attempt = no such file). Decode
  frozen-pool flips UNDECIDED. R8 spots are cross-checks, not
  the frozen 107,520 pools — no upgrade to the fuzz axis.
- OPEN-FIXES refresh8: 5 closed (M24-merge, u6q MERGED, u22
  MERGED, FUZZDEC-R7 leg, old test-pins FIXED) + #53 fuzz-leg
  CLOSED + R6-closures-hold-R7; 1 new row (m22-e2a 5-pin) +
  u21 wiring (hunks1-3, hunk4 owed) + R8-rollover + #53 tension
  recorded. Open 17 (0 P0; 2 P1 merged-but-unverified; encoder
  docket 5 with E2a-7/36 MERGED out; 1 test-pins; 0
  merge-pending; 1 rerun bundle; models lump; batch-7). Claim
  table: E2a-remainder CLOSED-MERGED (COMP-R8 decides — now
  DECIDED by R8 direct, verdict supersedes); #53 merge-proof-only
  (tension recorded, stands — R8 did NOT rerun wrap probes).
- REFRESH8-NOTES: P1-mech TOP merged-but-unverified (R7 DUT =
  pre-u6q M23, persistence does NOT falsify); encoder smaller
  (E2a MERGED, u21 wiring); proof bundle third (5-pin cheapest);
  9 reruns owed (test-pin + FUZZDEC-R8 + COMP-R8 + wrap-probe +
  fullbattery-R5 + M12 + R-R15/R-116 + finals + spec docket);
  traps: R7-DUT M23 / R7-compverify-DUT M22 / #53 tension /
  unit +12 unnamed / 7-vs-8 superset / u21 NOT merged / R4-DUT
  M16 / smoke 1232 PASS x3.
- PARITY-BRIDGE: re-read, no new revision — 0/288 explained
  per-fam, periodic line DONE, u19/u20 gates. u19/u20/u22 all
  now merged+proven per its steer (u19 fires last, u20/u22
  split-only, no p-extend).
- PROMOTE-CHECKLIST round6: 8/21 GREEN, G2 RED 636/6, G16
  narrow (R7 owed per its text — stale, R7 ran), G17 R4 owed —
  stale vs M24 (u22/u6q unlisted); verdict re-grades
  independently.
- APPENDIX-G-EDGE: unchanged docket CLOSED (R-C11-CLOSE binding
  + R-R15-EDGE tolerated + R-Q13-CELL executable + C-NEW1 OPEN
  + C-NEW2 watch, D-G1..D-G4 drafts). No new specfinal round.
- GAPLOG-u21 headers: SHAPE-R12 picked (U19-R12 partial close:
  lead r0 in {1,2} + isolated interior singletons, last>=3,
  disjoint from u19); Tasks 1+2a+2b flushed (plan + hunks1-3
  decls/want/seam); hunk4 section OWED, compile pending
  decl-only, NOT merged. Non-goals hold. Open U21-R12B +
  U21-LIT2 (oracle decides) + k>10/e00-Huffman + seq/text +
  U18-PMAX + U10-CNT + F5.
- Header + OVERALL rewritten (decoder ~98% with frozen-pool
  caveat, encoder ~78%, NO-GO general; unit RED pin-only new
  pins flagged; FUZZDEC-R8 absent flagged).

## Flush 2 (gate table — task 2)

Gate count HOLDS 8/21 hard-GREEN: G2 re-green? NO — stays RED
narrow but on NEW pins (M24 649/5 = 5 m22-e2a sliver flips BY
DESIGN asserting oracle-REFUTED absorbs; M23-stale m19-m12 9/0 +
m21-wrap 8/0 FIXED lane-side; COMP-R8 confirms 649/5 exact;
+12 = m23-match-wrap 12/0 resolves triage8 trap; test-lane
owned, zero code risk — pin churn, NOT regression). G1/G3/G4
hold via M24 (smoke PASS M10-M24; corpus gaps +sliver note).
G7 holds (+u6q merged, u6s planning-only, zero merge-pending).
G9/G10/G13/G15 hold (byte-freeze confirmed by R8 triple
row-identical; mtf green at M24). Partials: G5 (still only R4
file, FAIL-ENC, staler build; 7-vs-8 reconciled for R5); G6
~88%->~90% (u6q landed + spots + R8 row-identical + m23-wrap
green; open: FUZZDEC-R8 flips + #53 row-level/tension + killers
+ P1 fallback + M12-tension + R-R15/R-116); G8 (u22 PROVEN
34/36 ceiling + 8/8 class + byte-freeze; 7-vs-8 RECONCILED;
u21 hunks1-3/hunk4-owed NOT merged; stale-high E1/E2b + seq/text
+ U10-CNT + style deltas open; (a) still M21-DUT); G16 ~94%->
~95% (R7 stands + u6q merge-proof + R8 spots green; FUZZDEC-R8
ABSENT = deciding leg unrun; row-level + reruns owed); G17 RED
with R3 now STALE vs M24 (R4 owed; gaps persist); G18 (A1 x3);
G11/G12 (+U21 sub-gaps, U20-TAIL13 CLOSED-PROVEN out, R-015
narrowed PROBABLE, R-116 executable, C-NEW1 docketed); G14/G19
(+u22/u6q lanes, R8 0-crash)/G20/G21 RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as
merged-but-unverified — flips + #53 row-level/tension + hunt
fallback; encoder docket #2 shrunk again with E2a CLOSED;
proof bundle #3 leads with 5-pin cheapest close + FUZZDEC-R8
new top verify item). CLOSED preamble adds M24 merge,
u22-PROVEN, u6q-MERGED, old-pins-FIXED, COMP-R8 leg,
7-vs-8-reconciled, R7-closures-hold-R8. New rank: 1 decoder P1
(R8 flips + row-level/tension + fallback), 2 encoder docket
(E1-remainder + E2b + u21-hunk4 + PARITY-BRIDGE steer), 3 proof
bundle (5-pin + FUZZDEC-R8 + fullbattery-R5 + #53 rerun + M12
re-probe + PERFMUST-R4 + finals; COMP-R8 DONE out), 4 killers
((b) still M21-DUT, COMP-R8 166/179 direct + 283 spots),
5 models (+U21, -U20-TAIL13, C11 closed), 6 G5+R-130, 7 perf
(R3 STALE vs M24, R4 owed), 8 G19+minors (u21 joins at merge),
9 G20/G21+DOCS batch (+M24/R8/u6q/tension/ceiling notes).
§3: ~87% -> ~89% (decoder ~98% HOLD on merged-but-unverified,
encoder ~76%->~78% on u22 E2a-close + u21 wiring, verification
~83%->~85% on COMP-R8 leg, publish ~38%->~40%). Basis rebuilt:
M24 merge, COMP-R8 34/36 + 8/8 + 37/37 + 246/246 + triple
row-identical, u6q 5/5 + discriminator, old-pins fixed,
u21 Tasks 1+2a+2b. Gate sanity 10/23 ≈ 43% lower bound ->
~89% weighted. NOT-90% guard (E1 remainder, FUZZDEC-R8 absent,
test-pins red, fullbattery-R5 + PERFMUST-R4 unrun, G5,
license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1/G3/G4 (M24 baselines), G7 (+u6q merged, flips +
row-level ride G6/G16), G9, G10, G13 (+M24 mtf green), G15 (+audit
#14). RED NARROW: G2 pin-only (still RED — NEW 5 pins), G16 ~95%
(R7 leg + spots green, FUZZDEC-R8 + row-level + reruns owed). RED
PARTIAL: G6 ~90% with row-level caveat (was ~88%), G8 (u22 proven,
u21-hunk4 + E1-remainder open). RED: G5 (staler build), G11, G12
(OPEN-guess narrowed: R-015 pinned PROBABLE, R-116 executable,
U20-TAIL13 out), G14, G17 (R3 STALE vs M24, R4 owed), G18 (A1 x3),
G19 (+u22/u6q, R8 0-crash), G20, G21. Wall+iOS GO (no new runs).
Waiver log empty.

## Flush 5 (this file — DONE)

Refresh7 COMPLETE. Gates HOLD 8/21 hard-GREEN (G2 pin-churn, no
code regression). No commits. Wall kept (read_file on allowed
lanes only + u21 headers-only; COMP-R8 direct; FUZZDEC-R8 absent
not skipped; writes to the 2 allowed files). Net: ~87% -> ~89%.
Note on G2: still RED on NEW pins — M23-stale sets (m19-m12 4 +
m21-wrap P2/P4) are FIXED lane-side (9/0 + 8/0), and the 5
m22-e2a sliver pins assert oracle-REFUTED U20-TAIL13 absorbs
COMP-R7 falsified + COMP-R8 byte-confirms split (41-44B/70B).
Merge correctly refused to revert oracle-confirmed bytes.
Close path: test-lane 5-pin flip -> G2 GO.
Note on triage8 staleness: OPEN-FIXES refresh8 + REFRESH8-NOTES
say "no new compverify / COMP-R8 owed" — COMP-VERIFY-R8.md EXISTS
at verdict read time (M24 DUT, 34/36 ceiling + 8/8 class + spots
+ triple row-identical). Verdict grades the encode axis from R8
direct, not triage second-hand (same pattern as refresh6's
R7-fuzzdec note). Triage open-17 composition otherwise adopted
verbatim (minus COMP-R8 owed, now DONE).
Note on +12 resolved: triage8 flagged M24 649+5=654 as "+12 vs
M23, merge names no new suite" — COMP-R8 §1 names new
m23-match-wrap 12/0 green. 642+12=654 exact. No hidden swap.
Note on 7-vs-8 RECONCILED: COMP-R8 forensics closes it — corpus
non-ident 7/36 = 5 sliver windows (16394-16397 + 49165) + 2
U10-CNT cells (65536/100000); full 8-window class = 5 in-corpus
+ 3 out-of-corpus (49162-49164); ALL 8 now byte-identical. No
fullbattery reconcile needed on this count (R5 still owes the
E1/E2a re-census).
Note on ceiling correction: triage8 + u22 lane text predict E2a
29/36 -> 36/36 — COMP-R8 CORRECTS to 34/36 true ceiling (2
U10-CNT RAW-carried by design, frozen). Verdict adopts 34/36
HIT + E2a CLOSED-except-U10-CNT. The lane code is exactly
right; only the prediction text miscounted.
Note on #53 tension standing: triage8 records FUZZDEC-R7 §#53
vs COMP-R7 §5 tension (7/7 cited, probes NOT rerun) — COMP-R8
also does NOT rerun wrap probes (179+E2a+shaper+shapesuf+
sliver8+e00za only), so the tension STANDS. Verdict credits
ONLY M23 T6 7/7 merge-proof; compverify-grade 7/7 + oracle
cross-legs still owed in a decode round.
Note on FUZZDEC-R8 absent: the TOP verify item. u6q is
merge-proofed (5/5 + discriminator) + spot-checked (37/37 +
246/246) but the frozen R4-R7 pools are undecided. Do NOT cite
R8 spots as the fuzz verdict — different population. R8 decides
REV/ZA flips or the hunt continues (fallback: non-wrap non-cap
mechanisms, HOLDs carried).
Triage 17-open reconciled: 0 P0, 2 P1 (REV-e00-8 + ZA-mut-417,
both R7-confirmed pre-u6q, u6q merged-but-unverified) + encoder
docket 5 (E2a-7/36 MERGED out, u21 in) + test-pins (new 5-pin) +
rerun bundle (COMP-R8 DONE out, FUZZDEC-R8 still owed) + models
(+U21, -U20-TAIL13, +C-NEW1, R-015 narrowed) + batch-7 carry as
verdict blockers 1-9.
Top risks: FUZZDEC-R8 flips, #53 row-level rerun (+tension),
test-pin re-green, E1-remainder census (fullbattery-R5), u21
hunk4 landing, P1-mech fallback hunt, seq/text general 0%,
killers, models (+C-NEW1 docket), G5 two-build, PERFMUST-R4
(enc-2x check), re-audit, license/docs. Live-misdecode class
stays GONE on valid cells (R4+R7 valid-DIFF 0 + R8 spots 0
disagree); both P1 fixes are landed in the fail-closed
direction (u6r refuse-arm, u6q overlong-refuse/slack-accept
per oracle).

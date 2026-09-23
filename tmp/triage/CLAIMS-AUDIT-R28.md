# CLAIMS-AUDIT-R28 — FUZZDEC-R11 P0-CLOSED verification

Date: 2026-09-17. Auditor: cleanroom-re. Wall: read_file ONLY
FUZZDEC-R11 + R11 FLUSH1-3 + R11 aggregate/drain/added/campaign/closure/
char/rev8/preview/pair logs + FUZZDEC-R10 + REFRESH28-NOTES +
CLAIMS-AUDIT-R27 + DECISIONS MERGE-M36 + MAILBOX tail. NO base search,
NO main LZMESH, NO evidence, NO .c. No commits.

STATUS: FLUSH 1/4 (drain).

## T1 — drain arithmetic 884->415 (UPHELD, first-hand)

R10 basis (FUZZDEC-R10, read direct): R9 423 = 415 ZA + 8 REV;
R10 added 469 (all ZA: 47 VALID + 422 MUT), removed 8 (REV).
423+469-8 = 884 EXACT. R10 per-shard findings sum 111+93+104+92+
129+123+126+106 = 884 EXACT (verified here).

R11 close (aggregate_r11.log L1+L5): R10 884, R11 415, added 0,
removed 469. 884-469 = 415 EXACT. R11 per-shard sum 55+55+47+61+
61+34+47+55 = 415 EXACT (verified here).

Set-exactness PROVEN both directions, not asserted: drain_r11.log L1
`removed=469 added10=469 removed-minus-added=0 added-minus-removed=0`
= symmetric difference zero both ways. Corroborated by 3 independent
legs: aggregate added/removed 0/469 + closure redrive (469 R10-only
-> 422 MUT + 47 VALID ALL both-ok-equal, R11-only 0) + added_r11
(ADDED total 0, added_r11.txt 0 lines). No carried row closed, no new
row opened — 5 agreeing records.

Carried stability: stable=415 moved=0; transitions ZA->ZA 415 ONLY
(char_r11.log). Preview (preview_r11.log: 415 ZA + 422 agree + 47
agree) reproduced EXACTLY by campaign — pre-registered prediction hit.

Sanity triple-lock: R11 27787+81558+415 = 109760 EXACT; R10 27318+
81558+884 = 109760 EXACT; R9 27787+81550+423 = 109760 EXACT (all
verified here). both-ok-equal 27318->27787 = +469 EXACTLY the closes;
both-refused 81558->81558 = 0 (REV-8 held); R11 ok-count == R9 EXACT,
ref == R9+8 (earned REV closes). Agree-counts reproduce pre-P0
baseline + earned closes, no more no less.

Caveat (non-blocking): drain/added/aggregate .py scripts outside
read-allow (unread) — key-construction (shard,input,selector,mut_idx)
correctness assumed. Mitigated: 5 independent log legs + preview +
byte-stability all agree; single-script bug cannot fake all six.

T1 verdict: UPHELD. Drain arithmetic closes to the row.

## T2 — R10<->R11 comparability (UPHELD, behaviorally verified)

Pools/seeds: FLUSH1 claims decfuzz md5 628aef4e == R2-R10 (single-
source record, hash unverifiable from allow). VERIFIED behaviorally
instead — stronger leg: 415/415 carried mut rows byte-identical,
moved=0 (stable sha256 seeds reproduced mutant bytes exactly); REV-8
ops match R10 record per-row (see T3); preview==campaign exact.
Same-pools/seeds CONFIRMED by bytes, not by md5 cite.

Oracle pin: sha string 5bd4fef5...cabe...ab43cf5 VERIFIED IDENTICAL
char-for-char R10-doc vs R11-doc (compared here). Bit-copy
provenance (R11 file = copy of R10 file, zero tree contact) asserted
single-source — no cmp transcript in allow. Behavioral stability
corroborates: smoke byte-identical both rounds (e05 "test" 10B),
both-refused 81558 stable, carried ZA still oracle-ok. Pin UPHELD;
bit-copy provenance note carried (see T4 experiment F1).

DUT=M36: port_cli.frozen 8fcc95b8... (NEW vs R10 6f40761e, expected).
Tree record matches M36 close EXACT: dec 1879 lines/68842B u6x-final
+ M23 line; DECISIONS md5 moved 9e6d549d->499f8faa (M36 T1-T6 in);
dec mtime 12:58:56 post-M36; cli 07:11:17 unchanged both rounds. Enc
mtime moved 11:05->12:10 = M34-u30 -> M35-u32 between freezes, EXPECTED
(R10 froze M34 close, R11 M36 close); enc-side immaterial to dec-only
campaign per R8/R9/R10 precedent, both docs state. No sha->tree build
transcript in allow (single-source record) — but outcome
authenticates DUT: wrong binary (R10 re-run) reproduces 884, not 415;
47/47+422+8/8 split matches u6x-LIVE discriminant prediction exactly.
DUT=M36 UPHELD (record + behavioral legs).

0-new-rows gate methodology SOUND: 3 independent legs (aggregate key-
diff + added_r11 empty-guarded + closure R11-only=0) all report 0.
R10's mixed int/str valid-key hazard handled (redrive_preview
rewritten valid-aware per FLUSH1; aggregate printed all sections,
no TypeError noted). Same denominators both rounds (107520 muts +
2240 valids = 109760 pairs).

SIB-DIVERSITY fence RESPECTED-as-retired: zero valid-row mismatches
-> fence RETIRES per its own rule; frozen table never touched (no
post-hoc re-flagging); middle-band sibs==3 fix moot. PROCESS FLAG
(non-blocking for P0-CLOSED): the broader pre-R11 gate (fence freeze
+ T4 + T5-FROZEN + q1-gate review + pre-gates + sanitizer-M36 BEFORE
results land, R28 items 2-5 + #41 next-round-1) has ZERO completion
evidence in allow — R11 results landed first. SIB retire unaffected
(zero-mismatch outcome needs no table), but TRIPLE-ARM inventory, T4
pins, q1-gate review, T5-FROZEN are now POST-hoc: grade future legs
confirmatory, not predictive. M31-class tuning risk warning STANDS
for all post-R11 fence/gate work.

T2 verdict: UPHELD. Comparability verified by bytes + behavior, not
assumed. One process flag: pre-R11 gate unrun at R11 time.

## T3 — 47/47 + 8/8 + 2240/2240 + sanity (UPHELD, first-hand all)

47/47: closure_r11.log L2 `was-DEC_ZERO_ASYM/DEC_VALID/now-both-ok-
equal: 47` — first-hand redrive of byte-identical R10 vectors vs
frozen R11 pair. Second leg: preview_r11.log 47 VALID->agree (pre-
campaign). Third leg: campaign 0 valid-row findings (aggregate L4).
Split 26 e00 + 21 B1-side matches u6x-LIVE discriminant prediction.
MEASURED 3 ways. UPHELD.

8/8: rev8_r11.log 8/8 CLOSED-both-refused, mutants regenerated from
pools + stable seeds (zero R9 contact). All 8 keys RE-VERIFIED HERE
vs FUZZDEC-R10 exact key list: 00/s01-n100/m13/swap2, 01/s02-n65/m31/
swap2, 02/s04-n63/m31/swap2, 03/s07-n100/m39/byte1, 03/s07-n128-
period/m13/swap2, 04/s09-n64/m31/swap2, 05/s11-n256/m38/bit3,
07/s15-n64/m38/bit3 — 8/8 MATCH incl ops. Campaign files 0 REV rows
(aggregate REVERSE_ASYM 0/0). Third-leg history R9-open -> R10-closed
-> R11-held coherent. MEASURED first-hand. UPHELD.

2240/2240: campaign.log TOTAL 107520 muts + sanity 109760 => 2240
valid checks; valid rows with findings 0. 2240/2240 agree DERIVED
first-hand from campaign + aggregate, not cited. UPHELD.

Sanity 109760: per-shard ok-sum 3468+3465+3530+3424+3467+3463+3558+
3412 = 27787 EXACT; ref-sum 10197+10200+10143+10235+10192+10223+
10115+10253 = 81558 EXACT (both re-added here). 27787+81558+415 =
109760 EXACT. Shard rows 8x280=2240, muts 8x13440=107520 EXACT.
Host-contention slowdown (1799.1s vs R10 627.8s, pair logs show early-
pair ~6x) is scheduling-only: byte-counts exact, zero NONDET over
415 rechecks. No inflation. UPHELD.

T3 verdict: UPHELD. Every count measured first-hand, re-arithmetic
verified here.

## T4 — M36-T5 <-> R11 independence (TWO LEGS, not one twice)

M36 T5 (DECISIONS MERGE-M36, read direct): transient probe
(redrive.c + port sources, cap 70000, rm after, ZERO files kept) —
47/47 ACCEPT + REV-8 8/8 + o79 6/6 + MUT-SPOT 43/43. Record-only,
single-source (weakest-UNPROVEN per audit-R27 T4, T5-FROZEN owed).

R11 independence: different execution path (frozen CLI binaries +
full decfuzz campaign over all pools, not T5's spot redrive.c);
109,760 pairs vs T5's ~100; ADDS 422-mut triage + 0-new-rows gate +
carried-415 byte-stability + seed-regenerated REV-8 — none measured
by T5. Shared target set (added_r10.log) is NOT circular: R11 re-
derives removed-469 from its OWN campaign findings and checks
equality vs R10-added BOTH directions (drain log). Corrupt R10
record cannot fake R11's 0-new-rows gate or carried-stability.

Direction of support: R11 corroborates T5 (47/47 + 8/8 reproduced
independently). T5 no longer load-bearing alone -> T5-FROZEN
DOWNGRADED load-bearing -> hygiene (transient-record closure, still
owed, correctly non-urgent). o79 6/6 + MUT-SPOT 43/43 remain T5-only
(record-only, uncorroborated — carried caveat, unchanged).

T4 verdict: TWO LEGS. R11 is the stronger leg; P0-CLOSED does not
rest on T5's transient record.

## T5 — ONE refutation experiment: PAIR-PROVENANCE-REPLAY

TARGET (weakest load-bearing sub-claim): frozen-pair provenance.
Everything first-hand EXCEPT binary identity: DUT sha 8fcc95b8 <->
M36-tree correspondence (no build transcript in allow) + oracle
bit-copy R10->R11 (no cmp transcript). Behavior corroborates both
(T2), but provenance is single-source record — the one leg a
skeptic re-opens.

PROCEDURE (2 builds + ~900 redrives, zero new pools):
1. `cmp round10/bin/oracle_probe.frozen round11/bin/oracle_probe.
   frozen` (bit-copy proof) + sha256 both vs 5bd4fef5 pin.
2. Fresh `make -B port_cli` from M36 tree in scratch dir; `cmp` vs
   round11/bin/port_cli.frozen (reproducible-build proof; if build-id
   embeds, fall back to step 3 behavior-equivalence).
3. Re-redrive closure set (469 vectors) + REV-8 (8) + carried spot
   (10 char_r11 smallest + all R10-lineage R10R1/R10R2/R10R3) vs the
   FRESH pair; expect 469 both-ok-equal + 8 both-refused + 10 ZA +
   3 lineage-equal, byte-identical verdicts to record.
FALSIFIERS: F1 cmp/sha mismatch on oracle (pin REFUTED -> R10<->R11
delta re-opens as oracle-delta); F2 verdict flip on fresh DUT
(DUT-identity REFUTED -> P0-CLOSED re-opens); F3 fresh-build cmp
fail WITH verdict-identical (build non-reproducible, behavior holds
-> provenance hygiene note, no verdict impact).
PASS = cmp silent + sha match + all verdicts identical. OWNER:
fuzzdec lane pre-R12 (correctly non-urgent; behavioral legs already
strong). Cost: builds + redrives only.

## FINAL VERDICTS

- P0-CLOSED: UPHELD. Drain closes to the row (T1), comparability
  behaviorally verified (T2), all counts first-hand (T3), R11
  independent of T5 (T4). Zero crashes/nondet/DIFF/REV throughout.
- Per-leg: drain UPHELD / comparability UPHELD / counts UPHELD /
  independence TWO-LEGS / SIB-fence RETIRED-respected.
- REFRESH28 3+1+1 challenge (weakest-1): weakest = publish-R2 drift
  spot-basis (audit-R27 T2: 4/4 + flags only; 8 unspot-checked +
  header/Makefile legs rest on publish-lane directs). Challenge
  HELD-as-graded: correctly labeled spot-basis, no upgrade owed, no
  overclaim found. NOTE: R28's "R11 UNRUN / P0 HOLDS-merged" is now
  STALE — superseded by R11's run. R29 must upgrade P0 -> CLOSED-
  verified; VERIFYING conditional moot (R11 ran to completion).
- Gaps carried (non-blocking): 62880B TRUE-vector absent; B1 hi-leg
  untouched; keyed n-small + overfit watch; tag11-FAIL ZERO traversal;
  armed-B1 post-fix traversal unmeasured; pre-gates Pass0/R16/L0[6]
  UNRUN; sanitizer-M36 ASAP (breach STANDS); T5-FROZEN now hygiene;
  T5 o79/MUT-SPOT still record-only; pre-R11 gate items now POST-hoc
  confirmatory (process flag T2); R5-direct still absent; L0-COMP
  v2 addendum owed. ZA-415 remainder = lane-owned P1, byte-stable.
- Score: UPHELD P0-CLOSED + 4/4 legs; FLAGGED 1 process (pre-R11 gate
  unrun); DOWNGRADED T5-FROZEN load-bearing->hygiene; NEW experiment
  PAIR-PROVENANCE-REPLAY (F1 pin / F2 DUT / F3 reproducibility).
No fabrication signal anywhere in the R11 chain.

STATUS: FINAL (all tasks; all allow-list reads done).




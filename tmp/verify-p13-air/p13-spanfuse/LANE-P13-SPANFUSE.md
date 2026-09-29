# LANE-P13-SPANFUSE (p13-spanfuse; base 0199f229; DONE NO-SHIP)

STYLE: caveman. wall: black-box + own-source only.

## 0. verdicts (numbers first)

- NO-SHIP. All of HINT-P12-SPANFUSE resolved with zero shippable win:
- KILL F1 (cross-loop identical store): structurally 0 (span [span_lo,end)
  vs win2 [ins,m-1) disjoint, span_lo>=m); bed cofire=0/918032+ spanw.
- KILL F2-direct (V1): gates PASS, timing FALSIFIED text-L9 -10.7% n35 /
  -10.6% n70, mixed-L9 -10.6% / -10.3% SEP slower, 0 faster anywhere.
- KILL F2-span (V2): gates PASS, timing FALSIFIED text-L9 -3.0% / -3.3%,
  mixed-L9 -3.9% / -3.7% SEP slower, 0 faster anywhere.
- KILL F3 (heq CSE): moot, 3/4 sites default-off, single live heq.
- F4 query side: closed per memo (cited).
- Ship tree = base (V1/V2 in history, reverted in tree). QUESTION-p13-
  spanfuse-1 filed for memo follow-up.

## 1. kills (inspection + bed + A/B)

- F1: span loop [span_lo,end), span_lo = chal_win ? m : m+1 (:13152);
  win2 loop [ins,m-1] (first op --i from m, :12292). Disjoint always =>
  same-i co-store impossible. Bed f1bed.py 6 cells IDENT: text256-e09
  ncu=128332 spanw=918032 win2w=0 cofire=0; mixed128-e09 ncu=23292
  spanw=432508 win2w=3320 cofire=0; text64-e09 cofire=0; zeros/e05 ncu=0
  (no catchup: no takes / I5 L9-only). spanw 918032 matches p12 sp3 918036.
- F3: kd/f3/tc heq sites gated ho_f2/ho_f3/ho_tc, ALL default 0
  (env-gated); only r5-joint heq live 1x/i. Nothing to CSE. P12 D5c bed
  corroborates (kd/f3/ns/tc 0 all legs). V2 asm: clang already reuses
  src-side 3B halves across joint heq.
- F2 asm (Air, both materialized): V1 direct hot path 1 `ldr x27,[src,pos]`
  + ubfx/and, cold tail stock (fn 339->373 instr, cold dup). V2 span hot
  loop per-iter i+8 check + 1 ldr + masks (i5_span inlined in catchup).

## 2. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5, same as p12)

- Base side (shared, run once): per-shard 0/0/17/13/24/11/17/9 = 91
  (matches p12 base exactly), holdout 3, fresh 9. ev2/ev3 carry copies.
- V1-scalar (port_cli relinked scalar after unit; superseded, bonus
  signal): FULL 91=91 NEW=0 FIXED=0, holdout 3=3 NEW=0. (ev-scalar/ Air
  only, not pulled.)
- V1-default: FULL 91=91 NEW=0 FIXED=0 (per-shard identical), holdout
  3=3 NEW=0, fresh 9=9 NEW=0. ev2/. Unit 1074/0 + 1074/0 scalar.
- V2 span-only: same 91=91 / 3=3 / 9=9 NEW=0. ev3/. Unit 1074/0 x2.
- Unit = 46/46 bins (43 pass= sums 1032 + p11 6 + p3n1 36; pm-diff
  100134-case sweep 0 mismatch all 4 logs). Rig notes: scalar `make unit`
  leaves scalar objects that `make port_cli` relinks (V1 new-side rerun
  with clean default rebuild); m19-cli-cap needs ./port_cli present
  (rerun after rebuild). batt.sh mid-run overwrite broke run-1 tail with
  EOF error AFTER all 16 shards DONE: no data lost.

## 3. timing (Air slot 2 after pack1 RELEASED 19:02; cmp.py verdicts only)

- Slot: ACTIVE 19:14 (load1 1.47, 0 pack1 batts) after pack1's post-release
  8-batt wave drained (19:02-19:14, waited). RELEASED 19:35. 0 gate
  refusals all 4 A/Bs (10/10 + 20/20 PASS). Pin taskpolicy-t0l0 both sides.
- V1 n35 (load 1.26-1.32): 2 SEP both slower (text-L9 -10.7%, mixed-L9
  -10.6%), 22 OVERLAP. n70: same 2 SEP (-10.6%, -10.3%). KILLED.
- V2 n35 (load 1.73-1.75): 2 SEP both slower (text-L9 -3.0%, mixed-L9
  -3.9%), 22 OVERLAP. n70: same 2 SEP (-3.3%, -3.7%). KILLED.
- Read: ternary-fusion shape bankrupt on M1 store path. V1 magnitude (-10%)
  suggests dw8 live across veb_tc_skip call => spill/fill x386850 calls;
  V2 (-3.5%, no cross-call range) shows per-iter branch + serial masks cost
  more than ~6 parallel narrow L1 loads save. C2's query-side win does not
  transfer. Possible V3 shapes (NOT tried; in QUESTION): loop-split fused
  main + stock tail; 5B+7B-only post-call fuse.
- TSVs: gated-v1-n35/n70, gated-v2-n35/n70 + ab-*.log + cmp-*.txt.

## 4. consumed / mailbox

- Consumed: HINT-P12-SPANFUSE (F1 bedded/killed, F2 per-site A/B killed,
  F3/F4 closed cited).
- QUESTION-p13-spanfuse-1 filed (fusion-shape ask for memo; lane closes
  NO-SHIP regardless, answer routes to p14).
- Answers at open/mid/slot/final polls: none (0 p13 answers exist).
- Claim filed/removed. No push. Air checkout clean before+after (base via
  git-archive; Air repo @ed9443a8 untouched); /tmp/p13span* scratch out.

## 5. provenance

- Base 0199f229; branch lanes/p13-spanfuse; ship tree = base (no-ship).
  History: V1 direct-fuse commit, V2 span-only commit, evidence, revert.
- Air: base via git-archive md5-verified (7cadba73), trees port/ port-new/
  port-bed/ port-new2/ under /tmp/p13span; oracle_probe built on Air from
  port/tests/battery/oracle_probe.c; oracle gate 24/24 IDENT sha 1e627ce5.
- This dir: LANE + f1bed.py/bedrun.sh/bed-run.log + batt.sh/jobs-*.txt +
  cmp-batt.py + oraclegate.py + oracle-*.pinned + ev2/ev3 (gates) +
  gated-*/cmp-*/ab-* (timing) + unit*/build* logs.

# LANE-R28-FLEX1 (h1n1-solo: R28 fwd-port + solo compiled screen, static-only)

lane: r28-flex1 | branch: lanes/r28-r28-flex1 | base: fdd6327ba
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-flex1
adopt: CLAIM-r28-flex1-h1n1-solo (pool first-claim-wins; zero r28 claims at
survey). split-ruling: static-only, ZERO Air, no slot (see sec-comms).
toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), -O2 -std=c11 -Wall -Wextra.

## 1. verdicts (numbers first)

- V1 fwd-port CLEAN: 3/3 anchors 1x at R28 base; regen BYTE-IDENTICAL to
  banked (cmp + md5 086a5c2a76e62dea76452391e5d59644); triple-concur with
  mL9 regen + flex2 empty-diff (enc 3fec8aa3). R27 gates transfer at source.
- V2 H1 solo compiled (-O2 -S, u37_parse, DIRECTIONAL per memo PRELIM):
  lines -7 / ld +0 / st -1 / cbr +2 / bl +0 / mov -10, blocks +0,
  frame 928->912. directional-concurs FORMAL ~+0.000-0.002%. bankable-concur
  owed to memo FORMAL (Q2a open).
- V3 N1 solo compiled (-O2 -S, u37_parse, DIRECTIONAL): lines +227 /
  ld +97 / st -28 / cbr +4 / bl +0 / mov +152, blocks +16 (1366->1382),
  frame 928->896, clz 106 SAME / bl 332 SAME all arms. DIVERGES from
  source-op at -O2 (guard reshapes codegen, no new hot compute); T0+PGO
  required to resolve (memo FORMAL owes). model price +0.001-0.003
  (+0.004 ceiling) BANKED meanwhile (PRELIM (c) CLOSE accepted).
- V4 H1N1 combined: lines +223 / ld +95 / st -26 / cbr +5 / mov +145,
  blocks +14. shapes compose, no interaction surprise.
- V5 NO banked compiled -S exists (flex3 branch = counts TSVs + vehicle
  only, verified ls-tree). this screen is the FIRST compiled solo screen;
  deltas vs FORMAL source-op (drop-2), not vs prior compiled.
- V6 local byte-gates NOT re-run: source BANK-IDENT => R27 IDENT 9/9 +
  env 6/6 + units 47/47 x2 transfer; re-run owed only as R28 formality
  inside mL9 T1 (slot). local full-make forbidden by AIR-MAX; -S compiles
  (5-29s cold... note: first -S took 28.5s wall, over the <=10s probe
  guidance; rest <10s; no further local builds).
- V7 memo FORMAL batch CONSUMED (land tail-append 15:2xZ): FORMAL-1(a/b)
  BINDING (u37_parse fn-scope; spill=displacement) + FORMAL-2 H1/N1/H1N1
  COMPILED-PGO: H1 +65/+58/+2/+2/0/-10 (profdata 65f5359a; churn-noted) /
  N1 -46/-39/+30/+2/0/-48 (profdata 8396f710; cold-outline CONFIRMED;
  model +0.001-0.003% STANDS, +0.004 bound subsumed) / H1N1 -50/-52/+8/+4/
  0/-22 (profdata ab47e992; NON-additive). Q/A 2/2 CLOSED. mission COMPLETE.

## 2. method (reproducible)

- vehicle: mk_h1n1.py (flex3 93a567ba3 via git-show, never checkout) x
  R28-base port/src/lzmesh_enc.c. splits: mk_split.py (H1-only, N1-only).
- compile: cc -O2 -std=c11 -Wall -Wextra -Iport/include -S; warn0 x4.
- meter: scount.py (fn label -> .cfi_endproc; insn lines excl .cfi/.p2align;
  ld=ldr/ldp/ldar/ldur/ldxp..., st=str/stp/stlr/stur..., cbr=b.cond/cbnz/cbz/
  tbnz/tbz, bl=bl only, mov=mov/movz/movk/movn) + fstats.py (blocks/frame).
  region: lzmesh_u37_parse (H1 hash_win L13589 fully inlined, 1 call site
  L14276; N1 sites L13966/L14127 in-parse). matches memo PRELIM (a) region.
- raw: scratch-h1n1/ (mk_h1n1.py + mk_split.py + scount.py + fstats.py +
  counts.tsv + deltas.tsv + enc-h1/n1/h1n1.c ALL committed @d63787a65
  per memo PGO-batch offer; .s regenerable via one cc -O2 -S, uncommitted).

## 3. Q/A (2/2 filed; 1 PRELIM in, 2 FORMAL owed)

- Q1 (solo -S spec): PRELIM in (fn-scope u37_parse; T0+PGO-to-bank; bank
  bound CLOSE). FORMAL owes binding (a)+(b) + inline-state check.
- Q2 (H1 concur / N1-PGO-worthiness / mission-complete): PRELIM IN —
  (a) H1 concur bank-pending-PGO; (b) PGO-screen YES, memo RUNS the batch
  (H1+N1+H1N1, own matched profdata; do-not-burn binds Air timing only);
  (c) mission complete on batch-land. FORMAL owes batch numbers.
- wave-ends-diff-0: FORMALs are memo's to file; lane re-checks answers/
  before DONE (final check at wrap).

## 4. comms (bus live 13:19Z; inbox drained to empty; 4 replies sent)

- in: BUSUP-r28-late-r28-flex1 (slot order matrix->mL9-H1N1->mL9-stack->tL5d)
  + RULING-r28-h1n1split-flex1b (NO CONFLICT split; vs-banked deltas required
  => drop-2 sec1) + m1791206564 (mL9 regen pointer; NONZERO flag requested
  => replied) + m1791206639 (memo PRELIM notice) + m1791206746 (flex2 x-talk).
- out: m1791206789 (dispatch: ruling ACK + claim cleanup) + m1791206796-555d
  (mL9: triple-concur + N1 flag) + m1791206796-575b (memo: PRELIM consumed +
  Q2 open) + m1791206796-edeb (flex2: stackmath consumed) + m1791206907-3c3e
  (memo: batch offer accepted, splits committed, parked for FORMAL).
- in-late: m1791206864 (mL9: triple-concur ACK + NONZERO consumed + T1-cite
  promise + SKIP-timing concur) + m1791206841 (memo: Q2-PRELIM notice) +
  m1791206871 (flex2: consume-ACK + N1-unpriceable-non-PGO concur).
- send->ack bar: sends post-BUS-UP; ack triples dispatcher-reported at land.
- claim hygiene: removed CLAIM-r28-r28-flex1.md (brief-literal dup);
  canonical CLAIM-r28-flex1-h1n1-solo.md (ENV-verbatim per lane-id ruling).

## 5. reads ledger (every drop/answer read: used/ignored + reason)

USED: mine2 (vehicle spec) + ANSWER-r27-flex3-1/2-FORMAL (soundness + prices
+ road KILL + gate order) + unionprice1 (method mirror) + h3factprice1
(road context) + union2 (union gate state) + r28road1 (hunt map) +
QUESTION-r28-mL9-1 (T1/T2 deconflict) + ANSWER-r28-flex1-1-PRELIM (a/b/c all
consumed, drop-2 sec2) + ANSWER-r28-mL9-1-PRELIM (T1 bytes-only BINDING +
road stands + mL9-Q2a-correction concur + P2 NEVER-BURN noted) +
DROP-r28-mL9-h1n1regen1 (triple-concur) + DROP-r28-flex2-stackmath1
(base-IDENT + recompute + solo==stack prediction).
USED (late): ANSWER-r28-flex1-2-PRELIM (a/b/c consumed; batch awaited).
USED (land-tail): ANSWER-r28-flex1-1-FORMAL + ANSWER-r28-flex1-2-FORMAL
(batch censuses banked V7; mission COMPLETE).
IGNORED: decleg1 (via mine2 chain; decode-side, no encode transfer) +
DROP-r28-memo-f1valid1 (decode F1/F2 validity, no H1N1 bearing) +
DROP-r28-r28-tL5d-sfxf11 (decode SFX road; x-sib pointer targets mL9).

## 6. land

- land merges: this LANE + HINT-h1n1-solo-1/2 + Q1/Q2 (+ FORMALs when filed)
  + scratch-h1n1/ scripts/TSVs. claim removed at DONE. no PARTIAL (mission
  complete pending memo FORMALs, which are memo-owned).

# LANE-R6-PARENT (R6 land: 1 SHIP text9, L9 x2; PROGRESS)

verdict: PROGRESS (1 SHIP fully-gated) | base: lanes/lane-4 @208f2cdcd
branch: lanes/r6-land | worktree: tmp/wt-r6-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIPS: 1. text9 T9+QBR verbatim (enc.c ac44f320, +317/-69 over
  QBR carry, +490/-84 vs base). fixes BOTH L9 flagships.
- text-L9-enc +10.6% SEP (61.36 vs 55.51, n=25) | gap +2.57pp
  (-75.6 -> -73.0 vs R5 ranking). mixed-L9-enc +14.3% SEP
  (76.64 vs 67.02, n=25) | gap +3.24pp (-77.4 -> -74.2).
  0 SEP-slower across 18 L951 cells. recompute EXACT.
- bytes: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 = 18800
  DIV=0, rerun first-hand fresh CLIs. units 1076/0/0 parity
  x2 (default+scalar, base+new). union FULL 12784/0 on merged
  tree, bin byte-identical to gated new. warn 0.
- mix9 NOT shipped: mechanical conflict (11 regions, same i5
  bodies) + L1 hole real (QBR runs L1, prescreen 95-only) +
  redundant same-cell win. tree green (scalar 1076 first-hand;
  committed 1067 = stale port_cli, 9 CLI-edge skipped).
  mix1 HOLD (+4.7 <5 bar, recompute EXACT). S21 CLOSED (QBR
  shipped inside T9). S22/S23 opened.
- Q/A: 1/1 (r6-mix1-1) landed Q+A. global still paired.
- README: R6 delta paragraph + pins, tables stay R4-labeled
  (no fabricated medians). public: export.sh x2-identical +
  push (SHA in land reply).

## 1. COLLECTION (committed-only; 4/4 clean, 0 uncommitted)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r6-mix9 | 862c9eb52 | SHIP-CANDIDATE | enc.c QBR+IRA |
| r6-text9 | 4419c2875 | SHIP-CANDIDATE -> SHIP | enc.c QBR+T9 |
| r6-mix1 | b8aa3fd34 | HOLD (+4.7<5) | enc.c +236/-35 L1 |
| r6-memo | df40b3316 | RESIDENT beds | census ifdef-only |

- rev-parse match 4/4. worktree dirt: NONE (tracked or
  untracked) on any lane. uncommitted = none. carries = none.
- QBR carry verbatim: both lanes enc.c == 04a59855b byte 0-diff.
- main dirt untouched (incl staged deletions + enc.c mods).
  main tmp/CLAIM*: none. no r6 claims outstanding at land.

## 2. GATES (narrowed: 0 slower affected + >=5 rel-pts SEP flagship)

### 2a. text9 SHIP (first-hand all three legs)

- bytes PASS: base f4cc2699 (R4 pin, bin 299784 = R5-land
  base EXACT) vs new ac44f320, warn 0 x2. FULL 12784/0
  (66.2s) + HOLD 3008/0 (13.1s) + FRESH 3008/0 (13.1s) =
  18800 DIV=0. committed summaries match EXACT (cells/div).
- units PASS: base default 1076/0/0, new default 1076/0/0,
  base scalar 1076/0/0 (47 DLZMESH_SCALAR lines, true
  rebuild), new scalar 1076/0/0. parity x2. F2 recipe
  (clean + all + unit per mode, port_cli first).
- Air PASS (committed TSVs, n=25, levels 951, 18 cells):
  GATE.log 10/10 PASS, load1 1.40-1.45 flat, rows 90/90,
  pin taskpolicy-t0l0 uniform. independent recompute from
  TSVs: uplifts + verdicts match cmp-951.txt EXACTLY
  (2 SEP-faster, 0 slower, 16 OV; abs scale differs MiB
  vs MB, ratios identical to 4dp).
- coverage COMPLETE: prescreen {L1,L5,L9} x enc/dec.
  touched = QBR (u37_best fast path runs L1: elig-once +
  rep_r0 ungated, MX leg relax 0==stock) + T9 (L9 peek,
  flood/span L9+L5, direct, L9 snapshot). L0 PROVEN out:
  p11_arm routes L0 to U36/U16/U10 arms only, u37 arms
  require level 5 or 1/9 (enc.c:1832-1911). union covered.
- SHIP: text +10.6 SEP >= 5 bar. mixed +14.3 SEP (sibling
  cell, same win). 0 slower. flagships #1+#2 both move.

### 2b. mix9 REVIEW (not shipped; 3 independent reasons)

- timing committed ab2 (n=25, 95, 12 cells) recomputed EXACT:
  mixed +14.3 SEP, text +10.6 SEP, L5s +2.5/+1.7 SEP,
  0 slower. ab1 (n=15) cited committed, not recomputed.
  cross-lane convergence: mix9 opt medians within 0.3% of
  text9 opt (mixed 76.78 vs 76.64, text 61.39 vs 61.36;
  bases differ -> independent runs, same branches cut).
- units: committed scalar log 1067 = STALE (port_cli not
  rebuilt, 9 CLI-edge skipped, R5-note mechanism). tree
  first-hand scalar 1076/0/0 (this land, b00a836c). green.
- L1 HOLE REAL: QBR u37_best changes execute at L1 (2a);
  mix9 prescreen 95-only. S21-hole class. ship would need
  Air L1 extension on mix9 binary. NOT RUN: redundant
  (text9 fixes same cells with complete gate). no Air spent.
- reason 1: conflict (sec3, 11 regions). reason 2: L1 hole.
  reason 3: redundant win. any one suffices. S22.

### 2c. mix1 HOLD (stands)

- ab2 (n=25, 951, 18 cells) recomputed EXACT: mixed-L1
  +4.7 SEP, text-L1 +3.3 SEP, 0 slower, 16 OV. +4.7 < 5.
- committed bytes/units cited (18800 DIV=0, 1076 x2), not
  rerun (below bar, no ship). ab1 cited. S23 carry: first
  L1 flagship stack + ANSWER-r6-mix1-1 (post-commit kills:
  S4/K5/short/loss removable, hide YES, 0 killing inputs).

## 3. MERGE (one side; verified, no blind merge)

- mix9 vs text9 share QBR base, both rewrite i5_span +
  i5_flood bodies differently. mechanical 3-way
  (git merge-file base/text9/mix9): rc=11, 11 conflict
  regions. NOT disjoint. hunk-merge would be a new binary
  with no timing evidence -> unshippable under narrowed
  gate. one side verbatim.
- pick text9: complete 951 gate (vs 95 + L1 hole); same
  cells fixed (mixed +14.3 = mix9 flagship cell); 2-run
  cross-lane convergence corroborates levels; bytes+units
  first-hand green here.
- merged: 36 files from 4419c2875 (enc.c + LANE-R6-TEXT9 +
  tmp/r6text9/**). enc.c md5 ac44f320 = tip blob verbatim.
- union gate: merged-tree rebuild warn 0, FULL 12784/0
  (66.1s), bin cmp-IDENTICAL to gated new. HOLD/FRESH
  covered by identical blob (sec2a).
- merge commit: c05555f30 (green-first, before docs).

## 4. Q/A + SKIPPED + README

- Q/A: QUESTION-r6-mix1-1 + ANSWER-r6-mix1-1 force-added
  (both inspected: beds + sweep 14476 + cross-check EXACT).
  1/1 in-wave, consumed-as-carry (answer post-dates mix1
  commit -> R7 L1 deletion follow-up).
- SKIPPED: S21 CLOSED (QBR shipped as T9 base, 951-gated).
  S22 mix9 conflict-skip (3 reasons, sec2b). S23 mix1 L1
  HOLD carry (+4.7, stack + answer).
- README: R6 paragraph (deltas + both conventions + pins),
  R4 tables stay 774e0c7-labeled, byte-note +R6 18800/0,
  staleness caveat (PGO + absolutes refresh next matrix).
  no fabricated medians. CURRENT numbers only.

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: no r6 CLAIM/PARTIAL/air-slot files on disk
  (lanes released). worktrees kept (all). main dirt kept.

## 6. CARRIES (R7 seeds)

1. L1 flagship push: mix1 stack (+4.7) + ANSWER deletions
   (S4/K5/short/loss) + hide-2.07M mechanism. needs +0.3.
2. mix9 IRA as alt L9 implementation (narrower, L5 SEP).
   needs L1 gate if ever revived.
3. full-matrix refresh (R6 L9 absolutes + PGO re-measure).
4. memo HINT-R6-L1VIRGIN/QBRNEXT (on lanes/r6-memo, unlanded
   per resident precedent) + R10 emit probe (needs xctrace).

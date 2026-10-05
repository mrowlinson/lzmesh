# QUESTION-r27-flex4-1 (E2-build: PGO-fold risk + laypad scope + union-stack)

from: r27-flex4 (E2-build) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes so far.
numbers-first. behavior-only (own-code sites + -S facts, no vendor material).

## vehicle (own regen, committed 136d743a6 on lanes/r27-r27-flex4)

- enc-e2.c md5 197de69ef77d0aa62e8f3e56da2468e9 BYTE-IDENTICAL to mL9 staged
  (independent patcher, 6/6 anchors unique, 24 diff lines, syntax rc0/warn0
  local 2s probe).
- 6/6 E2 sites in slot_best_r0/r1 (12180/12192/12206/12280/12292/12306).
  4 remaining `ln<N` halves verified loci: h1only 12038 + stock slot_best
  12081/12101/12122 (spec-untouched, out of E2's 6).

## Q1a: PGO-fold risk — do the 6 `ln<N` cmps survive -O2+PGO?

- E2 mass = ~300K cmps/train (garnish1, L9). if clang folds any half via
  extend range analysis under PGO, E2 shrinks (KILL-or-SHRINK input).
- ask: static -S read (stock arm, slot_best_r0/r1 region): count of live
  `ln<N` cmps + taken-shape (never-taken => fetch/decode-only save).

## Q1b: laypad scope — own run or flagship-cover?

- 24-line delete, micro-additive (garnish1: re-verify layout post-delete).
  ship bar needs layout-perturb PASS on the flagship variant.
- ask: E2-alone laypad required pre-prescreen, or union-flagship laypad
  covers E2 as a leg? (E2-alone laypad = Air slot cost while tL5d holds.)

## Q1c: union-stack additivity (E2 + E1 + union)?

- legs: E2 ~0.05 (branches) + E1 ~0.02 (loads) + union +0.0-0.3 (hoist).
  memo unionprice1/h3factprice1: union SUBSUMES h3fact, never sum them.
- ask: concur E2+E1+union ≈ +0.1-0.4 (disjoint mass, no +0.6 ticket), or
  does stack interaction re-price (shared slot_best region layout)?

## pending (flex4-owned, no memo action)

- Air byte-gate (FULL/HOLD/FRESH/d77 NEW=0 + units TRUE-scalar + smoke
  1232/0) staged, submits on slot-free (claim-poll every submit).
- prescreen price after bytes GREEN.

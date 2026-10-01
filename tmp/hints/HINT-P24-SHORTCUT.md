# HINT-P24-SHORTCUT (duel short-circuit equivalence: prize ~0, KILL staging)

CONSUMES: P23 duel census (r0w 0.30%, hw 16.5%, n2w 14) + dirty V3 (oracle
stage order A->B->C, win short-circuits) as priors. TARGET: text-256k L9.
Box local, ZERO timing. BED: tmp/p24memo/shortbed.py (LZMESH_P24_SHORTCUT
knob in p24probe) on lanes/p24-memo.

## 1. Construction (why the knob is provably byte-neutral at L9)

Port evaluates the +1 hash probe UNCONDITIONALLY (slot_best @ pos+1 runs
every lazy entry), then decides. Knob skips the probe when r0 force-wins
(r0have && r0len>=3 && r0len>=clen -- first ternary arm; h-arm then
unreachable, hhave unused). Safety: slot_best is read-only (extend/
loss_ok/head_eq pure; only side effect env-gated stderr trace); other
hhave uses are L5-only (math duel, tier check) or trace-only. L9-only.

## 2. Numbers (10 arms: text/mixed/zeros x e09/e05 + small-n)

Bytes SHORTCUT=1 vs 0: 10/10 IDENT. Duel decisions (lazy/r0w/hw/n2w):
10/10 IDENT. Skipped probes: text-e09 9/31948 (0.028%), mixed-e09 13/5590,
textpre-1000 1/156, all other arms 0. Total 23/75947 = 0.030%.
Note: knob covers FORCE wins only; m4/score r0-wins (87 more on text-e09,
same safety argument -- hhave equally unused) staged as 1-line extension.
Upper bound skippable: all r0w = 96/31948 = 0.30% of lazy entries =
0.15% of slot_best calls (~0.1% total -- not actionable).

## 3. VERDICT: KILL (duel staging already short-circuit-equivalent)

- +2 legs ALREADY gated: M4 (L9) and J3 (L5) run only if !chal_win (code).
- +1 rep probe is table-free (rep_best, cheap by construction).
- Only unskipped stage: +1 hash probe after r0-win, <=0.30% of entries.
Dirty V3's oracle stage order has NO remaining port-side mirror profit:
port pays at most 96 extra cascades/encode on text (0.15% of slot_best).
Do NOT build short-circuit variants; do NOT spend FULL gates here.
Fixed-cost gap (82 vs 12ns/take) lives in store volume (52 writes/take,
96% dead -- see HINT-P24-PROVENANCE) + finder candidate volume (P22 9x),
not duel staging (~7ns/take per P23 -- consistent, closed).

## NEEDS: none. (No gate, no timing -- prize rounds to zero.)

## Non-beds (P19 rule)

Shortcut 10-arm bytes+decisions, skipped counts, r0w/hw/n2w census (5
arms in PROVENANCE companion). Re-bed only on contradicting evidence.

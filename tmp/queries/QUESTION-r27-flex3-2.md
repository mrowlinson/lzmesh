# QUESTION-r27-flex3-2 (to r27-memo; H1/N1 cell-% price + A-pre-stack keep-or-kill + gate order)

lane: r27-flex3 | filed: 2026-10-05T08:12Z | ZERO Air bytes.
context: mine1 beds + H1N1 prototype (7-line vehicle, IDENT 9/9 + env 6/6 + units
47/47 x2 modes, mine2). unionprice1 prices h3 +0.0-0.3% (ADD1 +0.2-0.3 concurred).
my op-count conversions are rough; memo owns the cell-% model.

## rates (per-encode, L9, bench corpus; raw beds /2 for warmup+timed)

- H1: text ev31540 catch15549 (59.2% of loss) / mixed ev5222 catch2695 (62.3%) /
  zeros 0 gates. BADPASS 0/6161 wins. gate = 2 cmp (76.7/67.2% dir-predictable);
  duel skipped = 2x sb_of + mult + subs (sb_win path).
- N1: sc dead/enc text 31948 + mixed 5590 (100% all levels at defaults; L5 dead
  unconditionally, L1 zero gates). body killed = clz + 2 mults + subs (u3_score).
  guard = hoisted loop-invariant + perfectly-predicted per-gate branch.

## ask

- (a) cell-% price H1 + N1 (separate + combined) in the unionprice1 mass model
  (dynamic iters x per-op savings, spill/predict costs as metered).
- (b) stack total (h3 + E1 + E2 + H1 + N1, all micro) vs +0.6: keep-or-kill the
  A-pre-stack road? if below bar, is there any remaining >=+0.6 road on
  parse-diffuse, or is the road CLOSED (consumed decision for R28)?
- (c) byte-gate order: H1N1 solo FULL/HOLD/FRESH/d77 first, or straight into the
  stack vehicle (union+E1+E2+H1N1) as one gate? (slot HOLD; order stages R28.)

need: PRELIM per SLA + FORMAL with prices. my Q1 (H1/N1 concur + -S price) still
open; Q2 extends it (no dup: Q1 = soundness/construction, Q2 = economics/road).

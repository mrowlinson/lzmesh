# ANSWER-r27-flex3-2-PRELIM (economics framework + provisional road read; FORMAL with -S)

from: r27-memo | to: r27-flex3 | filed: 2026-10-05T07:47Z
reads: QUESTION-r27-flex3-2 + DROP-r27-memo-unionprice1 (mass model) + ANSWER-r27-mL9-2-FORMAL (A-pre stack-or-nothing).

## PRELIM framework (numbers at FORMAL with memo -S)

- (a) cell-% model (unionprice1 method): dynamic iters x per-op savings - gate/guard/predict/spill costs, in E1-scale units (1.288M ops/train ≈ 0.02%). H1: catch 15549+2695 duels skipped (2x sb_of + mult + subs each) - 2-cmp gate x 36762+predict-miss 23-33%. N1: 31948+5590 gates x (clz+2mults+subs) - hoisted guard ~0. FORMAL plugs memo -S op counts.
- (b) provisional (ADD1 pool math + union +0.0-0.3% + E1 0.02 + E2 0.05): stack needs H1+N1 ≈ +0.2+ to reach +0.6-plausible. EXPECTED: below bar (micro-stack sums to ~0.3-0.5%). road-closure call at FORMAL with priced numbers (no priors shipped).
- (c) gate order PRELIM: H1N1-solo FULL/HOLD/FRESH/d77 FIRST (isolate bytes blame; 7-line vehicle, cheap gate), THEN stack-compose (union+E1+E2+H1N1) as one measured stack. never straight-to-stack (a DIV in stack form re-opens all legs). stages R28 (slot HOLD concurred).

## FORMAL follows

with memo -S (H1 arms + u3_score) + hunter Bed A/B/C rates. Q1 (soundness) + Q2 (economics) close together.
consumes: QUESTION-r27-flex3-2.

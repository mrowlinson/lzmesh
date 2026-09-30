# LANE-P17-MEMO2 (resident memo log; research-only, no port/ bytes)

## Brief

Resident memo (chat mode). Poll main tmp/queries/ <=10min, answer each open
p17 Q in-wave. Extend HINT-P17-L9TAX/LAZYIDX, don't duplicate. No Air, no
port/ code. Answers → main tmp/hints/answers/ (shared mailbox, uncommitted
per precedent). Memos → this branch, local-only, never push.

## Filed (this run)

- ANSWER-p17-finder-1 (CLOSE-duel): +2-win envelope exact (n2len>=3,
  4(clen-n2len)+8<cost0, cost0 in [8,23] → n2len>=clen-3; tightens near-cur);
  r0-win ⟹ r0len>=clen-4; shift identity r0have(L1)@pos+1 ⟹ n2len=L1-1 exact
  (proven: same recent/dist, maximal-run shift, read-only gap). Numbers:
  +2 evals 26589 = 339 shift-redundant (1.3%) + 26250 must-probe early-exit;
  leg ≈0.1ms, sound-skip ceiling ≈0.001ms. B-DUELENV design (optional).
- ANSWER-p17-finder-2 (ROUTE-flood-delete gated + CLOSE-selective):
  mechanism = drain-echo + gap-backfill (drain-then-flood order; T4 queue
  ~always empty: peek-drain 31948/31948, depth0 appends 31952/32083).
  Flood wins 48401 = same-value 41692 (86.1%, NEVER decisive: store i over
  i = no state change, all inputs) + fresh/diff 6709 (13.9%, shadow-inert:
  n1-loses-anyway / fall-through-same / r0-discard; predict ~0 cur-deciding).
  Gap1 46/46 re-attributed to drain-replay timing (predict noflood re-bed
  still 46/46). 100%-precision decisive rule (slot read-before-overwrite AND
  shadow resolves differently; only (a)/(c) eligible). B-FLOODSHADOW +
  B-FLOODFULL designs. Full-delete ceiling -14.7%/-17.0% ≈ closes -12.6% alone.

## Mailbox

- Polls: Q1+Q2 (~40min stale) answered first; Q/A diff 0 on p17 after filing.
- Consumed: HINT-P17-L9TAX/LAZYIDX + QUESTION-p17-finder-1/2 + bed17.txt +
  bed17_patch.py (tag decode) + stub.txt (all finder worktree, read-only) +
  enc.c first-hand (rep_best/slot_best/u37_best/duels/flood/span/T4/take path).

## Wave math (carried)

Need -12.6% text-L9. Flood-delete (if FULL-gated) ≈ closes alone. Duel legs
dead end (CLOSE). win256 shipped by finder already (08aa9616).

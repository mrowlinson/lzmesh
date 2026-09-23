# GAP07B9 — chaos-from-finder predictor: verdict PREDICTOR-ACCURACY 43/64 + 2/12

Style: terse fragments. Model FINDER-SCRATCH-1 (H1-H8) in predictor.py (own disposable code,
NOT Stage-6 port). Apple cross-checks via own dlopen harness (harness.c, no -lcompression).

## Freeze chain (predictions committed BEFORE validation)
- Main deck: PREDICTIONS.md, deck-sha256 3cfee656017fe090b2347b739745702ae5fb1feccc1fdcf96d8a8057deb5bb47, frozen 2026-09-17T04:17:52Z.
- Main validation: logs/validate_0418.log, first Apple contact 2026-09-17T04:17:58Z (after freeze).
- Addendum deck (K/M follow-up): PREDICTIONS-ADDENDUM.md, sha cc021ce83fb5dba211f30a87579bfe177213c64d6449c4fc479b74afbd70011d, frozen 04:21:29Z.
- Addendum validation: logs/validate_0422.log, run 04:21:43Z (after freeze).
- Scoring: logs/score_0425.log (compare.py). MOK 76/76, walk-exact 76/76 (validity gates, not accuracy).

## Model H1-H8 (frozen with deck)
- H1: three last-wins tables, 6B/4B/3B FNV-hash & mask (hash fn PLACEHOLDER).
- H2: hash_bits = min(18, floor(log2(n+1))+5) @E05 (S5.7d).
- H3: insert-at-visited (take interiors + take starts NOT inserted).
- H4 SP1: odd-length take skips insert at end pos.
- H5: new-dist iff L>=9; rep iff L>=2, rep-first.
- H6: lazy (rep/backext(<=7)/len>39 immediate; p+1 margin 4, p+2 margin 8).
- H7: budget 0x4000 doubling cap 0xf3f0; spend lit+lenbytes+1(+5 new); per-literal spend (WRONG, see F3).
- H8: COMP iff matchbytes/raw>0.15 and raw>=22 (crude, no Huffman estimator).

## Score
- Main: CELL-PASS 43/64 (lattice-exact + compraw + takes + MOK all must hold).
  - P periodic 16/16 (takes via tc/lic/dsb; sb0 dists byte-exact: d2/d4/d8/d3/d5).
  - V ctrl (RAW) 8/8. V disc 0/8 (F1+F5). S even 8/8 (token-exact). S odd 0/8 (F2).
  - C 11/16 strict, +2 adjusted (C12/C13 terminator convention F7): fails C06/C07/C15 (F3), C13 (F6), C11 (F5).
- Addendum: 2/12 (K08, M01). Purpose = mechanism curves, not accuracy.
- Combined: 45/76.

## Failure classes (all values = measured)
- F1 INSERT-VISITED-REFUTED (V01/03/05/07, V09/11/13/15, K01/02/06): probe takes NEAREST copy
  (skipped take-interior p3), not last-visited p1. V01 probe dist 4026 (sym 41 sb8, inferred-exact)
  not 12074 (sb10). K01 probe dist 111 (sym 1e, exact) not 220. H3 inverted: Apple inserts take
  starts AND interiors. Port-lane: index everything processed; last-wins must reach skipped regions.
- F2 SP1-REFUTED (S odd 8/8): no parity skip. S02 take2 = (p46, mlen12, dist14, new), identical to
  S01 modulo take1 length; predicted backext-repair (47,11,15). Port-lane: no parity logic.
- F3 LITERAL-SPEND-WRONG (C06/C07/C15): 20K/60K/100K byte-random -> SINGLE RAW block, not
  [16385,...] splits. Spend fires ONLY at tokens (S5.4b verbatim survives). Refined H7*:
  token-only spend + over-budget token deferred to next block (K08 proves deferral: R16385+C31644
  exact, T1 beyond stop 16385 deferred). C15 single-block also needs F4 (Apple: zero takes).
- F4 REP-MIN-UNDER (V03-accidental, C15-accidentals, M02/M03/M04): Apple takes NO rep-2/3/4.
  M04 (rep L=4 @dist1): terminator + 5 lits, no take. S5.8.1 "rep take as-is" REFUTED for short
  reps. minrep in [5,19] (rep-19 taken S01). Litrun-gate alternative REFUTED by P01 (litrun 0
  taken). Port-lane: rep cost/min gate open. Follow-up: k=5..19 ladder x dist {1,8} (30 cells).
- F5 FINDER-SKIP +1..+5 (V01 +4, V09 +2, V11 +3, C11 +4, K03 +2, K04 +1, K05 +3, K07 +5; K01/02/06 +0):
  take starts late; shorter-same-dist can only be finder skip (no lazy model prefers it; reps too).
  PERFECT corr 7/7 K: delay>0 <=> probe FAR (skipped p2 uninserted); delay=0 <=> probe NEAR.
  Trigger NOT run length (L=100 skip0, L=700 skip2, L=6000 skip0). Candidates: content-dependent
  skip, hash-collision runs, adaptive stride. Port-lane: byte-identity BLOCKER (take positions
  shift). Follow-up: shift-map battery (same R shifted 1..32 -> stride=periodic else content/coll;
  same content new offset -> content-skip=same delays vs occupancy=different).
- F6 H8-RATIO-CRUDE (C13): pred RAW (mb/raw 0.056<0.15), meas C1060 enc=1034 (COMP by 26B).
  Threshold between 0.003 (V02 RAW) and 0.056. H8 unusable for byte-identity; need S5.5-test4
  estimator. Port-lane: implement real attempt-and-compare.
- F7 TERMINATOR-ACCOUNTING (C12/C13): tc INCLUDES len2-rep0 terminator iff trailing lits>0
  (C12 toks (0,19999,rep0)(9000,mlen2,rep0); M01 (2,mlen2,rep0)). S3.9b/S5.3a CONFIRMED. Scoring
  adjusted post-hoc (raw 41/64 strict without F7 conv; 43/64 adjusted).
- F8 BACKEXT-AMBIGUOUS: no cell isolates S5.8.2 (K03/V01 consistent with no-backext only if
  dist=q-small; suffix unread). Follow-up: lane-suffix reader (B2-lite: lane-index parse + dist
  suffix bits -> exact dists) + crafted backext cell (new-match + 7 equal back-bytes -> lit +/-7).

## Discoveries (positive, with values)
- D1 UNIFIED FINDER v2 (post-hoc): insert everything PROCESSED (starts+interiors), skip only
  finder-skipped positions (the F5 gaps). Explains F1 (p3 found) + K-far (p2 skipped) + SP1-absent.
- D2 H7* block rule: spend at tokens only; over-budget token deferred (K08 exact [16385,31644]).
- D3 Threshold 21/22 CONFIRMED (C03 R21, C04 C22, docs/03 §7.8).
- D4 Runs -> 27 bytes at 9503/22028/53000/60000/200000 (same shape as S3.13 16M run).
- D5 S3.11 distance codec VERIFIED: sb0 exact (d2/d3/d4/d5/d8 x9 cells); sb1+ exact-via-unique
  (S d14 sym 0d; K01 d109 sym 1c + d111 sym 1e; K03 d1420 sym 3b; K05 d6020 sym 4b).
- D6 P-group 16/16 incl lic (take pos), tc, dsb -> finder+take core SOUND for periodic inputs.

## Port-lane tooling note
- Predictor as-is: 43/64, useful SCAFFOLD only. Path to byte-identity tooling: apply F1 (insert
  interiors), F3 (H7*), F4 (rep gate, needs ladder), F6 (real estimator); F5 skip mechanism is the
  critical unknown (shift-map battery designed above); F8 needs B2-lite suffix reader.
- Harness token/dsym parser (RAW toks+lens, any size, mode-aware cursor) is KEEPABLE measurement
  tooling: resolves (lit,mlen,new/rep) + dist sb/low3 per take without lane decoding.

## Unresolved list
- U1 skip trigger/mechanism (F5): 8/11 delayed, 0..5, trigger unknown. Design: shift-map battery.
- U2 rep-min exact value + dist dependence (F4): minrep in [5,19]. Design: k x dist matrix.
- U3 backext existence (F8): needs B2-lite suffix reader + crafted cell.
- U4 hash_bits observability (H2 untested: hb never discriminated; collisions invisible). Design:
  hb-step byte-compare across totals (formula steps) — needs multi-size same-prefix corpus.
- U5 lazy margins (H6 mostly untested: no cell forced p+1/p+2 lazy choice). Design: LAZY2-style
  traps (current-beats-next by 1..8 ladders).
- U6 H8 replacement: real S5.5-test4 estimator (speculative Huffman write + rollback measure).

## Files (all under tmp/gap07b9/)
- cells.py (76 inputs), predictor.py (H1-H8), gen_preds.py, gen_addendum.py,
  PREDICTIONS.md (sha 3cfee656), predictions.json, PREDICTIONS-ADDENDUM.md (sha cc021ce8),
  predictions_addendum.json, harness.c, harness (dlopen), compare.py, score.json,
  logs/validate_0418.log, logs/validate_0422.log, logs/score_0425.log, *.bin (76 inputs),
  meas/*.json (76 measurements), GAP07B9.md (this file).

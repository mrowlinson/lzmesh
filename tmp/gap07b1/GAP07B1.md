# GAP07B1 — token-caps fail-side hunt (CR-895-U1) VERDICT: CAPS-RULE

Style: terse fragments. Depth max. All claims pred=meas + bytes + transcript.

## Verdict (H5-SPLIT, CAPS-RULE)

- TOK: hard cap 16384. Interior blocks never exceed (193+ at-cap blocks, 0 over).
  Tail-only +1 race: encoder emits tok16385 iff input exhausts exactly there (2 confirmed
  single-R windows); Apple decoder REJECTS tok16385 (decret 0). Self-inconsistent pair.
- LEN: emit-then-check cap. Values {16384, 16385} only (86 vs 59 blocks). +1 overshoot
  interior AND tail, always decodes (59/59 MOK). Overshoot = final_tok_lenbytes − room.
- S5.4c CONFIRMED + refined (clause below). H1 (tok) + H2-len-+1-tolerant (len).
  H3/H4 killed (caps bind routinely, no raw-fallback at boundary). H6 partial (level-dep
  input-dependent, decoder cap level-independent).

## S5.4c clause (proposed, replaces current)

- S5.4c1 (tok, pre-check): parser ends block before emitting tok 16385 when input remains
  (split, no terminator). Interior tok ≤16384 always.
- S5.4c2 (tok tail race): if input exhausts at tok 16385 (terminator past cap), block emitted
  with tok16385. Apple decoder rejects it (ret 0). Measure-zero self-inconsistency.
- S5.4c3 (len, post-account): len checked after emitting tok. Block ends after tok that
  reaches len ≥16384. Observed len ∈ {16384,16385}. Uniform-step carriers: 1B→16384,
  2B→16384/16385 (parity), 5B→16385, 6B→16384. Decoder accepts 16385.
- S5.4c4 (decoder): tok ≤16384 enforced (explicit, NOT S4.2e scratch: R65802-blk4 scratch
  sum 51792 ≤65536 yet rejected). Len ≤16385 accepted (ceiling above untested, OPEN U5).
- S5.4c5 (stop): no freeze-coast. Overshoot ≤1 tok (not +8). B-07: ds steps +10/R (GAP9)
  to cap (164571), +10 overshoot (164581, reject), split cap ds 164580.

## Provenance (READ-ALLOW only + own bytes)

- Host Darwin 27.0.0 arm64 build 26A428. Lib /usr/lib/libcompression.dylib via own ctypes
  dlopen (no header read; signatures from 03 §7.3). No lldb used (black-box sufficient).
- Scratch meas: dec 65536 all algos (spec 65536 HIT); enc E00 323468, E01 1372044,
  E05 1388428 (spec 1388428 EXACT), E09 8728460.
- mtime chain (pred-before-probe): PREDICTIONS.md 23:18:31 < run.py 23:19:36 <
  phase1.log 23:20:09 < bisect.log 23:22:15 < fine.log 23:23:13. sha256 PREDICTIONS
  762c584727b235d8…, phase1.csv 7a29eb0aa822dc40….
- Parser: own S2.8/S2.3/S2.5 walk. All streams perr None, walk exact, 0 trailing.

## Evidence A — cap hits (bytes)

- T1-02 E05 PER_N-1M enc81530 n5: blk2 ds264176 tok16384 len16331, blk3 tok16384. MOK.
- T1-03 E05 PER_N-4M enc325770 n17: blk2-15 FOURTEEN consecutive tok16384. Prefix-causal:
  blk0/1 identical to T1-02 (ds87616/175728 tok5462/10908). MOK.
- T2-08 E01 GAP-L12 enc46585 n4: blk2 tok/len/lit 16384/16384/16384 dist0. MOK.
- T5-03 E05 GAP-L9 enc57046 n5: blk2+3 tok16384 len16384. MOK.
- T5-04 E01 same input enc62713: blk2 tok16384 len16375 (E01 len −9 vs E05). MOK.
- T5-08/09 E05/E01 GAP-L12-1.5M enc136226 BOTH IDENTICAL: blk2-7 SIX 16384-blocks. MOK.
- T5-10 E05 GAP-L10G3 enc105077: blk2 tok8233 len16385 (OVER), blk3 len16384. MOK/MOK.
- T6-08 E05 LITRUN enc364286 n11: blk2-4 len16384, blk5-8 len16385 (4 interior OVERS), blk9 16384. All MOK.
- OH-TOK 60 streams: 160 blocks ≥16383, 0 tok>16384 (before fine-tuning; fine found 2 tails).
- OH-LEN 30 streams: 120 blocks ≥16383, hist {16384:66, 16385:54}, 0 >16385. All MOK.

## Evidence B — ±1 bisection (all MOK unless noted)

- TOK GAP-L9 E05: R65800 tok16383 MOK → R65801 tok16384 MOK → R65802 tok16385 DECRET 0
  (blk4 ds164581 enclen20544 len16384 lit16385) → R65803 split n6 blk4 tok16384 MOK (+raw ds11).
- TOK GAP-L12 E05: R131550 16383 MOK → R131551 16384 MOK → R131552 16385 DECRET 0 →
  R131553 16384 MOK (n9! recovery) → R131554 split n10. Second independent reject.
- LEN GAP-L10G3 E05: R32889 len16383 MOK → R32890 len16385 MOK (skips 16384, +2 step) →
  R32891 split n6 (16384-cap + tail). 16383+16384+16385 all observed.
- LEN LITRUN E05: REPS80207 len16382 → 80208 len16384 MOK → 80209 split. Even parity, no 16385 here.
- LEN 5B GAP-L300 E05 (5.00 B/tok): R5638 len16380 → R5639 len16385 MOK → R5640 split. Max +1.
- LEN 6B LITRUN-R4M300 (6.00 B/tok): REPS3848 len16384 EXACT → REPS3850 split. No overshoot.

## Evidence C — fail-side asymmetry + levels

- tok16385: 2/2 decret 0 (R65802, R131552). Both tail, single-R windows, perr None.
  Same bytes at E01 (GAP-L9 input): E01 splits n6 maxt16384 MOK (avoids); E09==E05 reject.
  L12 input: E01==E05==E09 all reject (identical enc150624). Decoder cap level-independent;
  encoder overshoot input×level-dependent.
- len16385: 59+/59+ MOK (interior + tail, 1B/2B/5B/6B steps, E01/E05/E09). Decoder tolerant.
- E00 (8 cells): tok1 len5 every comp block; ds [16385,32768,62448×N,tail] (T3-01/05/07).
  Budget doubling CONFIRMED (S5.4a): 16K→32K→62K cap 0xF3F0. E00 never near caps (pred HIT).
- E01 vs E05: PER_N-1M E01 maxt10408 vs E05 16384 (E01 FEWER, opposite of greedy theory —
  pred direction WRONG, see U3). GAP-L12: E01==E05 identical. Text: E01 2552 vs E05 2516 (≈).
- Budget-bound (not cap): T1-04 blk2 tok15426 spend≈4.05 (≈62500≈62448); T5-07 blk2 15642×4;
  T6-06 blk2 8489×7.36. S5.4d arithmetic predicts split; observed max below cap. Consistent.
- S5.4d check R65802-blk4: (16384+16385+16385)/16=3072 ≤3904 PASS yet decoder rejects →
  reject is explicit tok-cap, not S5.4d/scratch.

## Pred-vs-meas (phase1 57 cells; pred from PREDICTIONS.md)

HIT = maxt+maxlen in range + hit-call right. Directional notes terse.
- T1-01 HIT-ish (tok5451 in 4-9k; len5424 above 1-4k, MISS-high). T1-02 MISS-low but HIT-call
  wrong (pred N, got 16384). T1-03 HIT (MAYBE p0.3, got 16384). T1-04 range-MISS-low, call HIT(N).
  T1-05 tokHIT lenMISS-high. T1-06 tokHIT lenMISS-high. T1-07 tokMISS-low(1811) lenHIT. T1-08 HIT.
  T1-09 range-MISS (16240 vs 5-10k; len63 tiny) call HIT(N). T1-10 tokHIT lenMISS-high. T1-11
  MISS (10286 vs 1-4k). T1-12 HIT.
- T2-01 HIT. T2-02 range-HIT call-MISS (pred MAYBE-hit, got 10408). T2-03 MISS (pred LIKELY
  12-16.5k, got 10408; E01<E05 wrong-direction). T2-04/05/06/07 HIT. T2-08 HIT (16384).
  T2-09 MISS-low. T2-10 MISS-low.
- T3-01..08 ALL HIT (tok1 len5; E00>>E05 size 63x; raw T3-03).
- T4-01/02/03/06 MISS-high (10-11k vs 0.5-6k; random-alphabet underestimated). T4-04 HIT.
  T4-05 HIT (raw).
- T5-01/02 HIT. T5-03/04 HIT (16384). T5-05 qualitative-HIT (G0→1 tok coalescence) range-MISS.
  T5-06 HIT. T5-07 range-MISS-high call-HIT. T5-08/09 HIT. T5-10 tokHIT + len16385 DISCOVERY
  (pred-missed). T5-11 HIT. T5-12 MISS (E01 overestimated again).
- T6-01 HIT. T6-02/03 MISS-low (5B/budget underestimated). T6-04/05 HIT. T6-06 tokHIT lenMISS-high.
  T6-07 range-HIT call-MISS(N, plateaud 15936). T6-08 len16385 DISCOVERY.
- B-01..08 procedure HIT (found 16383+16384+16385, freeze-vs-hard discriminated, E00≤2 confirmed).
- Global MOK pred (all-1): 57/57 phase1 HIT; bisection 2 purposeful FAILS (tok16385 decret0) =
  fail-side discovery, pred H2-overshoot direction HIT for len, tok-overshoot-reject NOVEL.

## Unresolved (narrowed)

- U1 len≥16386: unobserved (0 in 180+ near-cap). Theory allows (room1+5B→16388) with mixed
  parity; uniform carriers parity-locked to ≤16385. Needs mixed-step hunt or GAP-04 forge.
- U2 tok-recovery shape: GAP-L9 split-immediately vs L12 16384-then-split. Parser micro-detail.
- U3 E01<E05 on PER_N (10408 vs 16384): lazy finds MORE toks? Inverts greedy theory. GAP-13.
- U4 decoder tok-check site: inferred explicit (scratch passes). lldb TEXT site hunt = GAP-04 H3.
- U5 len decoder ceiling: ≥16385 (encoder max). Forge >16385 (GAP-04 H1) to find reject point.
- U6 S5.4d exact edge: qualitative confirmed; integer-division boundary untested.

## Files (tmp/gap07b1/)

PREDICTIONS.md (pred deck, pre-probe) · run.py (dlopen harness + parser + 57 cells) ·
phase1.log/csv/jsonl · bisect.py + bisect.log/jsonl (B-01..08, OH hunts) · fine.py + fine.log
(±1) · failside2.py + failside2.log (5B/mixed/levels) · GAP07B1.md (this verdict).
Cells total: 57 phase1 + ~200 bisection/fine/OH encodes. MOK 100% except 2 tok16385 decret0.

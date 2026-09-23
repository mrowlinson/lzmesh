# ROUND6 — progress flushes (post-M28 FULL 77-seed battery)

## Flush 1 — wait-for-M28 + baseline read (done 10:04)
- Gate: DECISIONS.md ends MERGE-M27 (round-15: enc-u24 U21-TOKREPEAT +
  enc-u26 E2c S5.4 take-gate). NO M28 yet. Polling, no build until M28
  entry lands (mergeround16: u25 E2b take-point delay if FINAL).
  30-min cap -> 10:31; else run M27 + note it.
- R5 baseline (DIVERGENCE-R5.md, M22 build): 59752/59752 cells, 0 skip,
  adv 180/180 4 findings. Buckets: ONLY ENC_DIFF 18768 (e00 4515,
  e01 4771, e05 4733, e09 4749) + ADV DEC_ZERO_ASYM 4 (s313-maxlen).
  E1 18189 + E2b 459 + E2c 120, E2a CLOSED. Decode full-tier ZERO.
  COMP-match 11784/30432 (38.7%).
- Note: R5 ran on M22; M23-M27 landed since (u6p/u6t/u6u dec, u21/u23/
  u24/u26 enc). Expect E2c SHRINK (u26 veto live at M27), E2b SHRINK
  only if u25 lands at M28, E1 shrink w/ SHAPE-R12B (u23/M26).
- Harness: fullrun.py --oracle <abs oracle_probe> --port <abs frozen
  snap> --out round6/run --seeds a-b + --resume (11x 7-seed slices).
  CLI-only, no port-source reads. Wall intact.
- Plan: (2) make clean+rebuild+freeze on M28 (or M27 @cap); (3) full
  77-seed run sliced; (4) triage all buckets w/ v2 clause refs; (5)
  delta vs R5.

## Flush 2 — M28 + rebuild + snapshot + probe (done 10:15)
- M28 LANDED ~10:11 (DECISIONS.md 52865->58050B): Round-16 u25 E2b
  SHAPE-R-TERM REFUSED on compverify refutation (M17 precedent),
  tree reverted to M27-green. Final: enc 3407 lines / enc 127544B =
  M27 size; dec untouched. So R6 build = M28-close = M27 behavior
  (u24 TOKREPEAT + u26 E2c veto live, u25 OUT).
- `make clean && make all`: rc=0, zero warnings. port_cli sha
  1712c060... IDENTICAL pre/post (deterministic, 75768B). lib
  63368B (ar churn only). results/ backed up to round6/ +
  restored (nesting fixed).
- `make unit`: 810 PASS / 0 FAIL — EXACTLY M28 T6 (27 binaries incl
  m27-e2c-veto 21/0). `make selftest` OK. Snapshot:
  round6/bin-port-r6-1011-75768 (+lib .a), cmp-verified. Fix-lane
  immune.
- Probe (frozen bin, CLI-only): F1-n29 e01 IDENT RAW35 both (E2c
  veto live); n39 e05 port RAW45 vs oracle COMP32 (M28-revert
  state, E2b open); pure-zeros43 e00 IDENT COMP23 (NEW shape win);
  s313-maxlen: port now REFUSES like oracle (R5 over-accept GONE
  — adv may clear). Exact R5 witnesses still DIFF live
  (s01-zeros e00 44v49, s14 e01 25v30) — live==cache, no drift.
  All decode legs OK.

## Flush 3 — full run COMPLETE (done 11:23)
- 77/77 checkpoints, 59752/59752 cells, 0 skipped, 4065.1s sliced sum.
  Adv 180 cells, 0 findings. Buckets: ONLY ENC_DIFF 17731 (e00 4515,
  e01 4704, e05 4248, e09 4264). Zero non-ENC rows anywhere.
- All 11 slices rc=1 (expected verdict-FAIL), no BREAK, CHAIN-DONE.
- Audit: 112/112 slice-1 + 17731/17731 supplemental live re-enc +
  per-cell sha all cells → campaign VALID.
- Slice-1 pace already told story: ENC 1664 (R5 1762), ADV 0 (R5 4).

## Flush 4 — triaged with clause refs (done 11:35)
- Classes (full 17731-cell live census, zero OTHER): E1 16983 (port RAW
  vs Apple COMP, stored-form 40/40; e00 4515 frozen, e01 4196, e05
  4128, e09 4144) + E2b 640 (both-COMP packing, firstdiff@5 613/640
  bo + NEW firstdiff@14 p==o 27; e01-heavy 450/95/95; n=26..257) +
  E2c 108 (oracle RAW vs port COMP, firstdiff@0, zeros-texture n=25..
  35; runs-E2c killed by u26 veto, F1 IDENT-verified). E2a holds 0.
  All 744 p<=o both legs exact both directions.
- Decode full-tier ZERO holds (S1.4/S2.1/S4.3/P-D). Adv 4→0 (M23 u6r
  match-wrap FAIL arm; S3.10/S4.3-C16/P-D3 now satisfied).
  COMP-match 12809/30432 (42.1%, was 38.7%).
- DIVERGENCE-R6.md finalized (clauses: E1 S5.3/S5.2/S3.13/S2.3/S5.9/
  P-E; E2b S5.5/S5.6/S2.3/S2.5/P-E3/P-E4 + S5.7c-L1/S5.8; E2c S5.3-
  TIER/P-E1 + S5.4-gate note; D holds; A cleared).

## Flush 5 — delta vs R5 (done)
- ENC 18768→17731 (-1037): E1 18189→16983 (-1206), E2a 0→0 (closed),
  E2b 459→640 (+181 GREW, e01 155→450), E2c 120→108 (-12, texture
  runs→zeros). Per-sel: e00 ±0, e01 -67, e05/e09 -485 each.
- Decode 0→0 holds. Adv 4→0 (u6r fix). Expectation: E1 ✓ E2c ✓ E2b ✗
  decode ✓. Full table in DIVERGENCE-R6.md §5.

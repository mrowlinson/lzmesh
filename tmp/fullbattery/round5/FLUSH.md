# ROUND5 — progress flushes (post-M22 FULL 77-seed battery)

## Flush 1 — wait-for-M22 + baseline read (done 08:05)
- Gate: DECISIONS.md ends MERGE-M21 (07:46 close). NO M22 yet. Polling, no build
  until M22 entry lands (mergeround10: u19 SHAPE-R + u20/u6q if FINAL).
- R4 baseline (DIVERGENCE-R4.md, M16 build): 59752/59752 cells, 0 skip, adv
  180/180 0 findings. Buckets: ONLY ENC_DIFF 20607 (e00 4749, e01 5306,
  e05 5268, e09 5284). E1 20372 (port RAW vs Apple COMP) + E2a 234 (e00
  missed multi-block split, o53/o79 vs p27) + E2b 1 (n37 packing).
  Decode ZERO rows. Port COMP-match 9825/30432 (32.3%).
- Harness: fullrun.py --oracle <oracle_probe> --port <frozen-snap> --out
  round5/run --seeds a-b + --resume (11x 7-seed slices per R4). CLI-only,
  no port-source reads. Wall intact.
- Plan: (2) make clean+rebuild+freeze on M22; (3) full 77-seed run sliced;
  (4) triage all buckets w/ v2 clause refs; (5) delta vs R4.
- Expect: E1/E2a SHRINK vs R4 (SHAPE-R + SHAPE-P-SUF now in), decode stays 0.

## Flush 2 — M22 + rebuild + snapshot + probe (done 08:14)
- M22 LANDED 08:11 (DECISIONS.md 34023->37219B): enc-u19 SHAPE-R (k-run
  rep-chain COMP 1/5/9) + enc-u20 E2a budget-split (e00 L0 S5.4 multi-block);
  dec unchanged (u6p, cmp clean); u6q no-show (reads-only, no merge action).
  Merge gates: build zero-warn, unit 569/4 (stale pins), selftest OK, smoke
  PASS; proofs r10shape 52/52 + r10e2a o53/o79 IDENT.
- `make clean && make`: exit 0, zero warnings. port_cli sha dc32d2bb...
  IDENTICAL pre/post (deterministic, 75448B). lib 57664B (ar churn only).
  results/ backed up to round5/portrepo-results-backup + restored (r10e2a,
  r10shape, smoke intact).
- `make unit`: 569 PASS / 4 FAIL — EXACTLY M22 T4 (m19-m12 stale even-split
  pins want 27/53, port emits oracle-confirmed 79B; test-lane-owned, NOT
  battery-blocking; all other 15 binaries green incl m21 91/0 + 8/0).
  `make selftest` OK. Snapshot: round5/bin-port-r5-0813-75448 (+lib .a),
  cmp-verified. Immune to fix-lane.
- Probe (36 cells): IDENT empty/A1/r21/r22/run4k/rand1k/zeros1k all sels,
  both dec legs ok+. DIFF only period100/text1000 (port RAW vs oracle COMP,
  dec legs ok+ both sides) — E1-shaped, zero decode signal.

## Flush 3 — full run in progress + ADV over-accept found (interim 08:24)
- Harness notes: --oracle/--port need ABSOLUTE paths (relative -> ENOENT);
  verdict-FAIL exit rc=1 per slice is EXPECTED (chain continues; break only
  rc>=2). Cache audit slice-1: 112/112 live==cache.
- Progress: 17/77 seeds. Slice 0-6: 5432 cells, ENC_DIFF 1762 + DEC_ZERO_ASYM
  4 (vs R4 slice-1 pace 1975 ENC-only @seed6 — ENC already trailing R4).
- NEW vs R4: 4x ADV DEC_ZERO_ASYM `dec-s313-maxlen` all sels (oracle refused,
  port ok). Vector (own run/vectors/, 27B): tag01 ds16777216 bo16 fo16,
  lit `41` tok `07` len `ff ff ff ff ff`, modes 0x0009 t1/l5/lit1/d0.
  tok07 = rep0 + len-escape 255 -> u32 0xFFFFFFFF -> mc+2 wraps u32.
  Port (DECODE_SIZE=16778240): rc=0, 16777216B all-`41`, sha e6c907c2...
  = S2.7 min2-ACCEPT bytes; oracle: rc=10 refused. Class: port OVER-ACCEPTS
  u32-wrap match_len forge (saturate-where-Apple-rejects). Suspect u6p
  match_len-saturate (M21; R4/M16 adv was 0). Clauses: S3.10/S4.3-C16/P-D3.
  Dec-lane-owned. Full-tier DEC_A/DEC_P still 0 rows so far.

## Flush 4 — full run COMPLETE + triaged (done 09:15)
- 77/77 checkpoints, 59752/59752 cells, 0 skipped, 3180.4s. Adv 180 cells,
  4 findings. Buckets: ENC_DIFF 18768 (e00 4515, e01 4771, e05 4733,
  e09 4749) + ADV DEC_ZERO_ASYM 4. All other buckets 0.
- Audit: 112/112 slice1 + 18768/18768 supplemental live re-enc + per-cell
  sha all cells → campaign VALID.
- Classes: E1 18189 (port RAW vs Apple COMP, stored-form 40/40); E2a 0
  (CLOSED by u20, zero e00 p<o); E2b 459 (both-COMP packing, firstdiff@5
  bo, port bo16 vs oracle bo24, n=30..9504); E2c 120 NEW (oracle RAW vs
  port SHAPE-R COMP, n=24..37, G8 superset per M22 T5). All 579 p<o both
  legs exact. Decode full-tier ZERO. Adv 4 = s313-maxlen over-accept
  (port 16MiB min2-identical sha e6c907c2, oracle refuses; u6p suspect).
  COMP-match 11784/30432 (38.7%, was 32.3%).
- DIVERGENCE-R5.md finalized with clause refs (E1: S5.3/S5.2/S3.13/S2.3/
  S5.9/P-E; E2a closed: S5.4c/S2.8/P-E2; E2b: S5.5/S5.6/S2.3/P-E3/P-E4 +
  S5.7/S5.8 take-point; E2c: S5.3-TIER/P-E1; D holds: S1.4/S2.1/S4.3/P-D;
  A: S3.10/S4.3-C16/P-D3).

## Flush 5 — delta vs R4 (done)
- ENC 20607→18768 (-1839): E1 20372→18189 (-2183), E2a 234→0 (CLOSED),
  E2b 1→459 (+458 take-point), E2c 0→120 (+120 superset). Per-sel: e00
  -234 (=E2a exactly), e01/e05/e09 -535 each.
- Decode full-tier 0→0 (holds). Adv 0→4 (s313-maxlen, dec-lane-owned).
  Full table in DIVERGENCE-R5.md §5.

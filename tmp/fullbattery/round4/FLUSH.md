# ROUND4 — progress flushes (vs M16 build: dec u6i/u6j/u6l + enc u14/u12 SHAPE-P)

## Flush 1 — prior + harness read (done)
- R1 (FULLBATTERY.md, smoke gate): cells=4928, ENC_DIFF=924 + DEC_ZERO_ASYM=924
  (same 924 cells), rest 0. Fail = single-byte runs n>=22. Port raw-only,
  threshold n<=21 IDENT / n>=22 DIFF.
- R2 attempt3 (DIVERGENCE-R2.md, full 77, snap 0454): cells 59752/59752 +
  adv 180/180, 0 skip, 3475s. ENC_DIFF 30432 + DEC_A DEC_ZERO_ASYM 30432
  (sets exactly equal) + ADV DEC_ZERO_ASYM 12. Rest 0. Classes: E1 (never
  emits COMP; S5.3/S5.2/S3.13/S2.3/S5.9/P-E), D1 (refuses Apple COMP;
  S1.4/S2.1/S4.3/P-D), A1 (s313-control/flip09/flip16; S2.7/S3.13/S4.6).
  Per-sel ENC_DIFF: e00 6827, e01 7889, e05 7850, e09 7866.
- R3 (FLUSH.md, snap r3-0541-57624, RUNNING seed 69/77): ENC_DIFF 19151,
  DEC_ZERO_ASYM 1571, DEC_DIFF 2957, CROSS_FAIL 2957. Decoder mostly fixed
  (COMP accepted); encoder still RAW-fallbacks; NEW wrong-bytes replay
  (e05/e09) + residual refuses (e01/e05/e09, none e00).
- R2 attempt4 (snap 0542, RUNNING): sibling, older build, independent.
- Harness: fullrun.py — 14938 inputs x4 sel = 59752 cells + 45 adv x4 = 180.
  Oracle enc from oraclecache zips (sha-valid + 1232 live audit); dec/cross/
  roundtrip/determ live via CLI. Checkpoint/seed, resume ok. Slices via
  --seeds a-b + --resume; final summary recomputed (per-slice expected
  wrong, noted).
- SPECFINAL-v2 read (S1-S7 + App A). Wall intact: no port-source reads.
- Live port_cli pre-rebuild: 58120B, 06:25 (M16 per brief).

## Flush 2 — rebuild + snapshot + probe (done 06:28)
- `make clean && make`: exit 0, zero warnings. port_cli sha
  2d8373c9... identical pre/post (deterministic, 58120B). lib 47744B
  (ar timestamp churn only). results/ backed up + restored; unit bins rebuilt.
- `make unit`: exit 0, 318 PASS / 0 FAIL (xpass/xfail non-gating).
- Snapshot: round4/bin-port-r4-0628-58120 (+lib .a). Immune to fix-lane.
- Siblings safe: R3 run (seed 69) + R2 attempt4 both vs own frozen snapshots.
- Probe (36 cells): empty/A1/r21/r22/run4k/rand1k/zeros1k IDENT all sel,
  both dec directions ok. period100/text1000: ENC DIFF all sel (port RAW
  1006B tag00 vs Apple COMP), but decA ok+ AND oracle-on-port ok+.
  Read: decoder fixed (COMP accepted+replayed on probes); encoder still
  RAW-fallbacks textured inputs (match-finding gap).

## Flush 3 — full run in progress (interim, seeds 0-41 + partial)
- Slices 0-6..35-41 done, 42-48 running. Cache audit 112/112 (slice1).
  Adv tier 180 cells, 0 findings.
- Buckets: ONLY ENC_DIFF (11357 @seed41; 12710 rows w/ partial). Zero
  DEC_DIFF/DEC_ZERO_ASYM/CROSS/ORACLE_BAD/NONDET/CRASH/TIMEOUT.
- Pre-triage: port RAW-shaped (p==n+6) 12571/12710; 139 p<o need follow-up
  (port COMP-but-different?). Per-sel: e00 fewest (2916), e01/e05/e09
  ~3260 each. Fail sizes 24..262145, all bands.

## Flush 4 — full run COMPLETE + triaged (done 07:21)
- 77/77 checkpoints, 59752/59752 cells, 0 skipped, 2760.5s. Adv 180/180,
  0 findings. Buckets: ONLY ENC_DIFF 20607 (e00 4749, e01 5306,
  e05 5268, e09 5284). All other buckets 0.
- Audit: 112/112 slice1 + 20607/20607 supplemental live re-enc + per-cell
  sha all cells → campaign VALID.
- Classes: E1 20372 (port RAW vs Apple COMP, stored-form 40/40, oracle
  tag01 20607/20607 fails); E2a 234 (e00 missed multi-block split,
  o53/o79 vs p27); E2b 1 (n37 packing, fo 21 vs 19). Decode ZERO.
  Adv ZERO. Port COMP-match rate 9825/30432 (32.3%).
- DIVERGENCE-R4.md finalized with clause refs (E1: S5.3/S5.2/S3.13/S2.3/
  S5.9/P-E; E2a: S5.4c/S2.8/P-E2; E2b: S5.5/S5.6/S2.3/P-E3/P-E4;
  D/A fixed: S1.4/S2.1/S4.3/P-D, S2.7/S3.13/S4.6).

## Flush 5 — delta vs prior (done)
- R1: 924/924 smoke. R2: 30432/30432 + adv12. R3 (complete): 21040 +
  1713 asym + 3272 DIFF + 3272 CROSS, adv0. R4: 20607 ONLY.
- Decoder: 30432 → 8257 rows → 0. Adv: 12 → 0 → 0. Encoder: 30432 →
  21040 → 20607. Full table in DIVERGENCE-R4.md §5.

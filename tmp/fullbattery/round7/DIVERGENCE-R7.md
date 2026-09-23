# DIVERGENCE-R7 — full-battery round 7 triage (STAGE-6, M36-close build)

## Build + campaign

- Port: `bin-port-r7-1308-109720` (frozen snapshot of `make clean && make
  all`, exit 0, zero warnings; sha256 `8fcc95b8…`, 109720B). M36 =
  Round-24 dec-u6x R10-P0 refine (dec 1879 lines / 68842B) on M35 enc-u32
  SHAPE-R-TC2 (enc 5735 lines / 206343B, untouched by M36); port_cli.c
  M20 state. `make unit`: 933 PASS / 0 FAIL over 34 binaries — EXACTLY
  M36 T4. `make selftest` OK. `results/` backed up to round7/ + restored.
- Oracle: `tmp/fullbattery/oracle_probe`, sha256 `60080c8a…` = SAME as the
  staged pin (no drift). INCIDENT mid-campaign: `tmp/oraclecache/*.zip`
  deleted by person/agent unknown (~13:32, between slices); regen via the
  documented `oracle_cache_run.py` recipe (45s, 59752 cells, 0 fails, raw
  totals match README anchors exactly) + 40/40 live==zip==manifest anchor
  sample. Oracle-side corpus totals identical to R6 (30432 COMP / 29320
  RAW cells) — regen consistent.
- Harness: fullrun.py, 11x 7-seed slices + `--resume` (absolute --oracle/
  --port paths; per-slice rc=1 verdict-FAIL expected, chain continues;
  break only rc>=2; last slice rc=1, CHAIN-DONE, no BREAK).
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 16794 failing vectors 16794/16794 + harness per-cell input/output
  sha validation on all 59752 cells → oracle-enc cache admissible,
  regen incident closed, campaign VALID.
- No port source read (CLI only). Wall intact.

## Verdict: FAIL (valid campaign) + P0-RESURRECTION (R7R1)

- Full tier: cells 59752/59752, skipped 0. Adv: 180 cells, 0 findings.
  Seconds 4967.6 (sliced sum).
- Buckets: ENC_DIFF 16794 + DEC_ZERO_ASYM 29; ALL other buckets 0
  (DEC_DIFF, CROSS_FAIL, ROUNDTRIP_FAIL, ORACLE_BAD, NONDET, CRASH,
  TIMEOUT) — including ADV: zero non-ENC/DEC_A rows total.
- Per-selector ENC_DIFF: e00 4515, e01 4395, e05 3934, e09 3950.
- Failing sizes 25..262145; all 6 input kinds affected.
- Oracle-tag census over ALL 59752 cells (oraclecache manifest+zip join):
  fail+tag01 16686, fail+tag00 108, pass+tag01 13746, pass+tag00 28596,
  pass+lone-ff 616. Port byte-matches Apple COMP on 13746/30432 COMP
  cells (45.2%, was 42.1%) plus 29212/29320 RAW/empty cells.

## Class E1 — ENC_DIFF, port RAW where Apple COMP (16032 cells, was 16983)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for inputs where Apple emits COMP (tag `01`). Pure encoder match-finding
gap, no decode impact (except the 29 R7R1 cells, which carry both rows).

Proof: 16032/16794 fails have p_len == n+6; live re-encode sample 40/40
tag `00` with byte-exact stored form. Oracle tag 01 on all E1+E2b
(16686 tag01 fails minus 654 E2b = 16032). Clean cells (no ENC row) are
byte-identical by harness ENC-check semantics.

Per-selector E1: e00 4515 (±0 — frozen), e01 3879 (-317), e05 3811
(-317), e09 3827 (-317). M29–M35 enc work (u28 term + u27 R12CD + u29
TRAIL + u30 TC1 + u32 TC2) converts e01/e05/e09 uniformly (-317 each);
e00 L0 untouched (all 4515 e00 fails remain E1).

Smallest repros (live-verified on campaign binary):
- e00: `s01-n000043-zeros` n=43 (Apple 44B COMP vs port 49B RAW) — UNCHANGED.
- e01/e05/e09: E1 floor CONVERTED — R6's `s14-n000024-runs-v1` n=24 is now
  IDENT COMP25 on all three selectors (e00 IDENT RAW30 both sides).
  Smallest ENC fails are now n=25 E2c (`s00/s12-n000025-zeros-v1`).

Spec clauses (SPECFINAL-v2):
- S5.3 TIER-1/TIER-2 — port takes RAW where D>fo / outpos<=n gates demand COMP.
- S5.2 — conformance is byte-compare vs Apple per cell: 16032 cells differ here.
- S3.13 — boundary pairs: fresh-22 + E00-flip n=43 shape still open at e00.
- S2.3 — COMP header shape the port fails to emit on these cells.
- S5.9 — non-identical encoder MUST NOT gate conformance on byte-identity.
- P-E1..P-E10 (byte-identity encoder MUSTs) unmet on these COMP cells.

## Class E2a — e00 missed multi-block split: ZERO cells (holds CLOSED)

Zero e00 p<o cells (all 4515 e00 fails are E1 RAW-shaped). R5 closure
holds through M36. Clauses still SATISFIED: S5.4/S5.4c (tok pre-check,
tail race), S2.8 (block walk/totals), P-E2.

## Class E2b — ENC_DIFF, both COMP, different packing (654 cells, was 640)

Shape: e01/e05/e09 (458/98/98 — e01 70% of class, as R6),
sizes n=26..257 (same range). firstdiff@5 (bo field) on 627/654 — port
takes the match earlier, tighter headers than Apple (port bo/fo
concentrated 15/15 + 16/16 = 543/654; oracle spread 17..47).
27 cells firstdiff@14 with p==o (25B both, same-size packing delta in
footer/modes area; R5 had zero, R6 had 27 — same count).
12 E2b cells with p>o (port COMP longer; R6 had 4).

Examples (live): `s00-n000050-zeros` e01 (n=50): oracle 28B
(ds50 bo17 fo17) vs port 27B (ds50 bo16 fo16) firstdiff@5.
`s00-n000257-zeros` e05 (n=257): oracle 34B vs port 37B (both COMP,
port LONGER — p>o E2b).

All 654 decode exactly on BOTH sides (750/750 p<=o cells both-legs
exact incl all E2b: port-dec-oracle + oracle-dec-port byte-exact):
byte-identity gap only (take-point/packing delta), no replay impact.

Root-cause class: port SHAPE-R12B zeros-COMP packing matches e05/e09
more often (98 each) but diverges from e01's L1 parse-row packing
(458) — enc-lane-owned per-cell work (S5.7c L1 row vs uniform SHAPE).

Clauses: S5.5 (mode tests), S5.6 (pads), S2.3/S2.5, P-E3/P-E4; take-point
arbitration is S5.7/S5.8 parse-row territory; e01 skew implicates S5.7c
L1 rep/single-hash-probe row specifically.

## Class E2c — ENC_DIFF, port COMP where Apple RAW (108 cells, was 108)

IDENTICAL count + composition to R6: e01/e05/e09 (58/25/25), sizes
n=25..35, oracle RAW (o=n+6, tag `00`) vs port COMP (tag `01`),
firstdiff@0. Example: `s00-n000025-zeros-v1` e01 (n=25): oracle 31B
RAW vs port 26B COMP (ds25 bo15 fo15). Zeros-texture (u23 SHAPE-R12B
zeros-COMP emits below Apple's TIER-1/TIER-2 keep gates). All 108
decode exactly on BOTH sides (in the 750/750 legs proof).

Clauses: S5.3 (TIER-1 D>fo strict, D==fo->RAW; TIER-2 outpos<=n),
S5.2, S5.9, P-E1. u26 gate itself is S5.4 9B look-ahead (r_last<10
fail-safe RAW) — working as designed on runs; zeros floor open.

## Class D — decode: 29 DIVERGENCES, all DEC_A e00 (P0-RESURRECTION R7R1)

M36's dec-u6x killed the dry-run's 153 pre-u6x DEC rows down to 29 —
but 29 REMAIN on VALID corpus streams. 29/29 redrive CONFIRMED
(dec_triage.log): oracle decodes byte-exact, port refuses empty
(rc=10, 0 bytes — fail-closed, zero misdecode).

Shape (all 29): selector e00, oracle stream EXACTLY 51 bytes, tag 01,
raw n=50..100, textures runs/edge/zeros/random (7/5/10/7). This is the
Q1 exactly-N/L0 51B shape-gate family (FUZZDEC-R10: M33 u6w over-fired
on 51B valids; M36 u6x H1+HUNK-A was the narrow). The u6x narrow fixed
fuzzdec's 47 R10 valids but still over-fires on 29 battery-corpus 51B
shapes — new-pool resurrection, not a re-open of the same rows.

Boundary census (all e00 oracle streams, 14938): 470 are exactly 51B;
port refuses 29 / accepts 441 (89 RAW-51B tag-00 + 352 COMP-51B tag-01).
Same-12B-header pairs split accept/refuse (e.g. s00-n000056-runs-v1
ACCEPTED vs s10-n000056-random-v1 REFUSED, both n=56, header
01380000000b002800c03409) — the discriminator is deeper than byte 12
(keyed-context region, lane-owned). Zero 59B/75B rows: the F9c 59/75
ctx-arm holds on this pool.

Overlap: all 29 cells ALSO carry ENC_DIFF (E1 — port emits RAW where
Apple emits these 51B COMP shapes, and refuses to decode them).
Otherwise decode is clean: DEC_P zero rows, ROUNDTRIP zero,
DETERM zero NONDET → S5.1 determinism holds on all cells.

Smallest repro R7R1: `s37-n000050-runs` e00 n=50 → oracle 51B COMP
(`r7r1-e00-n50-olen51.bin` in round7/): port rc=10 0B, oracle rc=0 50B.
Redrive: `DECODE_SIZE=1074 bin-port-r7-1308-109720 dec e00 < file`.
Full 29-row key list: dec_triage.log.

Clauses VIOLATED on 29 cells: S1.4 (shared decoder), S2.1/S4.3 (COMP
replay path), P-D2/P-D3/P-D4. Clauses still SATISFIED elsewhere: S4.4/
S4.8 (no DEC_DIFF/CROSS anywhere — refusal is fail-closed, never
misdecode). S5.2 gates: 29 cells differ by refusal, not bytes.

## Class A — adversarial: 0 findings (holds CLEAR)

180/180 adv cells agree, adv_findings.jsonl empty. s313-maxlen still
both-refused (probe.log). Clauses still SATISFIED: S3.10, S4.3 C16, P-D3.

## Artifacts (round7/)

- `run/findings.jsonl` (16823 rows), `run/summary.json` (last-slice),
  `run/summary_fulltier.json` (recomputed full-tier), `run/vectors/`
  (16794), `run/checkpoints/seed-*.json` (77), `run/cache_audit.json`
  (112/112), `run/cache_audit_supplement.json` (16794/16794),
  `run/counts.json`, `run/run.log`, `run/adv_findings.jsonl` (0 rows),
  `run/adv_done.json`.
- `slices.log` (11 slice transcripts + rc markers), `RUN-R7.md` (run log
  incl cache-deletion incident), `bin-port-r7-1308-109720` (campaign DUT;
  `bin-port-r7-1213-109720` is the pre-u6x dry-run snapshot, NOT campaign).
- `FLUSH-R7.md`, `STAGE-R7.md` (run-book), `probe.py`/`probe.log`,
  `triage_pre.py`/`triage_pre.log`, `triage_deep.py`
  (`triage_deep_full.log`), `census_all.py`/`census.log`,
  `plo_census.py`/`plo_census.log` (ENC split + 750/750 legs proof),
  `shapes.py`/`shapes.log`, `audit_supplement.py`, `dec_triage.py`/
  `dec_triage.log` (29/29 redrive), `floor_check.py`/`floor_check.log`,
  `r7r1-e00-n50-olen51.bin` (R7R1 repro), `RUN-R7.md` (build record),
  `unit.log`, `portrepo-results-backup/` (restored to portrepo post-clean).

## §5 — Delta vs R1..R6 + method notes

| round | build | ENC_DIFF | DEC rows | ADV | fail_rows |
|---|---|---|---|---|---|
| R1 smoke | pre | 924 | 924 asym | n/a | 1848 rows / 4928 cells |
| R2 full | 0454 | 30432 | 30432 asym | 12 | 60876 |
| R3 full | r3-0541 | 21040 | 1713 asym + 3272 DIFF + 3272 CROSS | 0 | 29297 |
| R4 full | M16 | 20607 | 0 | 0 | 20607 |
| R5 full | M22 | 18768 | 0 | 0 | 18772 |
| R6 full | M28c | 17731 | 0 | 0 | 17731 |
| R7 full | M36 | 16794 | 29 asym | 0 | 16823 |

- Encoder: 17731 → 16794 (-937). Composition: E1 16983→16032 (-951:
  e00 ±0 frozen, e01/e05/e09 -317 each — u27/u29/u30/u32 SHAPE
  conversions incl the n=24 runs-v1 floor), E2a 0→0 (holds CLOSED),
  E2b 640→654 (+14: e01 +8, e05/e09 +3 each — e01 L1 packing skew
  persists), E2c 108→108 (±0, identical composition). Check:
  16032+0+654+108 = 16794.
  COMP byte-match rate 12809/30432 (42.1%) → 13746/30432 (45.2%).
- Per-selector ENC deltas: e00 4515→4515 (±0), e01 4704→4395 (-309),
  e05 4248→3934 (-314), e09 4264→3950 (-314).
- Decode: 0 → 29 (P0-RESURRECTION R7R1: e00-51B Q1-gate residual on
  battery-corpus shapes; u6x fixed fuzzdec's 47 but not these 29).
  No DEC_DIFF/CROSS/ROUNDTRIP/NONDET anywhere — refusal-only, fail-closed.
- Adv: 0 → 0 (holds CLEAR).
- Expectation check (brief: ENC LOWER than R6 + decode 0): ENC ✓ (-937),
  decode ✗ (29 valid rows — P0-grade, named R7R1, repro saved).
- Method: sliced run (7 seeds/slice + resume); per-slice summary
  `expected/skipped/verdict` are slice-relative — final full-tier
  summary_fulltier.json recomputed from 77 checkpoints + counts.json +
  findings line count (all agree: 59752 cells, 16823 rows, 0 adv).
  Tag census via oraclecache zips + manifest join (no batterycorpus
  reads). All 750 p<=o cells live-verified both encode tags + both
  decode legs exact (plo_census.log). All 29 DEC rows live-redriven
  both sides (dec_triage.log).

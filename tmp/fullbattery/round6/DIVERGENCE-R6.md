# DIVERGENCE-R6 — full-battery round 6 triage (STAGE-6, M28-close build)

## Build + campaign

- Port: `bin-port-r6-1011-75768` (frozen snapshot of `make clean && make`,
  exit 0, zero warnings; sha256 `1712c060…`, 75768B, deterministic —
  identical to pre-rebuild live binary). M28 = Round-16 u25 E2b
  SHAPE-R-TERM REFUSED on compverify refutation, tree reverted to
  M27-green: enc 3407 lines / 127544B = M27 size; live stack is u24
  U21-TOKREPEAT + u26 E2c S5.4 take-gate + u23 SHAPE-R12B + u21/u22
  (M24–M27) on top of R5's M22; dec = u6p + u6r match-wrap FAIL arm
  (M23) + u6q P1-mech (M24). `make unit`: 810 PASS / 0 FAIL —
  EXACTLY M28 T6 (27 binaries incl m27-e2c-veto 21/0).
  `make selftest` OK. `results/` backed up to round6/ + restored.
- Oracle: `tmp/fullbattery/oracle_probe` (stable) + oraclecache zips.
- Harness: fullrun.py, 11x 7-seed slices + `--resume` (absolute --oracle/
  --port paths; per-slice rc=1 verdict-FAIL expected, chain continues;
  break only rc>=2; last slice rc=1, CHAIN-DONE, no BREAK).
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 17731 failing vectors 17731/17731 + harness per-cell input/output
  sha validation on all 59752 cells → oracle-enc cache admissible,
  campaign VALID.
- No port source read (CLI only). Wall intact.

## Verdict: FAIL (valid campaign)

- Full tier: cells 59752/59752, skipped 0. Adv: 180 cells, 0 findings.
  Seconds 4065.1 (sliced sum).
- Buckets: ENC_DIFF 17731; ALL other buckets 0 (ENC_ZERO_ASYM,
  DEC_ZERO_ASYM, DEC_DIFF, CROSS_FAIL, ROUNDTRIP_FAIL, ORACLE_BAD,
  NONDET, CRASH, TIMEOUT) — including ADV: zero non-ENC rows total.
- Per-selector ENC_DIFF: e00 4515, e01 4704, e05 4248, e09 4264.
- Failing sizes 24..262145; all 6 input kinds affected.
- Oracle-tag census over ALL 59752 cells (oraclecache manifest+zip join):
  fail+tag01 17623, fail+tag00 108, pass+tag01 12809, pass+tag00 28596,
  pass+lone-ff 616. Port byte-matches Apple COMP on 12809/30432 COMP
  cells (42.1%, was 38.7%) plus 29212/29320 RAW/empty cells.

## Class E1 — ENC_DIFF, port RAW where Apple COMP (16983 cells, was 18189)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for inputs where Apple emits COMP (tag `01`). Port decodes Apple's COMP
bytes correctly (zero DEC rows on these cells) and oracle decodes port's
RAW bytes correctly — pure encoder match-finding gap, no decode impact.

Proof: 16983/17731 fails have p_len == n+6; live re-encode sample 40/40
tag `00` with byte-exact stored form. Oracle tag 01 on all 16983
(17623 tag01 fails minus 640 E2b = 16983). Clean cells (no ENC row) are
byte-identical by harness ENC-check semantics.

Per-selector E1: e00 4515 (±0 — frozen), e01 4196 (-380), e05 4128
(-413), e09 4144 (-413). M23–M28 enc work converts e01/e05/e09 only;
e00 L0 untouched (all 4515 e00 fails remain E1).

Smallest repros (run/vectors/):
- e00: `s01-n000043-zeros` n=43 (Apple 44B COMP vs port 49B RAW) — UNCHANGED.
- e01/e05/e09: `s14-n000024-runs-v1` n=24 (Apple 25B COMP vs port 30B
  RAW) — UNCHANGED floor.
- New win (probe): pure-zeros n=43 e00 now IDENT COMP 23B both sides —
  u23/u24 zeros-COMP below the old floor on this texture.

Spec clauses (SPECFINAL-v2):
- S5.3 TIER-1/TIER-2 — port takes RAW where D>fo / outpos<=n gates demand COMP.
- S5.2 — conformance is byte-compare vs Apple per cell: 16983 cells differ here.
- S3.13 — boundary pairs: fresh-22 + E00-flip n=43 shape still open at e00.
- S2.3 — COMP header shape the port fails to emit on these cells.
- S5.9 — non-identical encoder MUST NOT gate conformance on byte-identity.
- P-E1..P-E10 (byte-identity encoder MUSTs) unmet on these COMP cells.

## Class E2a — e00 missed multi-block split: ZERO cells (holds CLOSED)

Zero e00 p<o cells (all 4515 e00 fails are E1 RAW-shaped). R5 closure
holds through M28. Clauses still SATISFIED: S5.4/S5.4c (tok pre-check,
tail race), S2.8 (block walk/totals), P-E2.

## Class E2b — ENC_DIFF, both COMP, different packing (640 cells, was 459)

Shape: e01/e05/e09 (450/95/95 — e01 now 70% of class, was 34%),
sizes n=26..257 (was n=30..9504: big-n runs deltas converted, zeros
deltas arrived). firstdiff@5 (bo field) on 613/640 — port takes the
match earlier, tighter headers than Apple (port bo/fo concentrated
15/15 + 16/16 = 543/640; oracle spread 17..27+). NEW sub-shape:
27 cells firstdiff@14 with p==o (25B both, same-size packing delta in
footer/modes area; R5 had zero p==o cells).

Examples (live): `s00-n000050-zeros` e01 (n=50): oracle 28B
(ds50 bo17 fo17) vs port 27B (ds50 bo16 fo16) firstdiff@5.
`s00-n000257-zeros` e05 (n=257): oracle 34B vs port 37B (both COMP,
port LONGER — p>o E2b, 4 such cells in class).

All 640 decode exactly on BOTH sides (744/744 p<=o cells both-legs
exact incl all E2b: port-dec-oracle + oracle-dec-port byte-exact):
byte-identity gap only (take-point/packing delta), no replay impact.

Root-cause class: port SHAPE-R12B zeros-COMP packing matches e05/e09
more often (95 each) but diverges from e01's L1 parse-row packing
(450) — enc-lane-owned per-cell work (S5.7c L1 row vs uniform SHAPE).

Clauses: S5.5 (mode tests), S5.6 (pads), S2.3/S2.5, P-E3/P-E4; take-point
arbitration is S5.7/S5.8 parse-row territory; e01 skew implicates S5.7c
L1 rep/single-hash-probe row specifically.

## Class E2c — ENC_DIFF, port COMP where Apple RAW (108 cells, was 120)

Shape: e01/e05/e09 (58/25/25), sizes n=25..35 (was n=24..37), oracle RAW
(o=n+6, tag `00`) vs port COMP (tag `01`), firstdiff@0. Example:
`s00-n000025-zeros-v1` e01 (n=25): oracle 31B RAW vs port 26B COMP
(ds25 bo15 fo15). Smallest E2c n=25 (was n=24).

Composition flip: R5's E2c was runs-texture (u19 SHAPE-R superset);
R6's E2c is zeros-texture. The u26 S5.4 take-gate veto killed runs-E2c
(F1-n29 now IDENT RAW35 both sides, probe-verified) but u23 SHAPE-R12B
zeros-COMP emits below Apple's TIER-1 (D>fo) / TIER-2 (outpos<=n) keep
gates on zeros textures — same root-cause class (encoder take floor,
not a decoder defect), new texture. All 108 decode exactly on BOTH
sides (in the 744/744 legs proof).

Clauses: S5.3 (TIER-1 D>fo strict, D==fo->RAW; TIER-2 outpos<=n),
S5.2, S5.9, P-E1. u26 gate itself is S5.4 9B look-ahead (r_last<10
fail-safe RAW) — working as designed on runs; zeros floor open.

## Class D — decode: ZERO divergences on full tier (holds vs R5)

- DEC_A (port decodes Apple bytes incl all COMP): all 59752 cells agree,
  zero DEC_ZERO_ASYM / DEC_DIFF / CROSS_FAIL.
- DEC_P (oracle decodes port bytes): zero rows.
- ROUNDTRIP (both self-roundtrips): zero rows. DETERM (port re-encodes):
  zero NONDET rows → S5.1 determinism holds on all cells.
- Clauses still SATISFIED: S1.4 (shared decoder), S2.1/S4.3 (COMP replay
  path), S4.4/S4.8, P-D2/P-D3/P-D4.

## Class A — adversarial: 0 findings (CLEARED vs R5 adv-4)

R5's 4x `dec-s313-maxlen` over-accepts are gone: port now refuses (rc=10)
like oracle (probe-verified live on the R5 vector, all sels clean in
adv tier, adv_findings.jsonl empty). Fix is dec-u6r match-wrap FAIL arm
(M23): match_len wrap now FAILs instead of u6p-saturate-accept.
Clauses now SATISFIED on battery: S3.10 (length mc+2 wrap MUST refuse),
S4.3 C16, P-D3. Full 180/180 adv cells agree.

## Artifacts (round6/)

- `run/findings.jsonl` (17731 rows), `run/summary.json` (last-slice),
  `run/summary_fulltier.json` (recomputed full-tier), `run/vectors/`
  (17731), `run/checkpoints/seed-*.json` (77), `run/cache_audit.json`
  (112/112), `run/cache_audit_supplement.json` (17731/17731),
  `run/counts.json`, `run/run.log`, `run/adv_findings.jsonl` (0 rows),
  `run/adv_done.json`.
- `slices.log` (10 slice transcripts + rc markers; slice 0-6 in run.log),
  `bin-port-r6-1011-75768` (+`bin-lib-r6-1011-63368.a`): exact binaries.
- `FLUSH.md`, `probe.py`/`probe.log` (5 cells + adv), `triage_pre.py`/
  `triage_pre.log`, `triage_deep.py` (`triage_deep_full.log`),
  `census_all.py`/`census.log`, `plo_census.py`/`plo_census.log` (full
  748-cell class census + 744/744 legs proof), `shapes.py`/`shapes.log`
  (E2b/E2c firstdiff + bo/fo census + hex), `audit_supplement.py`,
  `rebuild.log`, `unit.log`, `portrepo-results-backup/` (restored to
  portrepo post-clean).

## §5 — Delta vs R1..R5 + method notes

| round | build | ENC_DIFF | DEC rows | ADV | fail_rows |
|---|---|---|---|---|---|
| R1 smoke | pre | 924 | 924 asym | n/a | 1848 rows / 4928 cells |
| R2 full | 0454 | 30432 | 30432 asym | 12 | 60876 |
| R3 full | r3-0541 | 21040 | 1713 asym + 3272 DIFF + 3272 CROSS | 0 | 29297 |
| R4 full | M16 | 20607 | 0 | 0 | 20607 |
| R5 full | M22 | 18768 | 0 | 4 | 18772 |
| R6 full | M28c | 17731 | 0 | 0 | 17731 |

- Encoder: 18768 → 17731 (-1037). Composition: E1 18189→16983 (-1206:
  e00 ±0 frozen, e01 -380, e05/e09 -413 each — u21/u23/u24 SHAPE
  conversions), E2a 0→0 (holds CLOSED), E2b 459→640 (+181 GREW:
  e01 155→450 while e05/e09 152→95 each — u23 zeros-COMP packing
  deltas concentrate on e01's L1 parse row; big-n runs E2b converted
  to IDENT), E2c 120→108 (-12: runs-E2c killed by u26 veto, zeros-E2c
  arrived via u23 floor). Check: 16983+0+640+108 = 17731.
  COMP byte-match rate 11784/30432 (38.7%) → 12809/30432 (42.1%).
- Per-selector ENC deltas: e00 4515→4515 (±0), e01 4771→4704 (-67),
  e05 4733→4248 (-485), e09 4749→4264 (-485).
- Decode: full-tier ZERO holds (R4→R5→R6). No DEC_DIFF/CROSS/ROUNDTRIP/
  NONDET anywhere.
- Adv: 4 → 0 (s313-maxlen fixed by M23 u6r match-wrap FAIL arm).
- Expectation check (brief: E1/E2b/E2c SHRINK + decode 0): E1 ✓, E2c ✓
  (marginal), E2b ✗ (+181, e01-driven — enc-lane-owned), decode ✓ 0.
  Adv clearing (4→0) is unrequired bonus.
- Method: sliced run (7 seeds/slice + resume); per-slice summary
  `expected/skipped/verdict` are slice-relative — final full-tier
  summary_fulltier.json recomputed from 77 checkpoints + counts.json +
  findings line count (all agree: 59752 cells, 17731 rows, 0 adv).
  Tag census via oraclecache zips + manifest join (no batterycorpus
  reads). All 744 p<=o cells live-verified both encode tags + both
  decode legs exact (plo_census.log).

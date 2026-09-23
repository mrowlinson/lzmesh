# DIVERGENCE-R4 — full-battery round 4 triage (STAGE-6, M16 build)

## Build + campaign

- Port: `bin-port-r4-0628-58120` (frozen snapshot of `make clean && make`,
  exit 0, zero warnings; sha256 `2d8373c9…`, 58120B, deterministic —
  identical to pre-rebuild live binary). M16 = dec u6i/u6j/u6l + enc
  u14/u12 SHAPE-P per brief. `make unit`: exit 0, 318 PASS / 0 FAIL.
- Oracle: `tmp/fullbattery/oracle_probe` (stable, 04:04) + oraclecache zips.
- Harness: fullrun.py, 11x 7-seed slices + `--resume` (sibling R3 + R2
  attempt4 runs use own frozen snapshots; untouched).
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 20607 failing vectors 20607/20607 + harness per-cell input/output
  sha validation on all 59752 cells → oracle-enc cache admissible,
  campaign VALID.

## Verdict: FAIL (valid campaign)

- Full tier: cells 59752/59752, skipped 0. Adv: 180/180, 0 findings.
  Seconds 2760.5 (sliced sum).
- Buckets: ENC_DIFF 20607; ALL other buckets 0 (ENC_ZERO_ASYM,
  DEC_ZERO_ASYM, DEC_DIFF, CROSS_FAIL, ROUNDTRIP_FAIL, ORACLE_BAD,
  NONDET, CRASH, TIMEOUT).
- Per-selector ENC_DIFF: e00 4749, e01 5306, e05 5268, e09 5284.
- Failing sizes 24..262145; all 6 input kinds affected.
- Oracle-tag census over ALL 59752 cells (oraclecache manifest+zip join):
  fail+tag01 20607, pass+tag01 9825, pass+tag00 28704, pass+lone-ff 616.
  Failing ⊆ COMP (100%); port byte-matches Apple COMP on 9825/30432
  COMP cells (32.3%) plus all 29320 RAW/empty cells.
- No port source read (CLI only). Wall intact.

## Class E1 — ENC_DIFF, port RAW where Apple COMP (20372 cells)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for inputs where Apple emits COMP (tag `01`). Port decodes Apple's COMP
bytes correctly (zero DEC rows on these cells) and oracle decodes port's
RAW bytes correctly — pure encoder match-finding gap, no decode impact.

Proof: 20372/20607 fails have p_len == n+6; live re-encode sample 40/40
tag `00` with byte-exact stored form. All 20607 fails have oracle tag 01
(zip census). Clean cells (no ENC row) are byte-identical by harness
ENC-check semantics.

Smallest repros (vectors/):
- e00: `s01-n000043-zeros` n=43 (Apple 44B COMP vs port 49B RAW).
- e01/e05/e09: `s03-n000024-runs` n=24 (Apple 25B vs port 30B).
- Note: fresh-22 boundary FIXED vs R2 (r22 byte-identical all selectors
  per probe.log); S3.13 E00-flip pair status: n=43 e00 fail shows E00
  still diverges above its flip point on some inputs.

Spec clauses (SPECFINAL-v2):
- S5.3 TIER-1/TIER-2 — port takes RAW where D>fo / outpos<=n gates demand COMP.
- S5.2 — conformance is byte-compare vs Apple per cell: 20372 cells differ here.
- S3.13 — boundary pairs: fresh-22 now passes; other texture boundaries open.
- S2.3 — COMP header shape the port fails to emit on these cells.
- S5.9 — non-identical encoder MUST NOT gate conformance on byte-identity.
- P-E1..P-E10 (byte-identity encoder MUSTs) unmet on these COMP cells.

## Class E2 — ENC_DIFF, port COMP but byte-different (235 cells)

E2a — missed multi-block split (e00, 234 cells): Apple emits 2-3 COMP
blocks (o=53B x135: ds 16385+5642; o=79B x99: 3 blocks), port emits ONE
COMP block (p=27B, ds=n). Example: `s01-n022027-zeros` e00 (n=22027).
Sizes span to 65535. Root cause class: port misses the E00 budget-cap
split (first block ds=16385 = S5.4c tok-cap/tail-race split).
Clauses: S5.4/S5.4c (tok pre-check interior tok<=16384, tail race),
S2.8 (block walk/totals), P-E2.

E2b — single COMP, different packing (1 cell): `s21-n000037-mixed` e01
(n=37): same ds=37, oracle bo=fo=21 (32B) vs port bo=fo=19 (30B),
firstdiff@bo. Packing/mode detail divergence.
Clauses: S5.5 (mode tests), S5.6 (pads), S2.3/S2.5, P-E3/P-E4.

Both decode exactly on both sides (zero DEC/CROSS rows on all 235):
byte-identity gap only, no replay impact.

## Class D — decode: ZERO divergences (fixed vs R2/R3)

- DEC_A (port decodes Apple bytes incl all COMP): all 59752 cells agree,
  zero DEC_ZERO_ASYM / DEC_DIFF / CROSS_FAIL. R2's D1 (30432 refuses)
  and R3's wrong-bytes replay (3272 pairs) + residual refuses (1713)
  are all gone on M16.
- DEC_P (oracle decodes port bytes): zero rows.
- ROUNDTRIP (both self-roundtrips): zero rows. DETERM (port re-encodes):
  zero NONDET rows → S5.1 determinism holds on all cells.
- Clauses now SATISFIED: S1.4 (shared decoder), S2.1/S4.3 (COMP replay
  path), S4.4/S4.8, P-D2/P-D3/P-D4.

## Class A — adversarial: ZERO divergences (fixed vs R2)

- All 45 adv vectors x4 selectors: 180/180 agree, 0 findings.
- R2's A1 (s313-control/flip09/flip16, 12 DEC_ZERO_ASYM) gone: port now
  decodes the S2.7/S3.13 min2-ACCEPT vector (27B → 16MiB) and both S4.6
  flip vectors exactly like Apple. (R3 already had adv 0; M16 holds it.)
- Clauses satisfied: S2.7, S3.13, S4.6.

## Artifacts (round4/)

- `run/findings.jsonl` (20607 rows), `run/summary.json` (recomputed
  full-tier), `run/vectors/` (20607), `run/checkpoints/seed-*.json` (77),
  `run/cache_audit.json` (112/112), `run/cache_audit_supplement.json`
  (20607/20607), `run/counts.json`, `run/run.log`,
  `run/adv_findings.jsonl` (0 rows), `run/adv_done.json`.
- `bin-port-r4-0628-58120` (+`bin-lib-r4-0628-47744.a`): exact binaries.
- `FLUSH.md`, `probe.py`/`probe.log` (36 cells), `triage_pre.py`,
  `triage_deep.py` (+`_partial`/`_full` logs), `census_all.py`/`census.log`,
  `audit_supplement.py`, `rebuild.log`, `unit.log`,
  `portrepo-results-backup/` (restored to portrepo post-clean).

## §5 — Delta vs R1/R2/R3 + method notes

| round | build | ENC_DIFF | DEC rows | ADV | fail_rows |
|---|---|---|---|---|---|
| R1 smoke | pre | 924 | 924 asym | n/a | 1848 rows / 4928 cells |
| R2 full | 0454 | 30432 | 30432 asym | 12 | 60876 |
| R3 full | r3-0541 | 21040 | 1713 asym + 3272 DIFF + 3272 CROSS | 0 | 29297 |
| R4 full | M16 | 20607 | 0 | 0 | 20607 |

- Decode: R2 D1 (30432 refuses) → R3 partial (wrong-bytes 3272x2 +
  refuses 1713) → R4 ZERO. Decoder conformance complete on battery.
- Adv: R2 A1 (12) → R3/R4 zero. S3.13/S4.6 vectors hold.
- Encoder: 30432 → 21040 → 20607. R3→R4 small net change (-433) but
  composition shifted: M16 matches 9825 COMP cells byte-exact (R3's
  COMP-match count not censused; R2's was 0). Remaining = textured-input
  RAW fallback E1 (20372) + e00 multi-block split E2a (234) + one
  packing diff E2b (1).
- Method: sliced run (7 seeds/slice + resume); per-slice summary
  `expected/skipped/verdict` are slice-relative in run.log — final
  full-tier summary.json recomputed from 77 checkpoints + counts.json +
  findings line count (all agree: 59752 cells, 20607 rows). Tag census
  via oraclecache zips + manifest join (no batterycorpus reads).

# DIVERGENCE-R8 — full-battery round 8 triage (STAGE-6, M38 build)

Role: grind runner R8. FULL 77-seed re-grind on M38 + ENC/COMP re-measure.
Retires COMPVERIFY-R23 Block-4 S-D (full-span re-grind owed) with the
R23 resume recipe (M38 freeze + 11x7 slices + R7 anchor compare).

## Build + campaign

- Port: `bin-port-r8-1524-109720` (frozen snapshot of `make clean && make
  all`, exit 0, zero warnings; sha256 `4685bac2…`, 109720B). M38 =
  H4 (+49/-0 in `lzmesh_dec.c`, lane u7 FIX-LIVE byte-exact) on M36
  (dec 1928 lines / 70901B, sha `549d27ab…` == M38-LOG freeze ==
  R23 FLUSH0); enc 5735 lines / 206343B sha `c605ad41…` (M35 u32,
  untouched by M38); port_cli.c M20 state. `make unit`: 933 PASS /
  0 FAIL — EXACTLY M38-LOG FLUSH2 + R23-carried baseline.
  `make selftest` OK. `results/` backed up to round8/ + restored.
- Oracle: `tmp/fullbattery/oracle_probe`, sha256 `60080c8a…` = SAME as
  the R7 staged pin (no drift).
- Cache: all 4 zips + manifest present (R7 regen set, mtime 13:36);
  e00.zip presence re-verified pre-slice-14-20. NO deletion incident
  this round, NO regen. Oracle-side corpus totals identical to R7
  (30432 COMP / 29320 RAW cells).
- Harness: fullrun.py, 11x 7-seed slices + `--resume` (absolute --oracle/
  --port paths; per-slice rc=1 verdict-FAIL expected, chain continues;
  break only rc>=2; last slice rc=1, CHAIN-DONE, no BREAK).
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 16794 failing vectors 16794/16794 + harness per-cell
  input/output sha validation on all 59752 cells → oracle-enc cache
  admissible, campaign VALID.
- No port source read (CLI only). Wall intact. One hygiene note: a
  slice-launch shell line with an unset var listed the workspace-root
  directory NAMES (including `LZMESH`); no file under it was opened,
  read, or executed. Recorded in RUN-R8.md.

## Verdict: FAIL (valid campaign) + P0-R7R1-CLOSED (campaign-pool proof)

- Full tier: cells 59752/59752, skipped 0. Adv: 180 cells, 0 findings.
  Seconds 3899.2 (sliced sum; R7 4967.6 — faster box/phase).
- Buckets: ENC_DIFF 16794 ONLY; ALL other buckets 0 (DEC_ZERO_ASYM,
  DEC_DIFF, CROSS_FAIL, ROUNDTRIP_FAIL, ORACLE_BAD, NONDET, CRASH,
  TIMEOUT) — including ADV: zero non-ENC rows total.
- Per-selector ENC_DIFF: e00 4515, e01 4395, e05 3934, e09 3950 —
  EXACTLY R7 (structural ENC invariance confirmed by re-measure, not
  assumed; zero contamination flag).
- Per-slice ENC cum matches R7 EXACTLY at all 11 slices (1586 / 3130 /
  4640 / 6171 / 7704 / 9274 / 10720 / 12182 / 13760 / 15274 / 16794).
- Failing sizes 25..262145; all 6 input kinds affected (same as R7).
- Oracle-tag census over ALL 59752 cells (oraclecache manifest+zip join):
  fail+tag01 16686, fail+tag00 108, pass+tag01 13746, pass+tag00 28596,
  pass+lone-ff 616 — IDENTICAL to R7. Port byte-matches Apple COMP on
  13746/30432 COMP cells (45.2%, same) plus 29212/29320 RAW/empty cells.

## Class E1 — ENC_DIFF, port RAW where Apple COMP (16032 cells, same)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for inputs where Apple emits COMP (tag `01`). Pure encoder match-finding
gap, no decode impact.

Proof: 16032/16794 fails have p_len == n+6; live re-encode sample 40/40
tag `00` with byte-exact stored form. Oracle tag 01 on all E1+E2b
(16686 tag01 fails minus 654 E2b = 16032). Clean cells (no ENC row) are
byte-identical by harness ENC-check semantics.

Per-selector E1: e00 4515 / e01 3879 / e05 3811 / e09 3827 — IDENTICAL
to R7 (M38 is dec-only; enc untouched, zero movement as required).

Smallest repros (live-verified on campaign binary):
- e00: `s01-n000043-zeros` n=43 (Apple 44B COMP vs port 49B RAW) — UNCHANGED.
- e01/e05/e09: n=25 E2c (`s00/s12-n000025-zeros-v1`) — UNCHANGED.

Spec clauses (SPECFINAL-v2): S5.3 TIER-1/TIER-2, S5.2, S3.13, S2.3,
S5.9, P-E1..P-E10 — same open set as R7, unchanged counts.

## Class E2a — e00 missed multi-block split: ZERO cells (holds CLOSED)

Zero e00 p<o cells (all 4515 e00 fails are E1 RAW-shaped). R5 closure
holds through M38. Clauses still SATISFIED: S5.4/S5.4c, S2.8, P-E2.

## Class E2b — ENC_DIFF, both COMP, different packing (654 cells, same)

IDENTICAL count + composition to R7: e01/e05/e09 (458/98/98),
sizes n=26..257. firstdiff@5 (bo field) on 627/654; 27 cells
firstdiff@14 p==o 25B; 12 cells p>o. Port bo/fo concentrated 15/15
(276) + 16/16 (267) = 543/654; oracle spread 14..47.

Examples (live): `s00-n000050-zeros` e01 (n=50): oracle 28B
(ds50 bo17 fo17) vs port 27B (ds50 bo16 fo16) firstdiff@5.
`s00-n000257-zeros` e05 (n=257): oracle 34B vs port 37B (p>o E2b).

All 654 decode exactly on BOTH sides (750/750 p<=o cells both-legs
exact incl all E2b: port-dec-oracle + oracle-dec-port byte-exact):
byte-identity gap only, no replay impact.

Clauses: S5.5, S5.6, S2.3/S2.5, P-E3/P-E4, S5.7/S5.8 (+S5.7c L1 skew)
— same as R7.

## Class E2c — ENC_DIFF, port COMP where Apple RAW (108 cells, same)

IDENTICAL count + composition to R7: e01/e05/e09 (58/25/25), sizes
n=25..35, oracle RAW (o=n+6, tag `00`) vs port COMP (tag `01`),
firstdiff@0. Example: `s00-n000025-zeros-v1` e01 (n=25): oracle 31B
RAW vs port 26B COMP (ds25 bo15 fo15). Zeros-texture (u23 SHAPE-R12B
zeros-COMP emits below Apple's TIER-1/TIER-2 keep gates). All 108
decode exactly on BOTH sides (in the 750/750 legs proof).

Clauses: S5.3, S5.2, S5.9, P-E1 — same as R7.

## Class D — decode: ZERO rows (P0-R7R1 CLOSED on campaign pool)

R7's 29 DEC_A e00 rows are GONE: findings carry zero non-ENC rows,
and the campaign-pool close is proven two ways on the M38 DUT:

1. R7R1-29 redrive (r7r1_confirm.log): all 29 R7 key shapes (51B tag-01
   e00 oracle streams, n=50..100) now port ACCEPT-EXACT (rc0, bytes ==
   oracle, len == n) — 29/29 flip REF->ACC-exact. No still-refused row.
2. e00-51B census: all 470 exactly-51B e00 oracle streams port-decode
   (470/470 accept, 0 refused) — the 29 fixed + 352 prior COMP accepts
   + 89 RAW accepts, full pool, zero over/under-fire.

No new-pool resurrection: zero DEC_DIFF/CROSS/ROUNDTRIP/NONDET anywhere
— decode is byte-clean, not merely refusal-free. DEC_P zero rows,
ROUNDTRIP zero, DETERM zero NONDET → S5.1 determinism holds on all cells.

Clauses RESTORED on the 29 cells: S1.4, S2.1/S4.3, P-D2/P-D3/P-D4.
Clauses still SATISFIED elsewhere: S4.4/S4.8 (no misdecode anywhere).

## Class A — adversarial: 0 findings (holds CLEAR)

180/180 adv cells agree, adv_findings.jsonl empty. Probe s313-maxlen leg
skipped (vector in round5 = out-of-wall per R8 brief); adv tier ran
in-campaign instead. Clauses still SATISFIED: S3.10, S4.3 C16, P-D3.

## ENC/COMP re-measure (R23 Block-4 S-D retirement)

R23 carried ENC 16794 / COMP-match 45.2% as STRUCTURAL (enc file
untouched by M38, H4 dec-only +49/-0). R8 re-measures both on the
campaign pool: ENC_DIFF 16794 EXACT (per-slice cum exact at all 11
slices, per-selector exact, E1/E2a/E2b/E2c exact, smallest repros
exact, shapes exact) + COMP-match 13746/30432 = 45.2% EXACT (tag
census identical). Invariance CONFIRMED by grind; contamination flag
negative. Block-4 S-D retired: no full-span re-grind remains owed.

## Artifacts (round8/)

- `run/findings.jsonl` (16794 rows, all ENC), `run/summary.json`
  (last-slice), `run/summary_fulltier.json` (recomputed full-tier),
  `run/vectors/` (16794), `run/checkpoints/seed-*.json` (77),
  `run/cache_audit.json` (112/112), `run/cache_audit_supplement.json`
  (16794/16794), `run/counts.json`, `run/run.log`,
  `run/adv_findings.jsonl` (0 rows), `run/adv_done.json`.
- `slices.log` (11 slice transcripts + rc markers), `RUN-R8.md` (run log),
  `bin-port-r8-1524-109720` (campaign DUT, FREEZE-OK).
- `probe.py`/`probe.log` (s313 leg skipped, wall-noted), `triage_pre.py`/
  `triage_pre.log`, `triage_deep.py` (`triage_deep_full.log`),
  `census_all.py`/`census.log`, `plo_census.py`/`plo_census.log`
  (ENC split + 750/750 legs proof), `shapes.py`/`shapes.log`,
  `audit_supplement.py`/`audit_supplement.log` (16794/16794),
  `dec_triage.py` (ported, unused — zero DEC rows) + `dec_triage.log`
  (decode-0 bar check), `floor_check.py`/`floor_check.log`,
  `r7r1_confirm.py`/`r7r1_confirm.log` (29/29 flip + 470/470 census),
  `unit.log`, `portrepo-results-backup/` (restored to portrepo post-run),
  `FREEZE-HHMM.txt`.

## §5 — Delta vs R1..R7 + method notes

| round | build | ENC_DIFF | DEC rows | ADV | fail_rows |
|---|---|---|---|---|---|
| R1 smoke | pre | 924 | 924 asym | n/a | 1848 rows / 4928 cells |
| R2 full | 0454 | 30432 | 30432 asym | 12 | 60876 |
| R3 full | r3-0541 | 21040 | 1713 asym + 3272 DIFF + 3272 CROSS | 0 | 29297 |
| R4 full | M16 | 20607 | 0 | 0 | 20607 |
| R5 full | M22 | 18768 | 0 | 0 | 18772 |
| R6 full | M28c | 17731 | 0 | 0 | 17731 |
| R7 full | M36 | 16794 | 29 asym | 0 | 16823 |
| R8 full | M38 | 16794 | 0 | 0 | 16794 |

- Encoder: 16794 → 16794 (±0 EXACT in every cut: per-slice cum,
  per-selector, E1/E2a/E2b/E2c, p-lo/p-eq shapes, smallest repros,
  bo/fo census, tag census). COMP byte-match 45.2% → 45.2% EXACT.
  M38 moves nothing encoder-side, as constructed (dec-only H4).
- Decode: 29 → 0 (P0-R7R1 CLOSED: 29/29 campaign-pool flips proven +
  470/470 e00-51B census accept; no DEC_DIFF/CROSS/ROUNDTRIP/NONDET —
  refusal-free AND byte-clean).
- Adv: 0 → 0 (holds CLEAR).
- Expectation check (brief: ENC total vs R7 16794? + decode 0): ENC ✓
  (16794 EXACT), decode ✓ (ZERO rows — bar met, no Task-5 triage owed).
- Method: sliced run (7 seeds/slice + resume); per-slice summary
  `expected/skipped/verdict` are slice-relative — final full-tier
  summary_fulltier.json recomputed from 77 checkpoints + counts.json +
  findings line count (all agree: 59752 cells, 16794 rows, 0 adv).
  Tag census via oraclecache zips + manifest join (no batterycorpus
  reads except floor_check's 2 sha-validated regens — same corpus
  fullrun consumed). All 750 p<=o cells live-verified both encode tags
  + both decode legs exact (plo_census.log). All 29 R7 keys + all 470
  e00-51B shapes live-redriven on the M38 DUT (r7r1_confirm.log).

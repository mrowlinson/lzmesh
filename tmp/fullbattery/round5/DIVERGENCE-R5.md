# DIVERGENCE-R5 — full-battery round 5 triage (STAGE-6, M22 build)

## Build + campaign

- Port: `bin-port-r5-0813-75448` (frozen snapshot of `make clean && make`,
  exit 0, zero warnings; sha256 `dc32d2bb…`, 75448B, deterministic —
  identical to pre-rebuild live binary). M22 = enc u19 SHAPE-R (k-run
  rep-chain COMP at 1/5/9) + enc u20 E2a budget-split (e00 L0 S5.4
  multi-block); dec unchanged (u6p, cmp clean; u6q no-show) per brief.
  `make unit`: 569 PASS / 4 FAIL — the 4 are test_m19_m12 stale
  even-split pins (want 27/53, port emits oracle-confirmed 79B 3-block;
  test-lane-owned, oracle-refuted, NOT battery-blocking); other 15
  binaries green incl m21-shapep-suf 91/0 + m21-wrap-split 8/0.
  `make selftest` OK. Merge smoke PASS (1232 cells, 0 fail).
- Oracle: `tmp/fullbattery/oracle_probe` (stable, 04:04) + oraclecache zips.
- Harness: fullrun.py, 11x 7-seed slices + `--resume` (absolute --oracle/
  --port paths required; per-slice rc=1 verdict-FAIL is expected, chain
  continues; break only rc>=2). Sibling runs use own frozen snapshots.
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 18768 failing vectors 18768/18768 + harness per-cell input/output
  sha validation on all 59752 cells → oracle-enc cache admissible,
  campaign VALID.

## Verdict: FAIL (valid campaign)

- Full tier: cells 59752/59752, skipped 0. Adv: 180 cells, 4 findings.
  Seconds 3180.4 (sliced sum).
- Buckets: ENC_DIFF 18768; DEC_ZERO_ASYM 4 (all tier=adv, check=ADV);
  ALL other buckets 0 (ENC_ZERO_ASYM, DEC_DIFF, CROSS_FAIL,
  ROUNDTRIP_FAIL, ORACLE_BAD, NONDET, CRASH, TIMEOUT).
- Per-selector ENC_DIFF: e00 4515, e01 4771, e05 4733, e09 4749.
- Failing sizes 24..262145; all 6 input kinds affected.
- Oracle-tag census over ALL 59752 cells (oraclecache manifest+zip join):
  fail+tag01 18648, fail+tag00 120, pass+tag01 11784, pass+tag00 28584,
  pass+lone-ff 616. Port byte-matches Apple COMP on 11784/30432 COMP
  cells (38.7%, was 32.3%) plus 29200/29320 RAW/empty cells.
- No port source read (CLI only). Wall intact.

## Class E1 — ENC_DIFF, port RAW where Apple COMP (18189 cells, was 20372)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for inputs where Apple emits COMP (tag `01`). Port decodes Apple's COMP
bytes correctly (zero DEC rows on these cells) and oracle decodes port's
RAW bytes correctly — pure encoder match-finding gap, no decode impact.

Proof: 18189/18768 fails have p_len == n+6; live re-encode sample 40/40
tag `00` with byte-exact stored form. Oracle tag 01 on all 18189
(18648 tag01 fails minus 459 E2b packing cells = 18189). Clean cells
(no ENC row) are byte-identical by harness ENC-check semantics.

Smallest repros (vectors/):
- e00: `s01-n000043-zeros` n=43 (Apple 44B COMP vs port 49B RAW) — UNCHANGED.
- e01/e05/e09: `s14-n000024-runs-v1` n=24 (Apple 25B COMP vs port 30B
  RAW). R4's smallest (`s03-n000024-runs`) now PASSES via SHAPE-R; s14
  (different run texture) is the new floor witness.

Spec clauses (SPECFINAL-v2):
- S5.3 TIER-1/TIER-2 — port takes RAW where D>fo / outpos<=n gates demand COMP.
- S5.2 — conformance is byte-compare vs Apple per cell: 18189 cells differ here.
- S3.13 — boundary pairs: fresh-22 + E00-flip n=43 shape still open at e00.
- S2.3 — COMP header shape the port fails to emit on these cells.
- S5.9 — non-identical encoder MUST NOT gate conformance on byte-identity.
- P-E1..P-E10 (byte-identity encoder MUSTs) unmet on these COMP cells.

## Class E2a — e00 missed multi-block split: ZERO cells (was 234 — CLOSED)

u20 budget-split closed this class: zero e00 p<o cells (full p<o census:
all 579 are e01/e05/e09), R4's o53/o79-vs-p27 shapes absent. E2a count
234 → 0. Clauses now SATISFIED on battery: S5.4/S5.4c (tok pre-check,
tail race), S2.8 (block walk/totals), P-E2.

## Class E2b — ENC_DIFF, both COMP, different packing (459 cells, was 1)

Shape: e01/e05/e09 only (155/152/152), sizes n=30..9504, all p<o with
firstdiff@5 (bo field). Port SHAPE-R COMP runs tighter headers than
Apple: port bo=fo=16 vs oracle bo=fo=24 (port takes the rep-chain match
earlier, fewer leading literals). Example: `s00-n000039-runs` e01
(n=39, data 32x`23` + run): oracle 35B (ds39 bo24 fo24) vs port 27B
(ds39 bo16 fo16, modes 0x40). All 459 decode exactly on BOTH sides
(port-dec-oracle 459/459 + oracle-dec-port 459/459): byte-identity gap
only (take-point delta), no replay impact.

Clauses: S5.5 (mode tests), S5.6 (pads), S2.3/S2.5, P-E3/P-E4; take-point
arbitration is S5.7/S5.8 parse-row territory (cf. M21 p31e01 L1 note).

## Class E2c — ENC_DIFF, port COMP where Apple RAW (120 cells, NEW)

Shape: e01/e05/e09 only (40/40/40), sizes n=24..37, oracle RAW (o=n+6,
tag `00`) vs port SHAPE-R COMP (tag `01`), firstdiff@0. Example:
`s03-n000029-runs-v1` all of e01/e05/e09 (n=29: 10x`35`+10x`0d`+9x`45`):
oracle 35B RAW vs port 27B COMP (ds29 bo16 fo16, modes 0x40). Smallest
failing cells overall (`s08-n000024-runs-v1` n=24, o30/p25). All 120
decode exactly on BOTH sides: superset emission (G8-class, predicted by
merge M22 T5: "4x8 n32 flips while oracle stays RAW38"). Root-cause
class: port emits COMP below Apple's TIER-1 (D>fo) / TIER-2
(outpos<=n) keep gates — encoder take floor, not a decoder defect.

Clauses: S5.3 (TIER-1 D>fo strict, D==fo->RAW; TIER-2 outpos<=n),
S5.2, S5.9, P-E1.

## Class D — decode: ZERO divergences on full tier (holds vs R4)

- DEC_A (port decodes Apple bytes incl all COMP): all 59752 cells agree,
  zero DEC_ZERO_ASYM / DEC_DIFF / CROSS_FAIL.
- DEC_P (oracle decodes port bytes): zero rows.
- ROUNDTRIP (both self-roundtrips): zero rows. DETERM (port re-encodes):
  zero NONDET rows → S5.1 determinism holds on all cells.
- Clauses still SATISFIED: S1.4 (shared decoder), S2.1/S4.3 (COMP replay
  path), S4.4/S4.8, P-D2/P-D3/P-D4.

## Class A — adversarial: 4 over-accepts (REGRESSION vs R4 adv-0)

Vector: `dec-s313-maxlen` (own run/vectors/, 27B, identical all sels):
tag01 ds16777216 bo16 fo16, lit `41` tok `07` len `ff ff ff ff ff`,
modes 0x0009 t1/l5/lit1/d0, END. tok07 = rep0 + len-short 7 (rep
escape) → extra 255 → u32 0xFFFFFFFF → match_code+2 wraps u32.
Oracle (DECODE_SIZE=16778240): rc=10 refused, 0B. Port: rc=0,
16777216B all-`41`, sha `e6c907c2…` = S2.7 min2-ACCEPT bytes exactly.
Class: port OVER-ACCEPTS (saturate-where-Apple-rejects) a u32-wrap
match_len forge — output-plausible (clamp-to-ds render of wrapped len)
but conformance-wrong. New vs R4 (adv was 0/180 on M16); dec changed
M16→M22 via u6k (M17) + u6p match_len-saturate-on-wrap (M21) — u6p is
the prime suspect (correlation; source not read). Dec-lane-owned.

Clauses: S3.10 (match_length = match_code+2; lenbytes ff→u32 chain —
wrap MUST refuse per Apple behavior), S4.3 C16 (len decode before any
copy — the wrap fails the gate), P-D3. Note S6.3's ACCEPT-on-wrap rules
cover DISTANCE suffix (sb29+); LENGTH mc+2 wrap has no accept rule —
Apple refuses, port must too.

## Artifacts (round5/)

- `run/findings.jsonl` (18772 rows), `run/summary.json` (recomputed
  full-tier), `run/vectors/` (18772), `run/checkpoints/seed-*.json` (77),
  `run/cache_audit.json` (112/112), `run/cache_audit_supplement.json`
  (18768/18768), `run/counts.json`, `run/run.log`, `run/adv_findings.jsonl`
  (4 rows), `run/adv_done.json`.
- `slices.log` (11 slice transcripts + rc markers), `bin-port-r5-0813-75448`
  (+`bin-lib-r5-0813-57664.a`): exact binaries.
- `FLUSH.md`, `probe.py`/`probe.log` (36 cells), `triage_pre.py`/
  `triage_pre.log`, `triage_deep.py` (`triage_deep_full.log`),
  `census_all.py`/`census.log`, `plo_census.log` (full 579 tag-pair census
  + both-legs decode proof), `audit_supplement.py`, `rebuild.log`,
  `unit.log`, `portrepo-results-backup/` (restored to portrepo post-clean).

## §5 — Delta vs R1/R2/R3/R4 + method notes

| round | build | ENC_DIFF | DEC rows | ADV | fail_rows |
|---|---|---|---|---|---|
| R1 smoke | pre | 924 | 924 asym | n/a | 1848 rows / 4928 cells |
| R2 full | 0454 | 30432 | 30432 asym | 12 | 60876 |
| R3 full | r3-0541 | 21040 | 1713 asym + 3272 DIFF + 3272 CROSS | 0 | 29297 |
| R4 full | M16 | 20607 | 0 | 0 | 20607 |
| R5 full | M22 | 18768 | 0 | 4 | 18772 |

- Encoder: 20607 → 18768 (-1839). Composition: E1 20372→18189 (-2183,
  SHAPE-R/SHAPE-P-SUF conversions), E2a 234→0 (-234, CLOSED by u20),
  E2b 1→459 (+458, SHAPE-R take-point packing deltas), E2c 0→120 (+120,
  SHAPE-R superset below TIER gates). Check: 18189+0+459+120 = 18768.
  COMP byte-match rate 9825/30432 (32.3%) → 11784/30432 (38.7%).
- Per-selector ENC deltas: e00 4749→4515 (-234, exactly E2a), e01
  5306→4771 (-535), e05 5268→4733 (-535), e09 5284→4749 (-535).
- Decode: full-tier ZERO holds (R4→R5). No DEC_DIFF/CROSS/ROUNDTRIP/
  NONDET anywhere.
- Adv: 0 → 4 (s313-maxlen over-accept, u6p-suspect, dec-lane-owned).
  Full-tier decode unaffected (forge-only shape, no battery cell hits it).
- Method: sliced run (7 seeds/slice + resume); per-slice summary
  `expected/skipped/verdict` are slice-relative in slices.log — final
  full-tier summary.json recomputed from 77 checkpoints + counts.json +
  findings line count (all agree: 59752 cells, 18768 full-tier rows + 4
  adv). Tag census via oraclecache zips + manifest join (no batterycorpus
  reads). All p<o cells live-verified both encode tags + both decode
  legs exact (plo_census.log).

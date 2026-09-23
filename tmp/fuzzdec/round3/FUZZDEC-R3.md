# FUZZDEC-R3 — decode differential fuzz, round 3 (STAGE-6 VERIFY)

Verdict: **FAIL (narrow)** — MTF silent-corruption gate LIFTED (valid-DIFF
61 -> 0, mut-DIFF 620 -> 5), but the non-MTF expansion-5 persists
byte-identical incl. the 49B -> 1.5GB over-expansion, plus unchanged
asym (131+1475) and reverse (16) remainders. Zero crashes, zero
timeouts, zero nondeterminism.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream checks
(109,760 pairs), ~223k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round3/bin/port_cli.frozen`, sha256
  `e27a08c493ff9393b0d48a1faf444aa7d600e7af382febe8db0e89ca96936d78`
  (`make -B port_cli` clean, zero warnings, built 06:05; round5 merge
  MERGE-M15: dec-u6i MTF dedup + u6j D-B7 scratch ceiling + enc-u14 no-op).
- Oracle: `round3/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2 frozen oracle — fresh clang build b17dd4b2
  differed, so R2 bytes pinned; oracle constant across R2->R3 by
  construction, any delta is port-only).
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1/R2).
- MTF preview: R2 61 now-DIFF valid rows redriven vs frozen R3 pair
  BEFORE the campaign: 61/61 both-ok-equal.

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r3.py` (md5-identical to R2's
`decfuzz_r2.py`; stable sha256 seeds => mutant bytes reproducible run
to run — confirmed: all 5 residual rows carry identical mut_sha across
R2/R3), muts=48, layers=1, DECODE_SIZE=raw_len+1024, timeout=60,
8 workers. Per-shard summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 187 | ZA 184 / DIFF 1 / REV 2 | 49.0 | FAIL |
| 01 | 280 | 13440 | 193 | ZA 192 / DIFF 0 / REV 1 | 48.4 | FAIL |
| 02 | 280 | 13440 | 201 | ZA 194 / DIFF 1 / REV 6 | 46.9 | FAIL |
| 03 | 280 | 13440 | 228 | ZA 224 / DIFF 1 / REV 3 | 58.2 | FAIL |
| 04 | 280 | 13440 | 209 | ZA 206 / DIFF 1 / REV 2 | 49.5 | FAIL |
| 05 | 280 | 13440 | 159 | ZA 157 / DIFF 1 / REV 1 | 50.9 | FAIL |
| 06 | 280 | 13440 | 186 | ZA 186 / DIFF 0 / REV 0 | 55.4 | FAIL |
| 07 | 280 | 13440 | 264 | ZA 263 / DIFF 0 / REV 1 | 50.0 | FAIL |
| TOTAL | 2240 | 107520 | 1627 | ZA 1606 / DIFF 5 / REV 16 | 408.4 | FAIL |

Fuzz compute 408.4 s (~6.8 min). Full (non-sampled) denominators:
both-ok-equal 26,591, both-refused 81,542, rechecks 1,627 (every finding
re-driven; flips would file NONDET — 0 seen).
Child execs: 219,520 campaign + 3,254 rechecks + 122 MTF-preview redrive
+ ~20 smoke/giant/repro runs = **~223k**.

## Round2 -> Round3 delta

| class | R2 | R3 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 131 | 131 | 0 rows (SETS identical) |
| DEC_ZERO_ASYM / DEC_MUT | 1,475 | 1,475 | 0 rows (SETS identical) |
| DEC_DIFF / DEC_VALID | 61 | 0 | -100% (gate LIFTED) |
| DEC_DIFF / DEC_MUT | 620 | 5 | -99.2% (residual = expansion-5) |
| REVERSE_ASYM (any) | 16 | 16 | 0 rows (SETS identical) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 25,915 | 26,591 | +676 = 61 valid + 615 mut, exact |
| both-refused (agree) | 81,542 | 81,542 | UNCHANGED to the row |

Row-identity method: keys (shard,input,selector,mut_idx) compared R2 vs
R3 findings — ZA 0 added/0 removed, REV 0/0. The 5 residual DIFFs match
their R2 rows on mutant bytes (mut_sha) AND byte-level detail (olen,
plen, o_sha, p_sha) — simultaneously proving stable-seed reproducibility
and that the merge touched exactly the MTF class.

DIFF61 prediction scorecard: 5/5 — valid-61->equal (61/61); mut-620
large drop to non-zero residual (620->5); expansion-5 persist (5/5
byte-identical); reverse-16 persist (16/16 row-identical); asym
~unchanged (exactly unchanged).

## Triage — remaining classes

1. `DEC_DIFF / DEC_MUT`: **5 rows = R2 expansion-5, byte-identical**.
   Port plen exceeds DECODE_SIZE with rc=0 (missing cap clamp; oracle
   clamps at DECODE_SIZE). All re-verified; giant byte-stable over 3
   fresh runs (full sha256 match, sha16 4b00c0c64f017aaa):
   - 49B mutant (s07-n512-period e05 m40) -> **1,526,727,168 B** (R3R1)
   - 27B mutant (s05-n513-run e09 m20) -> 67,113,473 B
   - 27B mutant (s00-n4097-period e09 m20) -> 33,558,529 B
   - 27B mutant (s10-n1000-run e05 m38) -> 263,144 B
   - 27B mutant (s09-n16384-run e05 m2) -> 24,576 B (R3R2)
   Spec: S4.5 short-dst MUST return cap + prefix; S4.4 MATCH overhang
   truncate. Own fix, P0, blocks promotion (unbounded write).
2. `DEC_ZERO_ASYM / DEC_VALID`: **131 rows, set-identical to R2**
   (e01 49 / e05 41 / e09 41 per R2 shapes; e00 fully closed).
3. `DEC_ZERO_ASYM / DEC_MUT`: **1,475 rows, set-identical to R2**.
4. `REVERSE_ASYM / DEC_MUT`: **16 rows, set-identical to R2** (zero valid).

Zero rows: DEC_DIFF/DEC_VALID, CRASH, TIMEOUT, NONDET, ORACLE_BAD.
No valid-row reverse asymmetry. No NEW classes introduced by the merge
(merger u6j/u14 deltas produce zero observable decode changes on
109,760 pairs).

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R3R1 | GIANT mut s07-n512-period e05 byte4 m40 | 512 | 49 | ok 1536B | ok 1,526,727,168B stable 3x |
| R3R2 | EXPANSION-SM mut s09-n16384-run e05 bit3 m2 | 16384 | 27 | ok 17408B | ok 24,576B |
| R3R3 | ASYM valid s01-n33-period e01 | 33 | 24 | ok 33B | refused |
| R3R4 | ASYM mut s00-n129-period e01 byte4 m40 | 129 | 23 | ok 129B | refused |
| R3R5 | REVERSE mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok |

(CLOSED, no repro filed: R2R1 diff-valid s05-n4096-sparse e05 — now
both-ok-equal with 60 siblings; see redrive_diff61_preview 61/61.)

Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R3: FAIL (narrow) — 107,520 execs, DIFF 681 -> 5, 5 repros,
0 crashes.** The u6i MTF fix is PROVEN: silent corruption on valid
streams is gone (61/61 equal), MTF-carried mutant diffs are gone
(615/615), and nothing else moved (ZA/REV sets row-identical, no new
classes). Do not promote yet: the expansion-5 missing-cap bug
(49B -> 1.5GB rc=0) is an unbounded-write gate, P0.

## Lane action

- P0: missing output cap (R3R1 49B->1.5GB + 4 siblings; S4.5/S4.4).
- P1: asym remainder (R3R3/R3R4; row-identical to R2) + reverse
  leniency (R3R5; row-identical to R2).
- Process: rerun this exact sweep (pools + `decfuzz_r3.py`, freeze new
  HEAD the same way, keep oracle pinned) after the cap fix; stable
  seeds make mutant bytes reproducible run to run.

## File inventory (tmp/fuzzdec/round3/)

FUZZDEC-R3.md, FLUSH1-wait.md, FLUSH2-freeze.md, FLUSH3-campaign.md,
FLUSH4-triage.md, campaign.log, decfuzz_r3.py, aggregate_r3.py,
redrive_closure_r3.py, mk_repros_r3.py, redrive_diff61_preview.py,
bin/ (port_cli.frozen e27a08c4 + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta), repros/
(5 .bin + .meta + manifest).

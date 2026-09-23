# FUZZDEC-R2 — decode differential fuzz, round 2 (STAGE-6 VERIFY)

Verdict: **FAIL** — refusal asymmetry mostly closed, but fix exposed 2 NEW
divergence classes (silent byte-diffs + reverse asymmetry), incl. a
deterministic 1.5 GB over-expansion from a 49-byte mutant.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream checks
(109,760 pairs), ~228k child-process execs. Zero crashes, zero timeouts,
zero nondeterminism.

## DUT identity (what was actually tested)

- Port DUT: `round2/bin/port_cli.frozen`, sha256
  `e362a6d8726527ba59d283b30d392e49f1ff260c2c679e163003b7f5a819eabd`
  (`make -B port_cli` clean, zero warnings, built 05:41:13; round3 merge:
  dec u6b fetch-chain + u6h Huffman/suffix).
- Oracle: `round2/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (in-lane portrepo build; R1 used fuzzharness probe `60080c8a...`, a
  forbidden lane — NOT read. Equivalence spot-check: R1 R1/R2/R3 repros
  all oracle-ok at 33/33/255B here, matching the R1 report exactly.)
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1).
- R1 repros vs new DUT: R1/R2/R3 all port-ok now, bytes EQUAL to oracle.

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r2.py` (self-contained; 18-op rotation
reconstructed slot-for-slot from R1 in-lane findings, muts=48, layers=1,
DECODE_SIZE=raw_len+1024, timeout=60, 8 workers). Per-shard checkpoints
in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 308 | ZA 184 / DIFF 122 / REV 2 | 82.7 | FAIL |
| 01 | 280 | 13440 | 274 | ZA 192 / DIFF 81 / REV 1 | 70.4 | FAIL |
| 02 | 280 | 13440 | 271 | ZA 194 / DIFF 71 / REV 6 | 52.4 | FAIL |
| 03 | 280 | 13440 | 320 | ZA 224 / DIFF 93 / REV 3 | 61.2 | FAIL |
| 04 | 280 | 13440 | 275 | ZA 206 / DIFF 67 / REV 2 | 47.0 | FAIL |
| 05 | 280 | 13440 | 294 | ZA 157 / DIFF 136 / REV 1 | 45.4 | FAIL |
| 06 | 280 | 13440 | 253 | ZA 186 / DIFF 67 / REV 0 | 49.5 | FAIL |
| 07 | 280 | 13440 | 308 | ZA 263 / DIFF 44 / REV 1 | 44.6 | FAIL |
| TOTAL | 2240 | 107520 | 2303 | ZA 1606 / DIFF 681 / REV 16 | 453.2 | FAIL |

Fuzz compute 453.2 s (~7.6 min). Full (non-sampled) denominators:
both-ok-equal 25,915, both-refused 81,542, rechecks 2,303 (every finding
re-driven; flips would file NONDET — 0 seen).
Child execs: 219,520 campaign + 4,606 rechecks + 1,974 closure redrive +
~1,200 smoke/probe/repro/confirm runs = **~228k**.

## Round1 -> Round2 delta

| class | R1 | R2 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 1,179 (52.6%) | 131 (5.8%) | -89% rows |
| DEC_ZERO_ASYM / DEC_MUT | 11,500 (10.7%) | 1,475 (1.37%) | -87% rows |
| DEC_DIFF (any) | 0 | 681 (61 valid + 620 mut) | NEW |
| REVERSE_ASYM (any) | 0 | 16 (all mut) | NEW |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | ~14.4k (extrapolated) | 25,915 (exact) | +80% |

Valid-row closure of the R1 asym set (1,179 rows, exact, same bytes):
**987 both-ok-equal** (83.7%, each re-driven vs frozen pair in
`redrive_closure.py`, 987/987 byte-identical) + 131 still refused (11.1%)
+ 61 now silent-diff (5.2%). Mutant bytes differ between rounds (R2
reimplemented op semantics black-box; rotation names/slots identical),
so mutant closure is a rate comparison, not per-row.

## Triage — remaining/new classes

1. `DEC_DIFF / DEC_VALID`: **61 rows**. Attribution via pool raw_sha:
   **61/61 oracle output == raw input, port output same length but wrong
   bytes** — port silently corrupts. Shape: ONLY selectors e05/e09, raw
   sizes >= 1024 (1024/1025/4095/4096/4097/9999/16384/65536). No e00/e01,
   no small streams.
2. `DEC_DIFF / DEC_MUT`: **620 rows**. Shape: e05 (319) / e09 (301) ONLY;
   ops append_garbage 183, dup_concat 183, bit1 100, byte1 69, swap2 61,
   bit3 18, byte4 6 (carried by mutants of class-1 streams); raw mostly
   >= 1024. Sub-class — **unbounded expansion**: 5 rows where port plen
   exceeds DECODE_SIZE with rc=0, all bit3/byte4 single-point mutants,
   all re-verified byte-stable over 3 runs:
   - 49B mutant (s07-n512-period e05 m40) -> **1,526,727,168 B** (sha16
     4b00c0c64f017aaa), oracle olen=1536 (== DECODE_SIZE)
   - 27B mutant (s05-n513-run e09 m20) -> 67,113,473 B, oracle 1537
   - 27B mutant (s00-n4097-period e09 m20) -> 33,558,529 B, oracle 5121
   - 27B mutant (s10-n1000-run e05 m38) -> 263,144 B, oracle 2024
   - 27B mutant (s09-n16384-run e05 m2) -> 24,576 B, oracle 17408
   (Oracle olen == DECODE_SIZE exactly on all 5 — Apple-side behavior,
   flagged, out of port-lane scope. The other 615 mut-diffs have
   oracle olen == raw.)
3. `REVERSE_ASYM / DEC_MUT`: **16 rows**, all mutants, zero valid. Shape:
   same-length single-point ops only (swap2 6, bit1 3, byte1 4, bit3 2,
   byte4 1); selectors e00 8 / e01 3 / e05 3 / e09 2. Port accepts where
   Apple refuses — new decoder is lenient on some corrupt cells.
4. `DEC_ZERO_ASYM / DEC_VALID`: **131 rows** (remainder). Shape: e00 ZERO
   (fully closed); e01 49 / e05 41 / e09 41; raw sizes 31..65536 (all
   raw < 31 closed, incl. every empty/tiny stream).
5. `DEC_ZERO_ASYM / DEC_MUT`: **1,475 rows** (remainder). Shape: same 8
   ops as R1 (append_garbage 393, dup_concat 393, bit1 185, byte1 180,
   bit3 112, swap2 108, byte4 97, splice_ins 7); selectors e01 433 /
   e05 392 / e09 362 / e00 288.

Zero rows: CRASH, TIMEOUT, NONDET, ORACLE_BAD. No valid-row reverse
asymmetry.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R2R1 | DIFF valid s05-n4096-sparse e05 | 4096 | 239 | ok 4096B == raw | ok 4096B WRONG |
| R2R2 | DIFF mut s00-n4097-period e09 bit3 m20 | 4097 | 27 | ok 5121B | ok 33,558,529B |
| R2R3 | ASYM valid s01-n33-period e01 | 33 | 24 | ok 33B | refused |
| R2R4 | ASYM mut s00-n129-period e01 byte4 m40 | 129 | 23 | ok 129B | refused |
| R2R5 | REVERSE mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok |
| R2R6 | GIANT mut s07-n512-period e05 byte4 m40 | 512 | 49 | ok 1536B | ok 1,526,727,168B stable 3x |

Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Harness fidelity notes (comparability to R1)

- Same pools (R1 `shardNN.pool.jsonl` bytes), same rotation order
  (idx%18 -> append_garbage, bit1, bit3, byte1, byte4, dup_concat,
  empty, ff_fill, head_cut, onebyte, prepend_garbage, splice_del,
  splice_ins, swap2, trunc1, truncN, trunc_half, zeros), same muts=48,
  layers=1, DECODE_SIZE, timeout.
- Op SEMANTICS reimplemented black-box (length relationships checked
  against R1 finding samples); mutant bytes differ from R1. R1
  `decode_fuzz.py`/fuzzharness lane never touched (wall).
- R2 seeding is stable (sha256 of input|sel|idx); R1 used salted
  `hash()`. R2 vectors + metas saved per finding as in R1.
- Oracle probe binary differs from R1 (see DUT identity); behavior
  cross-checked on R1 repros (3/3 match) and implicitly by 61/61
  oracle==raw diff attributions (oracle reproduces inputs exactly).

## Verdict

**FUZZDEC-R2: FAIL — 107,520 execs, 5 classes (1 shrunk, 2 NEW),
6 repros, 0 crashes.**
DEC_ZERO_ASYM closure: valid 52.6% -> 5.8% refused, mutant 10.7% ->
1.37%. Fix is real but incomplete (131+1,475 refusals) and introduced
silent corruption (681 diffs, all port-wrong incl. 5 unbounded
expansions to 24KB..1.5GB) plus 16 reverse-asymmetry leniency cells.
Do not promote: DIFF-on-valid is a data-corruption gate.

## Lane action

- P0: silent corruption on e05/e09 comp streams (R2R1, 239B) + missing
  output bound (R2R6, 49B -> 1.5GB rc=0).
- P1: asym remainder (R2R3/R2R4; e01-heavy, e00 clean) + reverse
  leniency (R2R5; e00-heavy).
- Process: rerun this exact sweep (pools + `decfuzz_r2.py`, freeze new
  HEAD the same way) after the decoder fix; stable seeds make mutant
  bytes reproducible run to run.

## File inventory (tmp/fuzzdec/round2/)

FUZZDEC-R2.md, FLUSH1-read.md, FLUSH2-freeze.md, FLUSH3-campaign.md,
FLUSH4-triage.md, campaign.log, decfuzz_r2.py, aggregate_r2.py,
redrive_closure.py, mk_repros_r2.py, bin/ (port_cli.frozen e362a6d8 +
oracle_probe.frozen 5bd4fef5), shard00-07/ (findings.jsonl,
summary.json, vectors/ + .meta), repros/ (6 .bin + .meta + manifest).

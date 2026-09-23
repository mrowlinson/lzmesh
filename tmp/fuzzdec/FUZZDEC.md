# FUZZDEC — decode differential fuzz verdict (STAGE-6)

Verdict: **FAIL** — 1 systematic divergence class, massively replicated.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream checks,
~256k child-process execs (estimate, see below). Zero crashes, zero timeouts,
zero byte-diffs, zero reverse-asymmetry.

## DUT identity (what was actually tested)

- Port DUT: `bin/port_cli.frozen`, sha256
  `f1169ae273b2baa8d4a5cd10d0fe08518a5a31ac896907c9db8796a4a3d79bdb`
  (snapshot of portrepo/port_cli built 04:26:11; snapshot immunizes the
  campaign against concurrent lane rebuilds — two happened, see Incidents).
- Oracle: fuzzharness/oracle_probe, sha256
  `60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d`
  (Apple lib via dlopen, default ORACLE_LIB).
- Rebuild check (a): `make -B port_cli` clean, zero warnings, both CLIs
  smoke-tested (enc e05 of "test" -> 10 bytes each side) before campaign.
- Freshness: live port_cli rebuilt again 04:58:07 (sha `ceec549f...`);
  all 3 repros re-driven vs new HEAD -> still refused (rc=10 x3).
  Class persists at HEAD. Rerun full campaign after decoder fix lands.

## Campaign (b)

8 shards, harness `decode_fuzz.py` defaults (layers=1, timeout=60,
dec_size=raw_len with harness +1024 slack), DUT argv frozen. Per-shard
checkpoints (flush per ~13.4k).

| shard | seeds | pool | mutants | findings | bucket | sec | verdict |
|---|---|---|---|---|---|---|---|
| 00 | 0-1 | 280 | 13440 | 1550 | DEC_ZERO_ASYM | 309.7 | FAIL |
| 01 | 2-3 | 280 | 13440 | 1513 | DEC_ZERO_ASYM | 161.5 | FAIL |
| 02 | 4-5 | 280 | 13440 | 1536 | DEC_ZERO_ASYM | 254.6 | FAIL |
| 03 | 6-7 | 280 | 13440 | 1641 | DEC_ZERO_ASYM | 210.4 | FAIL |
| 04 | 8-9 | 280 | 13440 | 1660 | DEC_ZERO_ASYM | 164.3 | FAIL |
| 05 | 10-11 | 280 | 13440 | 1625 | DEC_ZERO_ASYM | 176.8 | FAIL |
| 06 | 12-13 | 280 | 13440 | 1574 | DEC_ZERO_ASYM | 183.9 | FAIL |
| 07 | 14-15 | 280 | 13440 | 1580 | DEC_ZERO_ASYM | 173.7 | FAIL |
| TOTAL | 0-15 | 2240 | 107520 | 12679 | — | 1634.9 | FAIL |

Fuzz compute 1634.9 s (~27 min, inside 40-min run box; wall longer — storm
contention forced sequential shards plus incident triage, see Incidents).
Per-shard evidence: `shardNN/` (findings.jsonl, summary.json, vectors/ +
.meta) and `shardNN.pool.jsonl` (valid-stream corpus, oracle bytes).

Coverage: seeds 0-15; 35 sizes (0..65536); 6 input patterns;
selectors e00,e01,e05,e09; 18 mut ops in idx%18 rotation at muts=48
(each op >=2x per pool row); layers=1 (single-op, minimal repros).

Subprocess execs (estimate): per mutant 2 + 2 iff both-ok-equal (sampled
rate 13.4%) -> ~243.9k; valid rows 2240 x (2 + 2 x 47.4% agree-ok) -> ~6.6k;
pool oracle-enc 2,240; sampled-denominator run 3,840; repro verifies ~70.
Total ~256k. (Superseded bench/matrix/probe/mixed runs add ~40k, excluded.)

## Triage (c) — unique divergence classes

Exactly ONE class, single direction, two checks:

1. `DEC_ZERO_ASYM / DEC_VALID / oracle=ok / port=refused`: **1,179 rows**
   (52.6% of valid Apple streams refused by port; uniform across selectors).
2. `DEC_ZERO_ASYM / DEC_MUT / oracle=ok / port=refused`: **11,500 rows**
   (mutants Apple accepts, port refuses).

Zero rows in every other bucket: DEC_DIFF 0, CRASH 0, TIMEOUT 0, NONDET 0,
ORACLE_BAD 0, and zero reverse asymmetry (port never accepts where Apple
refuses). Black-box characterization: port refuses all compressed
(comp-block) streams regardless of dec_size/selector, accepts raw-block
streams; port's own encodes decode fine both sides. Finding-op histogram
(DEC_MUT): append_garbage 3537, dup_concat 3537, bit1 1472, byte1 1206,
swap2 776, bit3 570, byte4 359, splice_ins 43 — truncating/emptying ops
absent (both sides refuse -> agreement).

Agreement strength: sampled 1,920-mutant denominator run
(sampled_outcomes.py): both-ok-equal 13.4% (~14.4k extrapolated), both
ok-DIFF 0, both-refused 76.1%, reverse-asym 0, crash 0. Every both-accept
case byte-identical, determinism rechecks clean. When port accepts, bytes
match Apple; it just refuses half the corpus.

Smallest repros (live-verified vs frozen DUT + oracle; `repros/`):

| id | file | raw | len | oracle | port |
|---|---|---|---|---|---|
| R1 | R1-valid-s00-n33-run-0xe00-valid.bin | 33 | 23 | ok 33B | refused |
| R2 | R2-mutant-s00-n33-run-0xe00-swap2.bin | 33 | 23 | ok 33B | refused |
| R3 | R3-splice_ins-s04-n255-run-0xe09-splice_ins.bin | 255 | 24 | ok 255B | refused |

R1 stream sha16 `1cb327b0df62659b`, head
`01210000000c000c0059c01d49000100010021000000ff`.
R2 swap2 hit equal bytes, mutant == R1 bytes (still valid class witness).
R3 insertion tolerated by Apple (only 43 splice_ins findings campaign-wide).
`repros/manifest.json` holds provenance + regen recipes (pool shard/seed).
Re-verify: `DECODE_SIZE=$((RAW+1024)) <cli> dec <sel> < file` exit 0 vs 10.

Crash log: `crash.log` — 0 real crashes. (62 spawn-fail rows in quarantined
shard00.mixed were a mid-run lane relink, invalidated 62/62 PASS.)

## Incidents (storm-aware notes)

- 04:26:10 lane relinked port_cli mid-shard -> first shard00 mixed two
  binaries + 62 spawn-fail artifacts. Quarantined to `shard00.mixed/`
  (excluded from verdict), DUT frozen, shard00 re-ran clean.
- Subagent fan-out rejected (root 8/8 busy), shell `&` blocked on this
  host -> shards ran sequentially; per-shard summaries are the flush
  checkpoints. Wall rate varied 43-83 mutants/s with storm contention.
- `bench/`, `validmatrix/`, `probe_valid.py` predate the freeze (old DUT
  build) — superseded, kept for provenance, excluded from verdict.

## Verdict (d)

**FUZZDEC: FAIL — 107,520 execs, 1 class (refusal asymmetry, oracle-ok /
port-refused), 3 repros (R1/R2/R3), 0 crashes, 0 diffs.**
Decoder premise "complete" is false for this snapshot: port refuses 52.6%
of valid Apple streams (all compressed ones). No memory-safety or silent-
corruption signal: 0 DEC_DIFF over ~14.4k both-accept agreements.

## Unresolved / open items

- None for fuzzdec itself (target met, classes triaged, repros verified).
- Lane action: decoder comp-block gap (per-cell reports available in any
  shard findings.jsonl: input + selector + oracle build id).
- Process: rerun this exact 8-shard sweep (frozen new HEAD same way) after
  decoder fix; pool files make it a `--pool-load` rerun.

## File inventory (tmp/fuzzdec/)

FUZZDEC.md, campaign.log, crash.log, aggregate.py, sampled_outcomes.py,
mk_repros.py, mk_artifact_manifest.py, probe_valid.py (superseded),
bin/port_cli.frozen (DUT snapshot + sha above), shard00-07/ + .pool.jsonl,
shard00.mixed/ + .pool (quarantined), repros/ (3 .bin + .meta + manifest),
repro_artifact/ (62-case invalidation + out/summary PASS), bench/,
validmatrix/ (superseded).

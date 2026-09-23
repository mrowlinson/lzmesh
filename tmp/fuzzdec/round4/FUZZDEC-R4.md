# FUZZDEC-R4 — decode differential fuzz, round 4 (STAGE-6 VERIFY)

Verdict: **FAIL (regression)** — M17 closed its targets (expansion-5
GONE 5/5, all 131 valid-ZA GONE, 8/16 REV closed) but introduced two
big new mutant classes: TRUNC-1024 (2,698 rows: port emits exactly
1024B prefix where oracle emits full output) and REV-1968 (1,968
new rows: port accepts mutants the oracle refuses). Zero crashes,
zero timeouts, zero nondeterminism, zero valid-row findings.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~238k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round4/bin/port_cli.frozen`, sha256
  `95aeac3f90691791197ed7c8860342b71048d20a280ae401842fd2f690798bc7`
  (`make -B port_cli` clean, zero warnings, built 06:52; MERGE-M17:
  dec-u6k EXP cap/underflow guards + REV-C21 loop-top FAIL +
  port_cli cap=min(walk,env)). Reproducible: post-rebuild bytes =
  pre-rebuild tree binary; differs from R3 e27a08c4 as expected.
- Oracle: `round4/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2/R3 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin this round. Oracle constant
  R2->R3->R4 by construction, any delta is port-only).
- Build version: DECISIONS.md md5 818de9ce at freeze (M17 landed;
  M18 "IN PROGRESS flush-1", enc-side only). src mtimes: dec 06:34
  / cli 06:35 (M17) / enc 06:50 (tree-newer, unmerged per
  DECISIONS; campaign exercises `dec` only — immaterial).
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1/R2/R3).
- Previews BEFORE campaign (21 R3 rows vs frozen R4 pair):
  expansion-5 5/5 both-ok-equal; REV-16 split 8 both-refused (all
  non-e00) / 8 still-REV (all e00, plen==raw).

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r4.py` (md5 628aef4e identical to
R2/R3; stable sha256 seeds => mutant bytes reproducible run to
run — confirmed: 570/570 carried mut rows byte-identical, 0 moved),
muts=48, layers=1, DECODE_SIZE=raw_len+1024, timeout=60/120,
8 workers. Per-shard summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 644 | REV 253 / ZA 55 / DIFF 336 | 47.7 | FAIL |
| 01 | 280 | 13440 | 626 | REV 233 / ZA 55 / DIFF 338 | 48.0 | FAIL |
| 02 | 280 | 13440 | 635 | REV 250 / ZA 47 / DIFF 338 | 54.1 | FAIL |
| 03 | 280 | 13440 | 665 | REV 266 / ZA 62 / DIFF 337 | 50.2 | FAIL |
| 04 | 280 | 13440 | 633 | REV 233 / ZA 61 / DIFF 339 | 50.8 | FAIL |
| 05 | 280 | 13440 | 621 | REV 250 / ZA 35 / DIFF 336 | 49.6 | FAIL |
| 06 | 280 | 13440 | 636 | REV 252 / ZA 47 / DIFF 337 | 45.1 | FAIL |
| 07 | 280 | 13440 | 631 | REV 239 / ZA 55 / DIFF 337 | 42.3 | FAIL |
| TOTAL | 2240 | 107520 | 5091 | REV 1976 / ZA 417 / DIFF 2698 | 387.8 | FAIL |

Fuzz compute 387.8 s (~6.5 min). Full (non-sampled) denominators:
both-ok-equal 25,087, both-refused 79,582, rechecks 5,091 (every
finding re-driven; flips would file NONDET — 0 seen).
Sanity: 25087+79582+5091 = 109,760 exact.
Child execs: 219,520 campaign + 10,182 rechecks + 42 preview +
2,114 closure + 4,232 char + 1,976 revprobe + ~340 repro/probe/hand
= **~238.4k**.

## Round3 -> Round4 delta

| class | R3 | R4 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 131 | 0 | -100% (ALL now both-ok-equal) |
| DEC_ZERO_ASYM / DEC_MUT | 1,475 | 417 | -1,058 (carried 417 same keys; 913 -> equal, 145 -> DIFF) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 5 | 2,698 | expansion-5 GONE; +2,698 TRUNC-1024 |
| REVERSE_ASYM (any) | 16 | 1,976 | 8 closed -> both-refused; 8 carried e00; +1,968 new |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 26,591 | 25,087 | -1,504 = +1044 ZA->ok +5 exp->ok -2553 ok->DIFF, exact |
| both-refused (agree) | 81,542 | 79,582 | -1,960 = +8 REV->ref -1968 ref->REV, exact |

Row-identity method: keys (shard,input,selector,mut_idx) compared R3
vs R4 findings. Carried-key transitions: ZA->ZA 417, ZA->DIFF 145,
REV->REV 8 — no other transitions exist. R3-only 1,057 rows redriven
vs frozen R4 pair: 913 ZA-mut + 131 ZA-valid + 5 expansion all
both-ok-equal, 8 REV both-refused, zero flips elsewhere.
R3-pair provenance of R4-new rows: 57/60 DIFF sample were R3
both-ok-equal (3 ex-ZA); 1968/1976 REV rows were R3-port-refused
(8 carried). Both new classes are pure M17-introduced.

## Triage — remaining/new classes

1. `DEC_DIFF / DEC_MUT`: **2,698 rows = TRUNC-1024, all new**.
   Port emits EXACTLY 1024 bytes with rc=0; oracle emits full output
   (raw_len for body rows, DECODE_SIZE for 3 long-decode rows).
   70/70 sampled port outputs are exact oracle prefixes — pure
   truncation, zero byte corruption. Trigger = length-extending
   mutants: append_garbage 1,344 + dup_concat 1,344 + splice_ins 7,
   plus 3 same-length odd rows (byte4 x2, bit3 x1, identical
   1024-prefix signature). All selectors equally affected; visible
   only when oracle output exceeds 1024B (raws 1025/4095/4096/4097/
   9999/16384/65536). Smallest demo: 1025B -> 1024B off-by-one
   (R4R2); largest: 65536B -> 1024B (R4R1). Signature matches the
   M17 `0 -> 1024 fallback` firing on trailing-data/desynced
   streams while DECODE_SIZE is not short (S4.5 short-dst prefix
   semantics applied where the oracle emits full). P0.
2. `REVERSE_ASYM / DEC_MUT`: **1,976 rows = 8 carried + 1,968 new**.
   Carried 8 are all e00, port plen == raw (R3R5 lineage survives;
   REV-C21 did not touch this subclass). New 1,968 (ex-both-refused):
   port plen 1,736 at 1024B / 231 at full raw / 1 at raw-1
   (129->128). The 231 full-accept rows (trunc1-heavy, 128) are
   silent full acceptance of oracle-refused corrupt streams — P0
   alongside TRUNC-1024. The 1,736 plen-1024 rows share the
   truncation signature (oracle refuses, so no prefix proof
   possible by construction).
3. `DEC_ZERO_ASYM / DEC_MUT`: **417 rows, strict subset of R3**
   (added 0). All mut (e00 288 / e01 50 / e05 44 / e09 35;
   byte1 108 / bit3 97 / bit1 88 / byte4 83 / swap2 41). The M17
   leniency shift closed 1,058 ZA rows; this remainder still
   refuses where the oracle decodes.
4. CLOSED this round (no repro filed, closure redrive proves):
   expansion-5 (5/5 both-ok-equal), all 131 valid-ZA, 8 non-e00 REV.

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R4R1 | TRUNC-BIG mut s00-n65536-textlike e00 append m0 | 65536 | 32239 | ok 65536B | ok 1024B prefix |
| R4R2 | TRUNC-1 mut s00-n1025-textlike e00 append m0 | 1025 | 564 | ok 1025B | ok 1024B prefix |
| R4R3 | REV-FULL mut s00-n1024-random e00 trunc1 m14 | 1024 | 1029 | refused | ok 1024B |
| R4R4 | REV-1024 mut s00-n4095-sparse e00 trunc1 m14 | 4095 | 634 | refused | ok 1024B |
| R4R5 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R4R6 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R4: FAIL (regression) — 107,520 execs, findings 1,627 ->
5,091, 6 repros, 0 crashes.** M17's targets all closed
(expansion-5, valid-ZA, half of REV-16) but the merge traded them
for bigger regressions: TRUNC-1024 silent truncation (2,698) and
corrupt-mutant acceptance (1,968 new REV, incl 231 full-accept).
Do not promote: P0 = trailing-data/desync 1024 truncation +
lenient acceptance of oracle-refused streams.

## Lane action

- P0: TRUNC-1024 (R4R1/R4R2; cap path emits 1024B prefix with rc=0
  where dst is not short) + REV full-accept (R4R3; port emits full
  output on oracle-refused corrupt streams).
- P1: REV-1024 remainder (R4R4; same truncation signature, oracle
  refuses) + carried e00 REV (R4R5; REV-C21 gap) + ZA remainder
  (R4R6; 417, subset of R3).
- Process: rerun this exact sweep (pools + `decfuzz_r4.py`, freeze
  new HEAD the same way, keep oracle pinned) after the fix; stable
  seeds make mutant bytes reproducible run to run.

## File inventory (tmp/fuzzdec/round4/)

FUZZDEC-R4.md, FLUSH1-baseline.md, FLUSH2-freeze.md,
FLUSH3-campaign.md, FLUSH4-triage.md, campaign.log,
campaign.run.log, decfuzz_r4.py (md5-identical to R2/R3),
aggregate_r4.py + aggregate_r4.log, redrive_closure_r4.py +
closure_r4.log, redrive_exp5_rev16_preview.py, char_r4.py +
char_r4.log, mk_repros_r4.py, redrive_diff61_preview_r4.py
(unused copy), bin/ (port_cli.frozen 95aeac3f + oracle_probe.frozen
5bd4fef5 pinned), shard00-07/ (findings.jsonl, summary.json,
vectors/ + .meta), repros/ (6 .bin + .meta + manifest).

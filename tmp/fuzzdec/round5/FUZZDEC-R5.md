# FUZZDEC-R5 — decode differential fuzz, round 5 (STAGE-6 VERIFY)

Verdict: **PASS-WITH-KNOWN-REMAINDER (fix confirmed)** — M20 closed
both R4 P0 regressions with zero new rows: TRUNC-1024 GONE
(2,698 -> 0), REV-1024 subclass GONE (1,976 -> 8 carried e00),
expansion stays GONE, valid-DIFF stays 0. Remainder is a strict
carried subset: 417 ZA-mut (set-identical to R4) + 8 carried e00
REV (non-cap mechanism, other-lane P1). Zero crashes, zero
timeouts, zero nondeterminism, zero valid-row findings.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~239k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round5/bin/port_cli.frozen`, sha256
  `d0295464784c85f22add57d2c0c31a5fede68ea4826cf3dcb854c972042d0eec`
  (`make -B port_cli` clean, zero warnings, built 11:16; MERGE-M20:
  port_cli.c ONLY — dec cap = env when DECODE_SIZE set, else walk;
  0 -> 1024 fallback kept for the no-env path only). Reproducible:
  post-rebuild bytes = pre-rebuild tree binary; differs from R4
  95aeac3f as expected.
- Oracle: `round5/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2/R3/R4 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin this round. Oracle constant
  R2->R3->R4->R5 by construction, any delta is port-only).
- Build version: DECISIONS.md md5 bf74e288 at freeze (M20 landed,
  close entry; no IN PROGRESS racers). src mtimes: dec 06:34 (M17)
/ cli 07:11 (M20) / enc 07:03 (M19; campaign exercises `dec`
  only — immaterial).
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1-R4).
- Previews BEFORE campaign (4,674 R4 TRUNC+REV rows vs frozen R5
  pair): TRUNC-1024 2,698/2,698 both-ok-equal; REV split 1,968
  both-refused / 8 still-REV (all e00, plen==raw).

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r5.py` (md5 628aef4e identical to
R2/R3/R4; stable sha256 seeds => mutant bytes reproducible run to
run — confirmed: 425/425 carried mut rows byte-identical, 0 moved),
muts=48, layers=1, DECODE_SIZE=raw_len+1024, timeout=60/120,
8 workers. Per-shard summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 47.8 | FAIL |
| 01 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 47.9 | FAIL |
| 02 | 280 | 13440 | 48 | REV 1 / ZA 47 / DIFF 0 | 48.4 | FAIL |
| 03 | 280 | 13440 | 64 | REV 2 / ZA 62 / DIFF 0 | 50.7 | FAIL |
| 04 | 280 | 13440 | 62 | REV 1 / ZA 61 / DIFF 0 | 50.4 | FAIL |
| 05 | 280 | 13440 | 36 | REV 1 / ZA 35 / DIFF 0 | 43.9 | FAIL |
| 06 | 280 | 13440 | 47 | REV 0 / ZA 47 / DIFF 0 | 48.1 | FAIL |
| 07 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 54.1 | FAIL |
| TOTAL | 2240 | 107520 | 425 | REV 8 / ZA 417 / DIFF 0 | 391.3 | FAIL |

Fuzz compute 391.3 s (~6.5 min). Full (non-sampled) denominators:
both-ok-equal 27,785, both-refused 81,550, rechecks 425 (every
finding re-driven; flips would file NONDET — 0 seen).
Sanity: 27785+81550+425 = 109,760 exact.
Child execs: 219,520 campaign + 850 rechecks + 9,348 preview +
9,332 closure + 16 char + 16 revprobe + 4 repro + 2 smoke
= **~239k**.

## Round4 -> Round5 delta

| class | R4 | R5 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_ZERO_ASYM / DEC_MUT | 417 | 417 | IDENTICAL SET (added 0 removed 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 2,698 | 0 | TRUNC-1024 GONE (-100%) |
| REVERSE_ASYM (any) | 1,976 | 8 | -1,968 (all M17-new closed; 8 carried e00) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 25,087 | 27,785 | +2,698 = DIFF->ok, exact |
| both-refused (agree) | 79,582 | 81,550 | +1,968 = REV->ref, exact |

Row-identity method: keys (shard,input,selector,mut_idx) compared R4
vs R5 findings. Carried-key transitions: ZA->ZA 417, REV->REV 8 —
no other transitions exist. 4,666 R4-only rows redriven vs frozen
R5 pair: 2,698 DIFF -> both-ok-equal, 1,968 REV -> both-refused,
zero flips elsewhere. R5 added 0 rows in every bucket.

## Triage — remaining classes

1. `DEC_ZERO_ASYM / DEC_MUT`: **417 rows, set-identical to R4**
   (added 0 removed 0; same op/sel breakdown: e00 288 / e01 50 /
   e05 44 / e09 35; byte1 108 / bit3 97 / bit1 88 / byte4 83 /
   swap2 41). Untouched by the cap fix, as predicted (a bigger cap
   cannot flip refuse->accept). Still refuses where the oracle
   decodes. P1, decoder-leniency lane work.
2. `REVERSE_ASYM / DEC_MUT`: **8 rows, all carried e00 plen==raw**
   (R3R5 lineage; R4-port also rc=0 on all 8 — same behavior both
   rounds). Non-cap mechanism (cap==raw or replay-accept, M20
   predicted unchanged). Silent acceptance of oracle-refused
   corrupt streams. P1, REV-C21-gap lane work.
3. CLOSED this round (no repro filed, preview + campaign + closure
   agree): TRUNC-1024 (2,698/2,698 both-ok-equal), REV-1024
   subclass (1,736 plen-1024 -> both-refused), 231 full-accept
   lookalikes + 1 raw-1 row (all -> both-refused).

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.
Expansion stays GONE: DIFF bucket empty over all 109,760 pairs
(no both-ok divergence anywhere); all 8 REV plen==raw
(explicit re-probe); ZA port-refused.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R5R1 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R5R2 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Both repro vectors byte-identical to R4 (R5R1==R4R5, R5R2==R4R6 —
same seeds proof at the byte level).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R5: PASS-WITH-KNOWN-REMAINDER — 107,520 execs, findings
5,091 -> 425, 2 repros, 0 crashes.** M20's one-line cap fix closed
exactly its targets (TRUNC-1024 + REV-1024 + full-accept lookalikes)
with zero new rows in any bucket and zero valid-row findings.
Remainder (417 ZA + 8 carried e00 REV) is fully carried,
byte-stable, and non-cap by mechanism — safe to promote on the
decoder-differential axis; leftover is lane-owned P1 leniency work.

## Lane action

- P1: carried e00 REV (R5R1; REV-C21 gap, plen==raw acceptance) +
  ZA remainder (R5R2; 417, set-stable R4->R5).
- Process: rerun this exact sweep (pools + `decfuzz_r5.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next
  decoder merge; stable seeds make mutant bytes reproducible run
  to run.

## File inventory (tmp/fuzzdec/round5/)

FUZZDEC-R5.md, FLUSH1-wait-m20.md, FLUSH2-freeze.md,
FLUSH3-campaign.md, FLUSH4-triage.md, campaign.log,
campaign.run.log, decfuzz_r5.py (md5-identical to R2/R3/R4),
aggregate_r5.py + aggregate_r5.log, redrive_closure_r5.py +
closure_r5.log, redrive_trunc_rev_preview_r5.py + preview_r5.log,
char_r5.py + char_r5.log, mk_repros_r5.py, bin/ (port_cli.frozen
d0295464 + oracle_probe.frozen 5bd4fef5 pinned), shard00-07/
(findings.jsonl, summary.json, vectors/ + .meta), repros/ (2 .bin
+ .meta + manifest).

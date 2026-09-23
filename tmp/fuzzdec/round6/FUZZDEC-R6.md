# FUZZDEC-R6 — decode differential fuzz, round 6 (STAGE-6 VERIFY)

Verdict: **PASS-WITH-KNOWN-REMAINDER (null-delta)** — M21's u6p
wrap-split moves ZERO rows on the decoder-differential surface:
e00 REV-8 NOT closed (8 carried, wrap hypothesis falsified),
ZA-417 NOT closed (set-identical), TRUNC stays GONE, expansion
stays GONE, valid-DIFF stays 0. Remainder is fully carried and
byte-stable. Zero crashes, zero timeouts, zero nondeterminism,
zero valid-row findings, zero new rows in any bucket.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~221k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round6/bin/port_cli.frozen`, sha256
  `27f9ed011b61117bcea9fc0f7578e3e0906848dea0f667ff4054481aa54e8346`
  (`make -B port_cli` clean, zero warnings; MERGE-M21: u6p
  wrap-split dec — decode_len wrapped+saturate, lit_run FAIL on
  wrap, match_len saturate on wrap/mc+2 overflow — plus u18 enc).
  Reproducible: post-rebuild bytes = pre-rebuild tree binary;
  differs from R5 d0295464 as expected.
- Oracle: `round6/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2/R3/R4/R5 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin this round. Oracle constant
  R2->R3->R4->R5->R6 by construction, any delta is port-only).
- Build version: DECISIONS.md md5 a3bfb1db at freeze (M21 landed,
  close entry; no IN PROGRESS racers). src mtimes: dec 07:46:20
  (M21) / enc 07:30:09 / cli 07:11:17 (M20). Campaign exercises
  `dec` only — enc/u18 immaterial.
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1-R5).
- Previews BEFORE campaign (ALL 425 R5 rows vs frozen R6 pair):
  ZA 417/417 still ZA; REV 8/8 still REV (all plen==raw). Zero
  transitions pre-campaign — M21 touches neither remainder class.

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r6.py` (md5 628aef4e identical to
R2/R3/R4/R5; stable sha256 seeds => mutant bytes reproducible run to
run — confirmed: 425/425 carried mut rows byte-identical, 0 moved),
muts=48, layers=1, DECODE_SIZE=raw_len+1024, timeout=60/120,
8 workers. Per-shard summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 40.0 | FAIL |
| 01 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 38.3 | FAIL |
| 02 | 280 | 13440 | 48 | REV 1 / ZA 47 / DIFF 0 | 39.7 | FAIL |
| 03 | 280 | 13440 | 64 | REV 2 / ZA 62 / DIFF 0 | 39.7 | FAIL |
| 04 | 280 | 13440 | 62 | REV 1 / ZA 61 / DIFF 0 | 47.8 | FAIL |
| 05 | 280 | 13440 | 36 | REV 1 / ZA 35 / DIFF 0 | 48.5 | FAIL |
| 06 | 280 | 13440 | 47 | REV 0 / ZA 47 / DIFF 0 | 55.4 | FAIL |
| 07 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 59.5 | FAIL |
| TOTAL | 2240 | 107520 | 425 | REV 8 / ZA 417 / DIFF 0 | 368.9 | FAIL |

Fuzz compute 368.9 s (~6.1 min). Full (non-sampled) denominators:
both-ok-equal 27,785, both-refused 81,550, rechecks 425 (every
finding re-driven; flips would file NONDET — 0 seen).
Sanity: 27785+81550+425 = 109,760 exact.
Child execs: 219,520 campaign + 850 rechecks + 850 preview +
36 char + 4 repro + 2 smoke = **~221k**.

## Round5 -> Round6 delta

| class | R5 | R6 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_ZERO_ASYM / DEC_MUT | 417 | 417 | IDENTICAL SET (added 0 removed 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 8 | 8 | IDENTICAL SET (added 0 removed 0) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,785 | 27,785 | exact standstill |
| both-refused (agree) | 81,550 | 81,550 | exact standstill |

Row-identity method: keys (shard,input,selector,mut_idx) compared R5
vs R6 findings. Carried-key transitions: ZA->ZA 417, REV->REV 8 —
no other transitions exist. R5-only rows 0, R6-only rows 0
(closure redrive vacuous both directions). Every shard's agree
pair matches R5 exactly.

## Triage — remaining classes

1. `DEC_ZERO_ASYM / DEC_MUT`: **417 rows, set-identical to R5**
   (added 0 removed 0; same op/sel breakdown: e00 288 / e01 50 /
   e05 44 / e09 35; byte1 108 / bit3 97 / bit1 88 / byte4 83 /
   swap2 41). 10/10 smallest re-probed ZA-CONFIRMED (oracle ok
   full raw_len bytes, port refused). Untouched by the wrap fix.
   P1, decoder-leniency lane work.
2. `REVERSE_ASYM / DEC_MUT`: **8 rows, all carried e00 plen==raw**
   (R3R5 lineage; R5-port also rc=0 on all 8 — same behavior both
   rounds). M21 FALSIFIES the wrap hypothesis for this class
   (still REV post-wrap-fix): non-wrap, non-cap mechanism.
   Silent acceptance of oracle-refused corrupt streams. P1,
   REV-C21-gap lane work.
3. CLOSED this round: nothing (null-delta round). Previously
   closed classes stay closed: TRUNC-1024 (DIFF 0 on every
   shard), REV-1024 subclass, full-accept lookalikes.

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.
Expansion stays GONE: DIFF bucket empty over all 109,760 pairs
(no both-ok divergence anywhere); all 8 REV plen==raw
(explicit re-probe); ZA port-refused.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R6R1 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R6R2 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Both repro vectors byte-identical to R5 (R6R1==R5R1, R6R2==R5R2 —
same seeds proof at the byte level).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R6: PASS-WITH-KNOWN-REMAINDER — 107,520 execs, findings
425 -> 425 (identical set), 2 repros, 0 crashes.** M21's u6p
wrap-split is a null-delta on this fuzz family (valid oracle
streams + 48 single-layer mutants at raw+1024 caps exercise no
wrap-adjacent path): e00 REV-8 and ZA-417 both persist byte-stable
with zero new rows anywhere and zero valid-row findings. Safe to
promote on the decoder-differential axis; remainder is lane-owned
P1 leniency work (REV wrap-hypothesis now excluded — mechanism is
elsewhere, REV-C21 gap stands).

## Lane action

- P1: carried e00 REV (R6R1; REV-C21 gap, plen==raw acceptance,
  wrap cause EXCLUDED by M21 null-delta) + ZA remainder (R6R2;
  417, set-stable R4->R5->R6).
- Note for u6p lane: this campaign cannot confirm the wrap-split
  behaviorally (no wrap-adjacent mutant in the family moves). If
  wrap coverage is wanted on the differential axis, it needs
  targeted forged vectors (sb29+/k28/MAX-edge), not this sweep.
- Process: rerun this exact sweep (pools + `decfuzz_r6.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next
  decoder merge; stable seeds make mutant bytes reproducible run
  to run.

## File inventory (tmp/fuzzdec/round6/)

FUZZDEC-R6.md, FLUSH1-baseline-m21.md, FLUSH2-freeze-preview.md,
FLUSH3-campaign.md, FLUSH4-triage.md, campaign.log,
decfuzz_r6.py (md5-identical to R2/R3/R4/R5),
aggregate_r6.py + aggregate_r6.log, redrive_closure_r6.py +
closure_r6.log, redrive_preview_r6.py + preview_r6.log,
char_r6.py + char_r6.log, mk_repros_r6.py + repros_r6.log, bin/
(port_cli.frozen 27f9ed01 + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta),
repros/ (2 .bin + .meta + manifest).

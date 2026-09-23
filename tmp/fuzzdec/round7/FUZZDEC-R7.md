# FUZZDEC-R7 — decode differential fuzz, round 7 (STAGE-6 VERIFY)

Verdict: **PASS-WITH-KNOWN-REMAINDER (null-delta)** — M23's u6r
match-FAIL moves ZERO rows on the decoder-differential surface:
e00 REV-8 NOT closed (8 carried, match-wrap hypothesis falsified),
ZA-417 NOT closed (set-identical), TRUNC stays GONE, expansion
stays GONE, valid-DIFF stays 0. Remainder is fully carried and
byte-stable. Zero crashes, zero timeouts, zero nondeterminism,
zero valid-row findings, zero new rows in any bucket.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~221k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round7/bin/port_cli.frozen`, sha256
  `34960235f58156647f258732ea9481d8cef312650ccaee09304ce5ac022864c0`
  (`make -B port_cli` clean, zero warnings; MERGE-M23: dec-u6r
  #53 match-wrap FAIL — match_len wrapped||mc>MAX-2 FAIL arm,
  2-line arm only; no enc merge, u19+u20 already M22).
  Reproducible: post-rebuild bytes = pre-rebuild tree binary;
  differs from R6 27f9ed01 as expected.
- Oracle: `round7/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2/R3/R4/R5/R6 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin this round. Oracle constant
  R2->R3->R4->R5->R6->R7 by construction, any delta is port-only).
- Build version: DECISIONS.md md5 247bf6d1 at freeze (M23 landed,
  close entry; no IN PROGRESS racers). src mtimes: dec 08:19
  (M23) / enc 08:08 (M22) / cli 07:11 (M20). Campaign exercises
  `dec` only — enc/u19/u20 immaterial.
- Smoke: enc e05 of "test" -> 11B each side with newline, 14B
  each side without (oracle==port both; R6-port==R7-port
  byte-identical on enc — M23 no-enc-merge corroborated).
- Previews BEFORE campaign (ALL 425 R6 rows vs frozen R7 pair):
  ZA 417/417 still ZA; REV 8/8 still REV (all plen==raw). Zero
  transitions pre-campaign — M23 touches neither remainder class.

## Campaign

8 shards over the R1 pools (`shardNN.pool.jsonl`, same 2,240 oracle
streams), own harness `decfuzz_r7.py` (md5 628aef4e identical to
R2/R3/R4/R5/R6; stable sha256 seeds => mutant bytes reproducible run to
run — confirmed: 425/425 carried mut rows byte-identical, 0 moved),
muts=48, layers=1, DECODE_SIZE=raw_len+1024, timeout=60/120,
8 workers. Per-shard summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 33.7 | FAIL |
| 01 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 33.6 | FAIL |
| 02 | 280 | 13440 | 48 | REV 1 / ZA 47 / DIFF 0 | 34.4 | FAIL |
| 03 | 280 | 13440 | 64 | REV 2 / ZA 62 / DIFF 0 | 30.7 | FAIL |
| 04 | 280 | 13440 | 62 | REV 1 / ZA 61 / DIFF 0 | 31.9 | FAIL |
| 05 | 280 | 13440 | 36 | REV 1 / ZA 35 / DIFF 0 | 35.0 | FAIL |
| 06 | 280 | 13440 | 47 | REV 0 / ZA 47 / DIFF 0 | 38.4 | FAIL |
| 07 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 44.3 | FAIL |
| TOTAL | 2240 | 107520 | 425 | REV 8 / ZA 417 / DIFF 0 | 282.0 | FAIL |

Fuzz compute 282.0 s (~4.7 min). Full (non-sampled) denominators:
both-ok-equal 27,785, both-refused 81,550, rechecks 425 (every
finding re-driven; flips would file NONDET — 0 seen).
Sanity: 27785+81550+425 = 109,760 exact.
Child execs: 219,520 campaign + 850 rechecks + 850 preview +
36 char + 4 repro + ~6 smoke = **~221k**.

## Round6 -> Round7 delta

| class | R6 | R7 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_ZERO_ASYM / DEC_MUT | 417 | 417 | IDENTICAL SET (added 0 removed 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 8 | 8 | IDENTICAL SET (added 0 removed 0) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,785 | 27,785 | exact standstill |
| both-refused (agree) | 81,550 | 81,550 | exact standstill |

Row-identity method: keys (shard,input,selector,mut_idx) compared R6
vs R7 findings. Carried-key transitions: ZA->ZA 417, REV->REV 8 —
no other transitions exist. R6-only rows 0, R7-only rows 0
(closure redrive vacuous both directions). Every shard's agree
pair matches R6 exactly.

## Triage — remaining classes

1. `DEC_ZERO_ASYM / DEC_MUT`: **417 rows, set-identical to R6**
   (added 0 removed 0; same op/sel breakdown: e00 288 / e01 50 /
   e05 44 / e09 35; byte1 108 / bit3 97 / bit1 88 / byte4 83 /
   swap2 41). 10/10 smallest re-probed ZA-CONFIRMED (oracle ok
   full raw_len bytes, port refused). Untouched by the match fix.
   P1, decoder-leniency lane work.
2. `REVERSE_ASYM / DEC_MUT`: **8 rows, all carried e00 plen==raw**
   (R3R5 lineage; R6-port also rc=0 on all 8 — same behavior both
   rounds). M23 FALSIFIES the match-wrap hypothesis for this class
   (still REV post-match-FAIL-fix): non-wrap, non-cap mechanism.
   Combined with M21's null-delta (lit/decode_len arm), the wrap
   family is now FULLY excluded as REV-8 cause.
   Silent acceptance of oracle-refused corrupt streams. P1,
   REV-C21-gap lane work (#17b).
3. CLOSED this round: nothing (null-delta round). Previously
   closed classes stay closed: TRUNC-1024 (DIFF 0 on every
   shard), REV-1024 subclass, full-accept lookalikes.

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.
Expansion stays GONE: DIFF bucket empty over all 109,760 pairs
(no both-ok divergence anywhere); all 8 REV plen==raw
(explicit re-probe); ZA port-refused.

## #53 leg (this sweep)

- Fuzzdec expectation per triage R2 item 3 (0 wrap flips, 0 new
  rows): MET EXACTLY. No R6 REV row flipped to both-refused
  under the u6r FAIL arm, no new refuses anywhere — the arm is
  behaviorally silent on this mutant family (valid oracle streams
  + 48 single-layer mutants at raw+1024 caps exercise no
  match-wrap-adjacent path). Zero match-wrap-class rows exist in
  the family, so the agree-refuse flip is vacuous here.
- The #53 forged-vector agree-refuse proof (COMP-R6 0/7 -> COMP-R7
  7/7) belongs to the comp-verify lane (out of fuzzdec lane);
  M23 T6 merge-time probe on this exact binary already showed 7/7
  (P1/P2/P4/P3 refuse, P2b/P6 accept byte-exact, P5 roundtrip).
  This sweep owns the no-regress leg: M23 changes nothing outside
  its forged-vector target.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R7R1 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R7R2 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Both repro vectors byte-identical to R6 (R7R1==R6R1, R7R2==R6R2 —
same seeds proof at the byte level).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R7: PASS-WITH-KNOWN-REMAINDER — 107,520 execs, findings
425 -> 425 (identical set), 2 repros, 0 crashes.** M23's u6r
match-FAIL is a null-delta on this fuzz family: e00 REV-8 and
ZA-417 both persist byte-stable with zero new rows anywhere and
zero valid-row findings. Safe to promote on the decoder-differential
axis; remainder is lane-owned P1 leniency work (REV wrap-family
now FULLY excluded — lit/decode_len by M21, match by M23;
mechanism is elsewhere, REV-C21 gap stands). #53 fuzz leg closed
(0 flips as predicted); forged-vector leg awaits COMP-R7.

## Lane action

- P1: carried e00 REV (R7R1; REV-C21 gap, plen==raw acceptance,
  wrap cause FULLY EXCLUDED by M21+M23 null-deltas) + ZA remainder
  (R7R2; 417, set-stable R4->R5->R6->R7).
- Note for u6r lane: this campaign cannot confirm the match-FAIL
  behaviorally (no match-wrap-adjacent mutant in the family moves).
  COMP-R7 forged vectors own that proof; M23 T6 7/7 pre-covers it.
- Process: rerun this exact sweep (pools + `decfuzz_r7.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next
  decoder merge; stable seeds make mutant bytes reproducible run
  to run.

## File inventory (tmp/fuzzdec/round7/)

FUZZDEC-R7.md, FLUSH1-baseline-m23.md, FLUSH2-freeze-preview.md,
FLUSH3-campaign.md, FLUSH4-triage.md, campaign.log,
decfuzz_r7.py (md5-identical to R2/R3/R4/R5/R6),
aggregate_r7.py + aggregate_r7.log, redrive_closure_r7.py +
closure_r7.log, redrive_preview_r7.py + preview_r7.log,
char_r7.py + char_r7.log, mk_repros_r7.py + repros_r7.log, bin/
(port_cli.frozen 34960235 + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta),
repros/ (2 .bin + .meta + manifest).

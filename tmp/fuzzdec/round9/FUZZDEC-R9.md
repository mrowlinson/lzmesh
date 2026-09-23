# FUZZDEC-R9 — decode differential fuzz, round 9 (STAGE-6 VERIFY)

Verdict: **PASS-WITH-KNOWN-REMAINDER (null-delta)** — M31's u6v
refuse+revert lands 0 bytes, so the sweep reproduces R8 exactly:
e00 REV-8 NOT closed (8 carried, plen==raw), ZA-415 NOT closed
(identical set, added 0 removed 0), TRUNC stays GONE, expansion
stays GONE, valid-DIFF stays 0. Zero crashes, zero timeouts, zero
nondeterminism, zero valid-row findings, zero new rows in any bucket.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~221k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round9/bin/port_cli.frozen`, sha256
  `5808118728dbea1fec42b72a1ec791dd7b172aa6411425de6a00fc628142eeff`
  (`make -B port_cli` clean, zero warnings; MERGE-M31: dec-u6v P1
  Q1+Q2 REFUSED+reverted by exact 6-hunk reverse — 0 u6v bytes in
  tree, dec = M30/M24 bytes + M23 comment; enc M30 u27, which is
  enc-side and immaterial to this dec-only campaign).
  Reproducible: post-rebuild bytes = pre-rebuild tree binary;
  differs from R8 beef761f as expected (M25-M30 enc landings).
- Oracle: `round9/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2-R8 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin. Oracle constant R2->R9 by
  construction, any delta is port-only).
- Build version: DECISIONS.md md5 9150afcc at freeze (M31 landed,
  close entry; u6v-rework + u29 non-final, next-round work).
  src mtimes: dec 11:00:56 (M31 revert) / enc 10:37:36 (M30) /
  cli 07:11:17 (M20). Campaign exercises `dec` only.
- Smoke: enc e05 of "test" -> 11B each side with newline
  (byte-identical hex), 10B each side without (oracle==port==
  R8-port all three — M25-M30 enc moves nothing on tiny-e05).
- Previews BEFORE campaign (ALL 423 R8 rows vs frozen R9 pair):
  ZA 415/415 still ZA + 0 flips; REV 8/8 still REV (all
  plen==raw). The campaign reproduced the preview exactly.

## Campaign

8 shards over the R1 pools (same 2,240 oracle streams), own harness
`decfuzz_r9.py` (md5 628aef4e identical to R2-R8; stable sha256 seeds
=> mutant bytes reproducible run to run — confirmed: 423/423 carried
mut rows byte-identical, 0 moved), muts=48, layers=1,
DECODE_SIZE=raw_len+1024, timeout=60/120, 8 workers. Per-shard
summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 86.0 | FAIL |
| 01 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 66.3 | FAIL |
| 02 | 280 | 13440 | 48 | REV 1 / ZA 47 / DIFF 0 | 110.6 | FAIL |
| 03 | 280 | 13440 | 63 | REV 2 / ZA 61 / DIFF 0 | 268.7 | FAIL |
| 04 | 280 | 13440 | 62 | REV 1 / ZA 61 / DIFF 0 | 245.9 | FAIL |
| 05 | 280 | 13440 | 35 | REV 1 / ZA 34 / DIFF 0 | 128.2 | FAIL |
| 06 | 280 | 13440 | 47 | REV 0 / ZA 47 / DIFF 0 | 30.8 | FAIL |
| 07 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 31.0 | FAIL |
| TOTAL | 2240 | 107520 | 423 | REV 8 / ZA 415 / DIFF 0 | 967.5 | FAIL |

Fuzz compute 967.5 s wall (box loaded; R8 488.2s — timing only).
Full (non-sampled) denominators: both-ok-equal 27,787,
both-refused 81,550, rechecks 423 (every finding re-driven;
flips would file NONDET — 0 seen).
Sanity: 27787+81550+423 = 109,760 exact.
Child execs: 219,520 campaign + 846 rechecks + 846 preview +
36 char + 4 repro + ~6 smoke = **~221k**.

## Round8 -> Round9 delta

| class | R8 | R9 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_ZERO_ASYM / DEC_MUT | 415 | 415 | IDENTICAL SET (added 0 removed 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 8 | 8 | IDENTICAL SET (added 0 removed 0) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,787 | 27,787 | exact standstill |
| both-refused (agree) | 81,550 | 81,550 | exact standstill |

Row-identity method: keys (shard,input,selector,mut_idx) compared R8
vs R9 findings. R8-only rows 0, R9-only rows 0 (closure redrive
vacuous). Carried-key transitions: ZA->ZA 415, REV->REV 8 —
no other transitions exist.

## Triage — remaining classes

1. `DEC_ZERO_ASYM / DEC_MUT`: **415 rows** (e00 288 SAME / e01 49 /
   e05 44 / e09 34; byte1 108 / bit3 96 / bit1 87 / byte4 83 /
   swap2 41 — all counts == R8). 10/10 smallest re-probed
   ZA-CONFIRMED (oracle ok full raw_len bytes, port refused).
   The P1 Q2 B1/B2 leniency stays unlanded: B1's reject leg was
   refuted at M31 on oracle-accepted o79 multi-block-L0 bytes,
   and the accept leg was already oracle-GAP per u6v FLUSH4
   (M31 T6: binary proof blocked by the refusal). P1,
   decoder-leniency lane work (u6v-rework).
2. `REVERSE_ASYM / DEC_MUT`: **8 rows, all carried e00 plen==raw**
   (identical set; R9-port plen==raw, R8-port rc=0 on all 8 — same
   behavior both rounds). M31 extends the exclusion chain with a
   NULL entry (u6v 0 bytes in tree): cap (M20) + wrap
   lit/decode_len (M21) + wrap match (M23) + overlong-5B (M24) +
   u6v (M31-refused) ALL move zero carried REV rows. The P1 Q1
   exactly-N/L0 mechanism stays code-level-only (no binary proof —
   wall). Silent acceptance of oracle-refused corrupt streams. P1,
   REV-C21-gap lane work (u6v-rework).
3. CLOSED this round: none (refuse+revert round). Previously
   closed classes stay closed: TRUNC-1024 (DIFF 0 on every
   shard), REV-1024 subclass, full-accept lookalikes.

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.
Expansion stays GONE: DIFF bucket empty over all 109,760 pairs
(no both-ok divergence anywhere); all 8 REV plen==raw
(explicit re-probe); ZA port-refused.

## u6v mechanism legs (this sweep)

- Q1 exactly-N/L0 gate: UNTESTABLE behaviorally — 0 bytes in
  tree (refused+reverted). The 8/8 code-level map stays
  code-level-only; this sweep's 8/8 carried REV set is the
  rework's target, byte-frozen (R9R1 == R8R1).
- Q2 B1 unified-length + B2/B3 pins: UNTESTABLE behaviorally —
  0 bytes in tree. The 415/415 carried ZA set is the rework's
  target, byte-frozen (R9R2 == R8R2). M31 T5 pins the rework
  direction: narrow B1 off oracle-accepted L0 multi-block
  later-block shapes (o79 must decode), decode-verify with REAL
  decoders both sides before reflushing.
- Revert-integrity leg (this sweep's positive value): a
  refuse+revert merge is exactly when byte-stability proofs
  matter (M28 precedent: unit/smoke blind to the refused bytes).
  423/423 rows byte-stable + 27,787/81,550 agree cells frozen +
  0 new rows = the revert restored M30 dec behavior exactly,
  and M25-M30 enc churn leaks nothing into the dec surface.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R9R1 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R9R2 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Both repro vectors byte-identical to R8 (R9R1==R8R1, R9R2==R8R2 —
same seeds proof at the byte level).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R9: PASS-WITH-KNOWN-REMAINDER — 107,520 execs, findings
423 -> 423 (null-delta, 0 new, 0 closed), 2 repros, 0 crashes.**
M31's u6v is a 0-row delta by refusal: the Q1/Q2 gates never
reached the tree (B1 refuted on o79 multi-block-L0), so e00 REV-8
and ZA-415 carry byte-identical with zero valid-row findings.
Safe to promote on the decoder-differential axis; remainder is
lane-owned P1 work (u6v-rework per M31 T5/T6 direction).

## Lane action

- P1: carried e00 REV (R9R1; REV-C21 gap, plen==raw acceptance,
  exclusion chain now cap+wrap+overlong+u6v-refused) + ZA remainder
  (R9R2; 415, non-slack bulk, B1/B2 unlanded).
- Note for u6v-rework lane: narrow B1 off oracle-accepted L0
  multi-block shapes (o79 79B must stay accepted — M31 T5 T6);
  decode-verify with REAL decoders both sides incl o79 before
  reflushing; Q1 e00-8 map needs its first binary proof (this
  sweep's frozen 8/8 set is the target).
- Process: rerun this exact sweep (pools + `decfuzz_r9.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next
  decoder merge; stable seeds make mutant bytes reproducible run
  to run.

## File inventory (tmp/fuzzdec/round9/)

FUZZDEC-R9.md, FLUSH1-m31-wait.md, FLUSH1b-m31-close.md,
FLUSH2-freeze-preview.md, FLUSH3-campaign.md, FLUSH4-triage.md,
campaign.log, decfuzz_r9.py (md5-identical to R2-R8),
aggregate_r9.py + aggregate_r9.log, redrive_closure_r9.py +
closure_r9.log, redrive_preview_r9.py + preview_r9.log,
char_r9.py + char_r9.log, mk_repros_r9.py + repros_r9.log, bin/
(port_cli.frozen 58081187 + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta),
repros/ (2 .bin + .meta + manifest).

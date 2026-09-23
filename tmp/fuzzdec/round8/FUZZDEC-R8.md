# FUZZDEC-R8 — decode differential fuzz, round 8 (STAGE-6 VERIFY)

Verdict: **PASS-WITH-KNOWN-REMAINDER (2-row delta)** — M24's u6q
closes exactly 2 ZA rows via the fetch-slack arm and moves nothing
else: e00 REV-8 NOT closed (8 carried, 5B-overlong hypothesis
falsified on carried rows), ZA-417 -> 415 (2 slack closes, added 0),
TRUNC stays GONE, expansion stays GONE, valid-DIFF stays 0. Zero
crashes, zero timeouts, zero nondeterminism, zero valid-row findings,
zero new rows in any bucket.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~221k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round8/bin/port_cli.frozen`, sha256
  `beef761fa6995c6033cd753cb7ebf93b17bdb2a63ea99dd5936d22db3027e7a7`
  (`make -B port_cli` clean, zero warnings; MERGE-M24: dec-u6q
  P1-mech 2 hunks — fetch off>br_len slack-ACCEPT + decode_len
  5B-overlong u<=254 FAIL — plus enc-u22 E2a-remainder, which is
  enc-side and immaterial to this dec-only campaign).
  Reproducible: post-rebuild bytes = pre-rebuild tree binary;
  differs from R7 34960235 as expected.
- Oracle: `round8/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2/R3/R4/R5/R6/R7 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin. Oracle constant R2->R8 by
  construction, any delta is port-only).
- Build version: DECISIONS.md md5 095f1980 at freeze (M24 landed,
  close entry; racers u6s/u21 planning-only zero code, ignored).
  src mtimes: dec 08:38:22 (M24) / enc 08:39:24 (M24) / cli
  07:11:17 (M20). Campaign exercises `dec` only.
- Smoke: enc e05 of "test" -> 11B each side with newline, 10B
  each side without (oracle==port==R7-port all three — M24 enc-u22
  moves nothing on tiny-e05, as E2a only touches e00 L0 n>16393).
- Previews BEFORE campaign (ALL 425 R7 rows vs frozen R8 pair):
  ZA 415/417 still ZA + 2 both-ok-equal; REV 8/8 still REV (all
  plen==raw). The campaign reproduced the preview exactly.

## Campaign

8 shards over the R1 pools (same 2,240 oracle streams), own harness
`decfuzz_r8.py` (md5 628aef4e identical to R2-R7; stable sha256 seeds
=> mutant bytes reproducible run to run — confirmed: 423/423 carried
mut rows byte-identical, 0 moved), muts=48, layers=1,
DECODE_SIZE=raw_len+1024, timeout=60/120, 8 workers. Per-shard
summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 51.6 | FAIL |
| 01 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 58.8 | FAIL |
| 02 | 280 | 13440 | 48 | REV 1 / ZA 47 / DIFF 0 | 69.3 | FAIL |
| 03 | 280 | 13440 | 63 | REV 2 / ZA 61 / DIFF 0 | 77.8 | FAIL |
| 04 | 280 | 13440 | 62 | REV 1 / ZA 61 / DIFF 0 | 62.5 | FAIL |
| 05 | 280 | 13440 | 35 | REV 1 / ZA 34 / DIFF 0 | 62.8 | FAIL |
| 06 | 280 | 13440 | 47 | REV 0 / ZA 47 / DIFF 0 | 44.8 | FAIL |
| 07 | 280 | 13440 | 56 | REV 1 / ZA 55 / DIFF 0 | 60.6 | FAIL |
| TOTAL | 2240 | 107520 | 423 | REV 8 / ZA 415 / DIFF 0 | 488.2 | FAIL |

Fuzz compute 488.2 s (~8.1 min). Full (non-sampled) denominators:
both-ok-equal 27,787, both-refused 81,550, rechecks 423 (every
finding re-driven; flips would file NONDET — 0 seen).
Sanity: 27787+81550+423 = 109,760 exact.
Child execs: 219,520 campaign + 846 rechecks + 850 preview +
36 char + 4 repro + 6 flip-probe + ~6 smoke = **~221k**.

## Round7 -> Round8 delta

| class | R7 | R8 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_ZERO_ASYM / DEC_MUT | 417 | 415 | -2 slack closes (added 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 8 | 8 | IDENTICAL SET (added 0 removed 0) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,785 | 27,787 | +2 (the flips) |
| both-refused (agree) | 81,550 | 81,550 | exact standstill |

Row-identity method: keys (shard,input,selector,mut_idx) compared R7
vs R8 findings. Removed ZA rows: ('03','s06-n64-alphabet','0xe09',2)
bit3 and ('05','s10-n63-sparse','0xe01',37) bit1 — both redrive to
both-ok-equal on the R8 pair. R8-only rows 0 (closure redrive clean
both directions). Carried-key transitions: ZA->ZA 415, REV->REV 8 —
no other transitions exist.

## Triage — remaining classes

1. `DEC_ZERO_ASYM / DEC_MUT`: **415 rows** (e00 288 SAME / e01 49 /
   e05 44 / e09 34; byte1 108 / bit3 96 / bit1 87 / byte4 83 /
   swap2 41). 10/10 smallest re-probed ZA-CONFIRMED (oracle ok
   full raw_len bytes, port refused). The 2 closes are the slack
   hunk's (arm-direction elimination: the overlong hunk only ADDS
   refuses, the slack hunk only ADDS accepts — a refuse->accept
   flip MUST be slack; port-side probe: oracle ok 64B/63B
   constant, R7-port refused, R8-port ok byte-exact). Remainder is
   non-slack. P1, decoder-leniency lane work.
2. `REVERSE_ASYM / DEC_MUT`: **8 rows, all carried e00 plen==raw**
   (identical set; R8-port plen==raw, R7-port rc=0 on all 8 — same
   behavior both rounds). M24 FALSIFIES the 5B-overlong hypothesis
   for this class (still REV post-overlong-FAIL-fix): the exclusion
   chain is now cap (M20) + wrap lit/decode_len (M21) + wrap match
   (M23) + overlong-5B (M24), all silent on carried REV.
   Silent acceptance of oracle-refused corrupt streams. P1,
   REV-C21-gap lane work.
3. CLOSED this round: 2 ZA slack-class rows (above). Previously
   closed classes stay closed: TRUNC-1024 (DIFF 0 on every
   shard), REV-1024 subclass, full-accept lookalikes.

Zero rows: any valid-row finding (2,240/2,240 valid agree),
CRASH, TIMEOUT, NONDET, ORACLE_BAD, any plen>olen row.
Expansion stays GONE: DIFF bucket empty over all 109,760 pairs
(no both-ok divergence anywhere); all 8 REV plen==raw
(explicit re-probe); ZA port-refused.

## u6q mechanism legs (this sweep)

- ZA slack arm: BEHAVIORALLY CONFIRMED, narrowly — exactly 2/417
  rows flip refuse->accept in the predicted direction (byte-exact
  both-ok). The arm is live (M24 T6 P3 ACCEPTS) but the slack
  class is ~0.5% of ZA, not the bulk. The other 415 need a
  different leniency mechanism.
- e00 overlong arm: BEHAVIORALLY SILENT on this family — 0 flips
  in EITHER direction (added 0 everywhere, so no new refuses
  either). The arm is live (M24 T6 P1 REFUSES on forged probe)
  but no carried row exercises a 5B-overlong path. The carried
  REV-8 mechanism is elsewhere.
- enc-u22 E2a: out of fuzzdec lane (enc-side; E2a 29/36 -> 36/36
  belongs to comp-verify). This sweep's no-regress leg covers the
  dec surface only, and it is clean (added 0 in every bucket).

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R8R1 | REV-CARRIED mut s01-n100-sparse e00 swap2 m13 | 100 | 51 | refused | ok 100B |
| R8R2 | ASYM mut s06-n33-run e00 byte1 m39 | 33 | 23 | ok 33B | refused |

Both repro vectors byte-identical to R7 (R8R1==R7R1, R8R2==R7R2 —
same seeds proof at the byte level).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R8: PASS-WITH-KNOWN-REMAINDER — 107,520 execs, findings
425 -> 423 (2 slack closes, 0 new), 2 repros, 0 crashes.** M24's u6q
is a 2-row delta: fetch-slack closes 2 ZA rows, the 5B-overlong arm
is silent on carried e00 REV-8 (hypothesis falsified for this class),
and everything else stands byte-stable with zero valid-row findings.
Safe to promote on the decoder-differential axis; remainder is
lane-owned P1 leniency work (REV exclusions now cap+wrap+overlong;
ZA remainder non-slack).

## Lane action

- P1: carried e00 REV (R8R1; REV-C21 gap, plen==raw acceptance,
  overlong cause now EXCLUDED alongside cap+wrap) + ZA remainder
  (R8R2; 415, slack-class closed 2, rest non-slack).
- Note for u6q-successor lane: the overlong FAIL arm cannot be
  confirmed behaviorally on this sweep (no 5B-overlong mutant in
  the family moves either direction); the M24 T6 forged P1/P2
  pair owns that proof. The slack arm's real-world hit rate here
  is 2/417 — the ZA bulk needs a different theory.
- Process: rerun this exact sweep (pools + `decfuzz_r8.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next
  decoder merge; stable seeds make mutant bytes reproducible run
  to run.

## File inventory (tmp/fuzzdec/round8/)

FUZZDEC-R8.md, FLUSH1-m24-baseline.md, FLUSH2-freeze-preview.md,
FLUSH3-campaign.md, FLUSH4-triage.md, campaign.log,
decfuzz_r8.py (md5-identical to R2-R7),
aggregate_r8.py + aggregate_r8.log, redrive_closure_r8.py +
closure_r8.log, redrive_preview_r8.py + preview_r8.log,
char_r8.py + char_r8.log, mk_repros_r8.py + repros_r8.log, bin/
(port_cli.frozen beef761f + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta),
repros/ (2 .bin + .meta + manifest).

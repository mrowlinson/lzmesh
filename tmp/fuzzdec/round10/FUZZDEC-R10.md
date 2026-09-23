# FUZZDEC-R10 — decode differential fuzz, round 10 (STAGE-6 VERIFY)

Verdict: **FAIL-REGRESSION (P0)** — M33's dec-u6w (Q1 exactly-N/L0 gate
+ B1 unified-length reject leg, first-block-only) closes e00 REV-8
(8/8 -> both-refused) but adds **469 NEW divergence rows** (422 MUT +
47 VALID), removed 0 elsewhere. The 0-new-rows gate FAILS. 47
oracle-accepted VALID streams newly refused (26 e00 51/59/75B = Q1
shape-gate over-fire per Q3 P1-UNSAFE; 21 e05/e09/e01 = B1 reject-leg
over-fire). Zero crashes, zero nondet, DIFF stays 0 — but valid-row
findings go 0 -> 47.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~222k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round10/bin/port_cli.frozen`, sha256
  `6f40761ebd0b1204c02ad5fd589564cce0ddf2178536cda57d4541c64148b820`
  (`make -B port_cli` clean, zero warnings; tree at M34 close:
  dec = M33 u6w state untouched by M34's ENC-ONLY u30 landing;
  enc = M34 u30, enc-side and immaterial to this dec-only campaign
  per R8/R9 precedent).
  Differs from R9 58081187 as expected (M33 dec-u6w landing).
- Oracle: `round10/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2-R9 frozen oracle — bit-copy; tree
  oracle_probe also matches the pin. Oracle constant R2->R10 by
  construction, any delta is port-only).
- Build version: DECISIONS.md md5 9e6d549d at freeze (M33+M34 landed).
  src mtimes: dec 11:25:24 (M33) / enc 11:05:37 / cli 07:11:17 (M20).
  Campaign exercises `dec` only.
- Smoke: enc e05 of "test" -> 10B each side (byte-identical hex
  0004 0000 0074 6573 74ff), oracle==port.
- Previews BEFORE campaign (ALL 423 R9 rows vs frozen R10 pair):
  ZA 415/415 still ZA + 0 flips; REV 8/8 -> both-refused. The
  campaign reproduced the preview exactly (plus 469 R9-agree rows
  newly diverging, which preview cannot see by construction).

## Campaign

8 shards over the R1 pools (same 2,240 oracle streams), own harness
`decfuzz_r10.py` (md5 628aef4e identical to R2-R9; stable sha256 seeds
=> mutant bytes reproducible run to run — confirmed: 415/415 carried
mut rows byte-identical, 0 moved), muts=48, layers=1,
DECODE_SIZE=raw_len+1024, timeout=60/120, 8 workers. Per-shard
summaries in `campaign.log`.

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 111 | REV 0 / ZA 111 / DIFF 0 | 68.2 | FAIL |
| 01 | 280 | 13440 | 93 | REV 0 / ZA 93 / DIFF 0 | 64.5 | FAIL |
| 02 | 280 | 13440 | 104 | REV 0 / ZA 104 / DIFF 0 | 73.7 | FAIL |
| 03 | 280 | 13440 | 92 | REV 0 / ZA 92 / DIFF 0 | 63.0 | FAIL |
| 04 | 280 | 13440 | 129 | REV 0 / ZA 129 / DIFF 0 | 64.5 | FAIL |
| 05 | 280 | 13440 | 123 | REV 0 / ZA 123 / DIFF 0 | 80.8 | FAIL |
| 06 | 280 | 13440 | 126 | REV 0 / ZA 126 / DIFF 0 | 119.1 | FAIL |
| 07 | 280 | 13440 | 106 | REV 0 / ZA 106 / DIFF 0 | 94.0 | FAIL |
| TOTAL | 2240 | 107520 | 884 | REV 0 / ZA 884 / DIFF 0 | 627.8 | FAIL |

Fuzz compute 627.8 s wall (sequential shards). Full (non-sampled)
denominators: both-ok-equal 27,318, both-refused 81,558, rechecks 884
(every finding re-driven; flips would file NONDET — 0 seen).
Sanity: 27318+81558+884 = 109,760 exact.
Child execs: 219,520 campaign + 1,768 rechecks + 846 preview +
20 char + ~14 lineage/repro + ~6 smoke = **~222k**.

## Round9 -> Round10 delta

| class | R9 | R10 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 0 | 47 | **+47 VALID breakage** |
| DEC_ZERO_ASYM / DEC_MUT | 415 | 837 | +422 (added 422 removed 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 8 | 0 | **-8 closed** (added 0) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,787 | 27,318 | -469 (the new refuses) |
| both-refused (agree) | 81,550 | 81,558 | +8 (the REV closes) |

Row-identity method: keys (shard,input,selector,mut_idx) compared R9
vs R10 findings. Added 469 (all ZA), removed 8 (all REV).
Carried-key transitions: ZA->ZA 415 — no other transitions exist.
Clean accounting: 469 rows moved both-ok-equal -> ZA (new refuses),
8 moved REV -> both-refused (Q1 closes).

## Triage

1. `REVERSE_ASYM`: **8 -> 0, CLOSED.** All 8 carried e00 rows flip
   port-ok -> port-refused (oracle still refused => both-refused
   agree), proved on byte-identical R9 vectors (closure redrive
   8/8 `was-REVERSE_ASYM/DEC_MUT/now-both-refused`). Exact keys:
   ('00',s01-n100-sparse,e00,13) swap2; ('01',s02-n65-sparse,e00,31)
   swap2; ('02',s04-n63-sparse,e00,31) swap2;
   ('03',s07-n100-sparse,e00,39) byte1;
   ('03',s07-n128-period,e00,13) swap2;
   ('04',s09-n64-sparse,e00,31) swap2;
   ('05',s11-n256-alphabet,e00,38) bit3;
   ('07',s15-n64-sparse,e00,38) bit3.
   The 4th mechanism (Q1 exactly-N/L0 gate) is BEHAVIORALLY LIVE and
   closes its 8/8 P1-mapped target — but see (3): it over-fires.
2. `DEC_ZERO_ASYM / DEC_MUT`: **415 carried + 422 added, 0 removed.**
   Carried 415 byte-stable (stable=415 moved=0); 10/10 smallest
   re-probed ZA-CONFIRMED. Added 422 by selector: e00 233 / e05 93 /
   e09 88 / e01 8. Added by op: append_garbage 141 / dup_concat 141 /
   byte1 45 / swap2 43 / bit1 42 / bit3 8 / byte4 1 / splice_ins 1.
   Header-preserving ops (append/dup = 282/422) dominate: the gates
   fire on family header shapes and mutants inherit the refusal.
   51 families touched. Full key list: `added_r10.txt` (469 lines).
3. `DEC_ZERO_ASYM / DEC_VALID`: **0 -> 47, P0 REGRESSION.** First
   valid-row findings in R2-R10 history (2,193/2,240 valid agree).
   By selector: e00 26 / e05 10 / e09 10 / e01 1 (list in
   `added_r10.log`). Attribution by shape:
   - e00 26/26 are 51B (13) / 59B (8) / 75B (5) streams = EXACTLY
     the Q1 shape gate (u6v: Huffman + dc0 + 51/59/75). Q1 refuses
     VALID Apple blobs outside the s01 context — Q3 QA's P1-UNSAFE
     verdict realized behaviorally (N-rule/A2-A6 s01-context-only;
     runs100-class bit0/N=2 shapes match the gate but are valid).
   - e05/e09/e01 21 valids are 26-55B streams (26/27/32/35/39/54/
     55B; e05/e09 share family streams) = non-Q1 shapes => B1
     reject-leg over-fire (gate: bo==fo + noHuf + dc0 + tok
     pattern + out-of-range L; P1 B1 evidence was single-block
     only and the L/range model misfires on these families —
     oracle ACCEPTS, port refuses).
   - 47/51 touched families include their valid base: over-refusal
     is family-header-driven, not mutant-corner-driven.
4. CLOSED this round: REV-8 (above). Nothing else closes: B1's
   reject leg can only ADD refuses (it added 469 on oracle-ok
   rows); the ZA accept leg (replay widen/clamp for in-range
   overshoot, e.g. R9R2) stays unlanded — R9R2 still ZA.
5. R8R1/R8R2 regression check (R9R1==R8R1, R9R2==R8R2 bytes per R9):
   R9R1 vector vs R10 pair -> o=ref/p=ref (**closed**, good);
   R9R2 vector vs R10 pair -> o=ok/p=ref (**carried ZA**).
   No silent behavior change on lineage vectors beyond the verdicts.

Zero rows: DEC_DIFF (any), CRASH, TIMEOUT, NONDET, ORACLE_BAD,
any plen>olen row. Expansion stays GONE (DIFF bucket empty over all
109,760 pairs).

## u6w/u6v mechanism legs (this sweep)

- Q1 exactly-N/L0 gate: LIVE + CLOSES 8/8 target — but OVER-FIRES:
  26 valid + 233 mut new e00 refuses on 51/59/75-family shapes.
  P1's (ii) shape gate + A2-A6 need the Q3 QA regime-table narrow
  (L0-keyed, s01-exact) before this leg is safe.
- B1 unified-length reject leg (first-block-only): FIRES — but
  OVER-FIRES: 21 valid + ~189 mut new refuses on non-Q1 shapes
  (e05/e09/e01 led). The u6w narrow (later-block SKIP) holds the
  o79 class per M33 T5 (not in fuzzdec pools — no direct
  measurement here), but first-block B1 shapes outside P1's
  single-block evidence misfire broadly. L-parse/range needs
  re-gating (ds-vs-litc confound per P1; field-offset coverage).
- B2/B3 pins: zero behavior delta by construction (comments-only);
  no measurement either way (bulk B2 accept work is c19-lane).
- o79 regression shape (M31): M33 T5 owns the fix proof (leg1
  ACCEPTS 62880B exact); fuzzdec pools contain no multi-block-L0
  assertion — u6w narrow itself is UNPROBED here, only its
  merged-neighbor over-refusal is measured.

## Repros (live-verified vs frozen pair, `repros/` + manifest.json)

| id | class | raw | len | oracle | port |
|---|---|---|---|---|---|
| R10R1 | NEW-ZA-VALID s13-n31-sparse e05 valid | 31 | 26 | ok 31B | refused |
| R10R2 | NEW-ZA-MUT s09-n64-sparse e05 bit1 m37 | 64 | 25 | ok 64B | refused |
| R10R3 | NEW-ZA-VALID-e00 s01-n63-alphabet e00 valid | 63 | 51 | ok 63B | refused |

R10R1/R10R2 = smallest added rows overall (B1-side exhibit);
R10R3 = smallest added e00 valid (Q1-side exhibit, 51B gate shape).
Re-verify: `DECODE_SIZE=$((RAW+1024)) bin/<side>.frozen dec <sel> < file`.

## Verdict

**FUZZDEC-R10: FAIL-REGRESSION — 107,520 execs, findings 423 -> 884
(+469 new, -8 closed), 3 repros, 0 crashes.** M33's Q1 gate earns its
first binary proof (REV-8 8/8 closed) and simultaneously breaks 26
valid + 233 mut e00 rows; B1's reject leg breaks 21 valid + ~189 mut
rows on other selectors. NOT safe to promote on the
decoder-differential axis: 47 valid-row findings is a P0 (first in
R2-R10). Remainder is lane-owned P0 rework (Q1 regime-narrow per Q3
QA; B1 re-gate; then re-fuzz).

## Lane action

- P0: M33 over-refusal — 47 valid bases + families refused
  (exhibits R10R1/R10R3; full list `added_r10.txt` + `added_r10.log`).
  Merge lane: refuse/revert-or-narrow decision (M17/M28/M31 precedent:
  unit 933/0 is BLIND to these shapes — fuzzdec is the gate that
  caught it).
- P1 (carried): ZA-415 remainder still ZA (R10R2-class accept leg
  unlanded, c19-lane); REV class EMPTY (first time — rework must
  re-close 8/8 after narrowing).
- Note for Q1-rework lane: shape gate must key the Q3 QA regime
  table (L0[8]+L0[4,5,6] joint context), not bare 51/59/75 lengths;
  tag-11 refuse is REFUTED as MUST (Q3). For B1-rework lane:
  re-derive L-field/ds coverage on the 21 valid + e05/e09 families
  before reflushing; decode-verify with REAL decoders both sides.
- Process: rerun this exact sweep (pools + `decfuzz_r10.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next decoder
  merge; stable seeds make mutant bytes reproducible run to run.

## File inventory (tmp/fuzzdec/round10/)

FUZZDEC-R10.md, FLUSH1-rig-freeze.md, FLUSH2-freeze-preview.md,
FLUSH3-campaign-partial.md, FLUSH4-triage.md, campaign.log,
decfuzz_r10.py (md5-identical to R2-R9),
aggregate_r10.py + aggregate_r10.log (NOTE: aggregate throws a
pre-existing mixed int/str sort TypeError in the trailing DIFF section
— first triggered by valid-row findings; ALL verdict sections print
before it; smallest-per-class replaced by added_r10.py),
redrive_closure_r10.py + closure_r10.log, redrive_preview_r10.py +
preview_r10.log, char_r10.py + char_r10.log, added_r10.py +
added_r10.log + added_r10.txt (469 NEW-row keys), bin/
(port_cli.frozen 6f40761e + oracle_probe.frozen 5bd4fef5 pinned),
shard00-07/ (findings.jsonl, summary.json, vectors/ + .meta),
repros/ (3 .bin + .meta + manifest).

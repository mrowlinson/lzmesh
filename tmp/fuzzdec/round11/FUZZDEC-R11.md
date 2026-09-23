# FUZZDEC-R11 — decode differential fuzz, round 11 (P0-VERIFICATION)

Verdict: **P0-CLOSED** — M36's dec-u6x (HUNK-A keyed N-only repair + F9c
59/75 ctx-arm + HUNK-B B1 tc==1 narrow, all on H1/H2/F9c base) drains
R10's 469 NEW rows EXACTLY: 47 VALID -> both-ok-equal + 422 MUT ->
both-ok-equal, added 0 elsewhere. REV-8 stays 8/8 both-refused (third
leg: R9-open -> R10-closed -> R11-held). 0-new-rows gate PASSES. Zero
crashes, zero nondet, DIFF stays 0. Remainder is the carried ZA-415
(P1 accept-leg work, c19-lane class), byte-stable row-for-row.
Execs: **107,520 mutants** (target >=100k: MET) + 2,240 valid-stream
checks (109,760 pairs), ~223k child-process execs.

## DUT identity (what was actually tested)

- Port DUT: `round11/bin/port_cli.frozen`, sha256
  `8fcc95b88803169cf2af0c53ffccbba7c8541672eb0f0fc6eb6e1f3ca0ce7589`
  (`make -B port_cli` clean, zero warnings; tree at M36 close:
  dec = M36 u6x-final + M23 line, 1879 lines / 68842 B;
  enc = M35 u32-final untouched, enc-side and immaterial to this
  dec-only campaign per R8/R9/R10 precedent).
  Differs from R10 6f40761e as expected (M36 dec-u6x landing).
- Oracle: `round11/bin/oracle_probe.frozen`, sha256
  `5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5`
  (BIT-IDENTICAL to R2-R10 frozen oracle — bit-copy. Oracle constant
  R2->R11 by construction, any delta is port-only. No tree
  oracle_probe contact: fuzz-owned harness only.)
- Build version: DECISIONS.md md5 499f8faa at freeze (M36 T1-T6 landed).
  src mtimes: dec 12:58:56 (M36) / enc 12:10:36 / cli 07:11:17 (M20).
  Campaign exercises `dec` only.
- Smoke: enc e05 of "test" -> 10B each side (byte-identical hex
  0004 0000 0074 6573 74ff), oracle==port.
- Previews BEFORE campaign (ALL 884 R10 rows vs frozen R11 pair):
  ZA-carried 415 still ZA + 422 NEW-MUT -> agree + 47 VALID -> agree,
  0 EX. The campaign reproduced the preview exactly.

## Campaign

8 shards over the R1 pools (same 2,240 oracle streams), own harness
`decfuzz_r11.py` (md5 628aef4e identical to R2-R10; stable sha256 seeds
=> mutant bytes reproducible run to run — confirmed: 415/415 carried
mut rows byte-identical, 0 moved), muts=48, layers=1,
DECODE_SIZE=raw_len+1024, timeout=60/120, 8 workers. Per-shard
summaries in `campaign.log`. (Pairs run 2-parallel foreground; per-shard
rig identical to R10; scheduling only.)

| shard | rows | mutants | findings | buckets | sec | verdict |
|---|---|---|---|---|---|---|
| 00 | 280 | 13440 | 55 | ZA 55 | 386.3 | FAIL |
| 01 | 280 | 13440 | 55 | ZA 55 | 367.9 | FAIL |
| 02 | 280 | 13440 | 47 | ZA 47 | 242.4 | FAIL |
| 03 | 280 | 13440 | 61 | ZA 61 | 241.5 | FAIL |
| 04 | 280 | 13440 | 61 | ZA 61 | 149.4 | FAIL |
| 05 | 280 | 13440 | 34 | ZA 34 | 150.1 | FAIL |
| 06 | 280 | 13440 | 47 | ZA 47 | 130.7 | FAIL |
| 07 | 280 | 13440 | 55 | ZA 55 | 130.8 | FAIL |
| TOTAL | 2240 | 107520 | 415 | ZA 415 | 1799.1 | FAIL-carried |

Fuzz compute 1799.1 s summed (paired wall less; host contention slowed
early pairs ~6x R10 pace — scheduling only, bytes unaffected). Full
(non-sampled) denominators: both-ok-equal 27,787, both-refused 81,558,
rechecks 415 (every finding re-driven; flips would file NONDET — 0).
Sanity: 27787+81558+415 = 109,760 exact.
both-ok-equal 27,787 == R9 EXACT; both-refused 81,558 == R9 + 8 (the
REV closes, held). The agree-counts reproduce the pre-P0 baseline plus
the earned closes — no more, no less.
Child execs: 219,520 campaign + 830 rechecks + 1,768 preview +
938 closure + ~60 char/lineage/rev8 + ~4 smoke = **~223k**.

## Round10 -> Round11 delta

| class | R10 | R11 | delta |
|---|---|---|---|
| DEC_ZERO_ASYM / DEC_VALID | 47 | 0 | **-47 CLOSED** (added 0) |
| DEC_ZERO_ASYM / DEC_MUT | 837 | 415 | **-422 CLOSED** (added 0) |
| DEC_DIFF / DEC_VALID | 0 | 0 | clean (stays) |
| DEC_DIFF / DEC_MUT | 0 | 0 | clean (stays) |
| REVERSE_ASYM (any) | 0 | 0 | clean (stays; REV-8 held, see below) |
| CRASH / TIMEOUT / NONDET | 0 | 0 | clean |
| both-ok-equal (agree) | 27,318 | 27,787 | +469 (the closes) |
| both-refused (agree) | 81,558 | 81,558 | 0 (REV-8 still closed) |

Row-identity method: keys (shard,input,selector,mut_idx) compared R10
vs R11 findings. Added 0, removed 469.
Drain-identity: removed-469 == R10-added-469 SET-EXACT in BOTH
directions (removed-minus-added 0, added-minus-removed 0 —
`drain_r11.log`). The drain is EXACTLY the P0 set: no carried row
closed, no new row opened.
Carried-key transitions: ZA->ZA 415 — no other transitions exist.
Clean accounting: 469 rows moved ZA -> both-ok-equal (new accepts),
0 rows moved anywhere else.

## Triage

1. `DEC_ZERO_ASYM / DEC_VALID`: **47 -> 0, P0 CLOSED.** All 47 R10
   valid-row findings now both-ok-equal (closure redrive 47/47
   `was-DEC_ZERO_ASYM/DEC_VALID/now-both-ok-equal` on byte-identical
   R10 vectors). Valid-row findings return to 0 (2,240/2,240 valid
   agree). Split by remedy: 26 e00 51/59/75B (HUNK-A keyed N-only +
   F9c ctx-arm) + 21 e05/e09/e01 (HUNK-B B1 tc==1) — the u6x-LIVE
   discriminant prediction, confirmed on the merged binary.
2. `DEC_ZERO_ASYM / DEC_MUT`: **837 -> 415, P0 remainder CLOSED.**
   Carried 415 byte-stable (stable=415 moved=0); 10/10 smallest
   re-probed ZA-CONFIRMED. Added 0 by selector/op/family
   (`added_r11.txt` empty, 0 lines). The 422 closes are the family
   mutants of the 47 valids' headers (append/dup header-preserving
   ops dominated at R10) — gates narrowed, families follow.
   Remainder by selector: e00 288 / e01 49 / e05 44 / e09 34.
   Remainder by op: byte1 108 / bit3 96 / bit1 87 / byte4 83 /
   swap2 41 (append/dup/valid classes fully drained).
3. `REVERSE_ASYM`: **0 findings + REV-8 8/8 HELD.** Campaign files 0
   REV rows. The 8 R9 REV keys regenerated from pools + stable seeds
   (no R9 contact; ops match the R10 record per-row) redrive 8/8
   both-refused vs the R11 pair (`rev8_r11.log`). Third-leg history:
   R9-open -> R10-closed (Q1 gate) -> R11-held (narrowed gates keep
   the N-kill/context refuses). The F7-regression class (3 non-sig
   51B reopens) is re-closed by HUNK-A's keyed path on the binary.
4. CLOSED this round: the entire R10-NEW-469 (above). Nothing else
   closes: the ZA-415 remainder is the P1 accept-leg backlog
   (replay widen/clamp for in-range overshoot, e.g. R9R2-class) —
   still ZA, still lane-owned, zero movement either direction.
5. R10-lineage regression check (R10R1/R10R2/R10R3 vectors vs R11
   pair, `drain_r11.log` + `added_r11.log`): all three -> both-ok
   EQUAL at raw-exact lens (31B/64B/63B). No silent behavior change
   on lineage vectors beyond the verdicts.

Zero rows: DEC_DIFF (any), CRASH, TIMEOUT, NONDET, ORACLE_BAD,
any plen>olen row. Expansion stays GONE (DIFF bucket empty over all
109,760 pairs).

## u6x mechanism legs (this sweep)

- HUNK-A 51B keyed N-only repair + F9c 59/75 ctx-arm: LIVE + CLOSES
  26/26 e00 valids + their 233 e00 muts, with ZERO collateral:
  REV-8 8/8 held (3 sig-path + 3 keyed-path + 2 ctx-arm per
  GAPLOG-u6x; binary shows 8/8 refused). N-alone splits stay dead
  per Q5; context carries every split on the binary.
- HUNK-B B1 tc==1 narrow: LIVE + CLOSES 21/21 B1-side valids +
  ~189 muts. No tc==1-cover loss visible: 0 new rows anywhere,
  carried 415 byte-stable.
- Monotonicity holds binary-wide: 469 accept-direction flips, 0
  refuse-direction flips, 0 DIFF, 0 REV.

## SIB-fence compliance (audit-R23 T5 / REFRESH24 R24-bundle)

- The fence predicts R11 valid-row mismatches concentrate THIN;
  FAT-row mismatch would REFUTE the recon method; zero mismatches
  RETIRES the fence. Result: ZERO valid-row mismatches (47/47
  accept) -> fence RETIRES per its own rule.
- No post-hoc re-flagging: the frozen THIN/FAT table (u6x lane,
  out-of-wall) was never read or touched here; per-row outcomes
  above are reported for the record, not re-labeled.
- Middle-band note (audit-R24: exactly-3-sibs-2-fam NEITHER, fix
  pre-freeze proposed sibs==3->THIN) is lane-owned and moot on a
  zero-mismatch round — carried, not decided here.

## Verdict

**FUZZDEC-R11: P0-CLOSED — 107,520 execs, findings 884 -> 415
(+0 new, -469 closed = 47 VALID + 422 MUT, set-exact), REV-8 8/8
held, 0 crashes.** Every u6x-LIVE/M36-T5 prediction confirmed on
the merged binary: 47/47 accept, 422/422 agree, 8/8 refused,
0 new rows. M36's Q1/B1 narrow is SAFE to promote on the
decoder-differential axis: valid-row findings return to 0 (first
P0 in R2-R10 history, now closed). Remainder is lane-owned P1
(ZA-415 accept leg, c19-lane class).

## Lane action

- P0: CLOSED. No merge action (no revert-or-narrow decision owed).
- P1 (carried): ZA-415 remainder still ZA (accept leg unlanded);
  REV class EMPTY second round running (rework must keep 8/8
  re-closed — now a standing regression leg: `rev8_r11.py` regenerates
  the 8 mutants from pools + seeds with zero R9 contact).
- Gaps carried (non-blocking, from GAPLOG-u6x/M36): 62880B
  scratch-ceiling vector absent from pools (F8 gate-level only);
  B1 hi-leg vs Q5(b) no-cap tension untouched (zero tc==1 large-L
  vectors); keyed-context sets n=small (revisit on new N-evidence).
- Process: rerun this exact sweep (pools + `decfuzz_r11.py`, freeze
  new HEAD the same way, keep oracle pinned) after the next decoder
  merge; stable seeds make mutant bytes reproducible run to run.

## File inventory (tmp/fuzzdec/round11/)

FUZZDEC-R11.md, FLUSH1-rig-freeze.md, FLUSH2-campaign-partial.md,
FLUSH3-triage.md, campaign.log, pair23.log, pair45.log, pair67.log,
decfuzz_r11.py (md5-identical to R2-R10),
aggregate_r11.py + aggregate_r11.log,
redrive_closure_r11.py + closure_r11.log,
redrive_preview_r11.py (valid-aware, new) + preview_r11.log,
char_r11.py + char_r11.log, added_r11.py (empty-guarded) +
added_r11.log + added_r11.txt (0 lines), rev8_r11.py + rev8_r11.log,
drain_r11.py + drain_r11.log, mk_repros_r11.py (carried, unrun: 0 REV
+ 0 added rows), bin/ (port_cli.frozen 8fcc95b8 + oracle_probe.frozen
5bd4fef5 pinned), shard00-07/ (findings.jsonl, summary.json,
vectors/ + .meta), repros/ (empty manifest, 0 added rows).

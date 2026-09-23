# APIFUZZ-R4 — STAGE-6 API edge regression on M25 build (full B1-B10 battery + SHAPE-R12 surfaces + delta vs R3)

## Verdict: GREEN on contract, M25 ZERO-DELTA (M17 reach preserved, shape identical)

~5006 worker/CLI procs. New-vs-old lib: ZERO delta on all 1526 lib keys
(B1..B9 wall-stripped byte-identical to R3 + B10 289/289 walk-EQ + 289/289
decode-EQ + B12-S1 28/28 + B12-S2 52/52 walk/decode-EQ). New-vs-old CLI:
ZERO diffs on all 400 CLI keys (B11 303 + ladders 45 + B12-S2 52, every
key exit/outlen/sha-identical). All 7 R3-vs-R2 M17 keys now exit0-exact
on BOTH CLIs. Zero true defects on the new build; zero crash/hang/OOM/
chatter on either target. One standing spec-triage flag (B10 END-cut
cell, same 4 mids as R3, port matches SPECFINAL text over apple). One
harness artifact (B12 empty-input RT check vs exit-10-on-empty discipline,
both CLIs, not a delta).

## Counts

Legacy rerun (identical keys to R3, R4 worker+lib):

| battery | keys | MATCH | FAIL-CLOSED-OK | PORT-ONLY-OK | DIVERGE (raw) |
|---|---|---|---|---|---|
| B1 null-gates | 189 | 80 | 102 | 4 | 3 bare-reject |
| B2 caps/trunc | 480 | 310 | 0 | 0 | 170 bare-reject |
| B3 alias/overlap | 70 | 16 | 0 | 0 (+2 reclass) | 54 (52 + 2 port-capable) |
| B4 garbage/levels | 111 | 109 | 0 | 0 | 2 apple-UB |
| B5 align/scratch | 78 | 26 | 8 | 0 | 44 bare-reject |
| B6 det/past/walker | 82 | 9 | 0 | 57 | 16 bare-reject |
| B7 threads | 2 | 2 | 0 | 0 | 0 |
| B8 scratch sizes | 14 | 9 | 0 | 0 | 4 bare-reject + 1 apple-UB |
| B9 full-id matrix | 132 | 106 | 9 | 0 | 17 known-func |
| total | 1158 | 667 | 119 | 61 (+2) | 311 (same roots as R3) |

Full logs wall-stripped byte-identical to R3 on all 9; summaries identical.

Rerun R3 batteries (new target M25, old target R3):

| battery | keys | result |
|---|---|---|
| B10 lib huge-walk (289 corpus x walk new+old, dec new+old+apple) | 289 | 289 W-EQ, 289 D-EQ, 285 MATCH, 4 DIVERGE (1 cell, same mids) |
| B10a arg-caps (NULL x 2^31-1..2^64-1) | 35 | 16 MATCH, 14 FAIL-CLOSED-OK, 5 PORT-ONLY-OK |
| B11 CLI cap (289 dec + 14 enc, new+old CLI) | 303 | 0 diffs, all CAP-OK, 12 RT-OK |
| B11b..g valid-huge ladder + boundary bisection | 45 | 0 diffs (R3-vs-R2 had 7 here) |

New R4 batteries (SHAPE-R12 API surfaces, M25 vs R3):

| battery | keys | result |
|---|---|---|
| B12-S1 fixture shape (4 lvls x 7 inps, X_HEX bytes) | 28 | 28 SHAPE-EQ |
| B12-S2 CLI shape (e00/e01/e05/e09 x 13 inps + RT/walk/dec) | 52 | 52 SHAPE-EQ, 52 W-EQ, 52 D-MATCH3, 48 RT-OK + 4 empty-artifact |

Zero-class (new build): PORT-CRASH 0, PORT-OOB 0, PORT-ERRNO 0,
PORT-SRCMUT 0, PORT-NONDET 0, TIMEOUT 0, NORESULT 0, CLI exits subset of
{0,10} in 800+ CLI runs (180x0/516x10), CLI chatter 0, RSS-flag 0.
Apple traps same as R3 (119 B1..B9 + 14 B10a, caller-bug SIGSEGV,
port ret0).

## Cap-behavior verdict: PASS (M17 reach intact, caps still cap)

Valid near-MAX walks (previously the M17 signature, R3-new-only):

| stream | slen | walk/out | M25 CLI | R3 CLI |
|---|---|---|---|---|
| zeros MAX COMP | 27B | 2G-1 | exit0 exact (sha 25ba9187) | same |
| zeros MAX-1/64/256/511/512/768 COMP | 27B | ..2G-1 | exit0 exact | same |
| zeros 1G/1G+1/1.75G/MAX-1M COMP | 27B | ..2G-1M | exit0 exact | same |
| enc zeros 2G / 3G (src gate) | 2-3GB in | reject | exit10 both (S6.5 src-side gate) | same |

Invalid huge-walks (B10/B11 shared corpus, to 214G from <=8KB): both
CLIs exit 10, <=2MB RSS, <0.2s — identical to R3. No malloc-failure
crash, no hang, no swap death. 14/289 corpus mutants walk >= MAX32.

## M25 delta (new vs old): ZERO everywhere

0 lib diffs (1526 keys), 0 CLI diffs (400 keys). No key where M25
accepts and R3 rejects or vice versa; no byte, length, walk, or
decode-ret difference on any probed input. M25's observable API/CLI
behavior is identical to R3's. (Sources moved: dec/enc/cli md5s all
differ from R3; header unchanged. Whatever u21 SHAPE-R12 changed is
not observable through this battery — see limitations.)

## B10 END-cut cell (standing triage flag, not a defect)

Same 4 mids as R3: E-z16-pre26, E-endcut1-z16/z64/z256 (port 90000 =
full cap-prefix, apple 0). Port follows SPECFINAL S2.4-fallback / S4.8
exhaustion verbatim; apple fails closed. Both libs identical (D-EQ) =>
pre-existing, not M25, not a regression. Harness MUST NOT assert
apple-parity on this cell until the spec-vs-apple gap closes.

## B10a entry-gate note (unchanged)

2^31-1 -> apple traps (port ret0, FAIL-CLOSED-OK); >= 2^31 -> both
ret0 (MATCH). Same 16/14/5 split as R3.

## B12 SHAPE-R12 note (new surface, all equal)

S1 compares every port fixture stream (levels 0/1/5/9 x 7 inputs) at
the byte level between M25 and R3 libs: 28/28 identical, so encode
shape (RAW/COMP choice, block splits, lengths) is unchanged. S2
compares CLI enc bytes across 4 selectors x 13 inputs (empty..1M,
zeros/rand/text/pattern): 52/52 identical, and every M25 output walks
and decodes exactly like R3's (52 W-EQ) and like apple (52 D-MATCH3).
4 RT-FAILs are all empty-input artifact: enc(empty)=1B 0xFF both,
dec(0xFF)=exit10 0B on BOTH CLIs while all three libs ret 0 — the
pre-existing zero-output exit discipline (ret 0 -> exit 10), not a
behavior delta. Genuine RT is 48/48.

## Delta vs R3 (1158 legacy + 324 huge/lib + 348 CLI keys baseline)

- B1..B9: ZERO delta (counts, classes, wall-stripped logs identical).
- Lib (B10/B10a rerun): zero new-vs-old delta (648/648 EQ); same 4-mid
  triage flag, no new flags.
- CLI (B11 + ladders rerun): 0 diffs M25-vs-R3 vs 7 diffs M17-vs-R2;
  the 7 all resolved to both-exit0-exact (reach preserved, no new
  rejects, no change on invalid-huge, garbage, trunc, enc-side).
- SHAPE (B12 new): 80/80 equal; encode/decode/walk shape identical.
- R3 report erratum: ladder key total is 45 (13+4+6+4+12+6, verified
  in R3 logs), not 39 as printed in APIFUZZ-R3.md. R4 ran the same 45
  (KEY-lists identical). Counts-only doc fix; no behavior impact.

## Repros (from tmp/apifuzz/round4/)

- Worker: `cc -O2 -std=c11 -Wall -Wextra -Ibuild/include
  -o af_worker_r4 af_worker.c build/liblzmesh.a` (old-lib worker:
  same with `-I../round3/build/include .../liblzmesh.a.r3`)
- Legacy: `python3 apifuzz.py Bn` (B1..B9); logs in logs/Bn.log
- Huge-walk: `python3 hugefuzz.py B10|B10a|B11|B11b|B11c|B11d|B11e|B11f|B11g`
- Shape: `python3 shapefuzz.py S1|S2` (logs B12-S1/B12-S2)
- MAX demo: 27B zeros-MAX COMP -> BOTH CLIs exit0 2G-1 zeros
  (`frozen/port_cli.r4` vs `../round3/frozen/port_cli.r3`)
- END-cut cell: `E-endcut1-z16` in logs/B10.log (port 90000 vs apple 0)
- Empty discipline: `printf '' | port_cli enc e01 | port_cli dec e01`
  -> exit 10 both builds, libs ret 0

## Build state

- Port: live-tree M25 state. `make all` in round4/build/ exit 0, zero
  warnings. Sources at copy: dec 201963d4 enc 47194ba7 cli 631efd22
  (all differ from R3-frozen: tree moved); header b0b9838b UNCHANGED.
  Extracted .o members match live .a members (dec 439f6a75 enc
  da0d28b4) => R4 build == live code (.a md5 diff is ar timestamps).
  port_cli r4 == live prebuild bit-identical (5b1a98b9, cmp clean).
  Frozen: liblzmesh.a.r4 (04a0fc8d), port_cli.r4, lzmesh.h,
  *.prebuild. Non-git tree; version = M25 live state pinned by md5s.
- Harness: round4/af_worker.c + apifuzz.py (R3 copies, worker repoint)
  + hugefuzz.py (CLI_OLD->r3, CLI_NEW->r4) + shapefuzz.py (new B12).
  R3 files untouched.

## Unresolved / limitations

1. M25 sources moved but behavior is identical through this battery:
   SHAPE-R12's observable effect (if any) lies outside B1-B12 (e.g.
   internal-only refactor, perf, or a surface this battery doesn't
   probe such as >1MB CLI-only shapes or bench timing). Not a defect
   finding — a coverage boundary.
2. B12-S2 inputs cap at 1M (kept small for walk/dec worker caps);
   multi-GB shape equality rests on B11b..g zeros-COMP (byte-exact)
   plus S1/S2 small-matrix equality.
3. B10 END-cut cell still awaits spec-side ruling (port==spec).
4. RSS is peak resident (ru_maxrss); pure-virtual allocs invisible —
   but no OOM/hang/crash observed, which is the graded property.
5. RLIMIT_AS/malloc-failure injection unavailable on this macOS;
   malloc-fail paths untested directly.
6. Valid walks above MAX still untestable (single-block C3 cap; no
   encoder emits valid >MAX walks) — same as R3.

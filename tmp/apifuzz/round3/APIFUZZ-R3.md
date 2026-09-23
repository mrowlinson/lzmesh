# APIFUZZ-R3 — STAGE-6 API edge fuzz on M17 build (huge-walk cap + NULL/trunc/alias/boundary + delta vs R2)

## Verdict: GREEN on contract, M17 cap VERIFIED (caps, never OOMs)

4534 worker/CLI procs. New-vs-old lib: ZERO delta on all 1447 lib keys
(B1..B9 rerun cell-identical to R2 + B10 289/289 walk-EQ + 289/289
decode-EQ). New-vs-old CLI: 7 diffs, one M17 signature — new CLI
decodes valid walks through full MAX (2G-1, byte-exact), old CLI fails
closed above MAX-1024. All invalid huge-walks (to 214G from 8KB) fail
closed on BOTH CLIs: exit 10, <=2MB RSS, <0.2s. Zero true defects on
the new build; zero crash/hang/OOM/chatter on either target. One
spec-triage flag (B10 END-cut cell, pre-existing both libs, port
matches SPECFINAL text over apple).

## Counts

Legacy rerun (identical keys to R2, R3 worker+lib):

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
| total | 1158 | 667 | 119 | 61 (+2) | 311 (same roots as R2) |

New R3 batteries:

| battery | keys | result |
|---|---|---|
| B10 lib huge-walk (289 corpus x walk new+old, dec new+old+apple) | 289 | 289 W-EQ, 289 D-EQ, 285 MATCH, 4 DIVERGE (1 cell) |
| B10a arg-caps (NULL x 2^31-1..2^64-1) | 35 | 16 MATCH, 14 FAIL-CLOSED-OK, 5 PORT-ONLY-OK |
| B11 CLI cap (289 dec + 14 enc, new+old CLI) | 303 | 0 diffs, all CAP-OK, 12 RT-OK |
| B11b..g valid-huge ladder + old-boundary bisection | 39 | 7 diffs (single M17 signature) |

Zero-class (new build): PORT-CRASH 0, PORT-OOB 0, PORT-ERRNO 0,
PORT-SRCMUT 0, PORT-NONDET 0, TIMEOUT 0, CLI exits subset of {0,10}
in 700+ CLI runs, CLI chatter 0, RSS-flag 0. Apple crashed 14 in B10a
(M1 NULL-gate SIGSEGV, port ret0) + 119 in B1..B9 rerun (same as R2).

## Cap-behavior verdict: PASS (must cap, not OOM)

Invalid huge-walks — tiny input, framing-valid giant walk (ds-flip of
COMP keeps END-exact since COMP len comes from fo, not ds):

| input | slen | walk | new CLI | old CLI |
|---|---|---|---|---|
| dsflip s104 ds=MAX | 81B | 2G-1 | exit10 0B 1.8MB 0.04s | same |
| H-multi2xMAX | 161B | 4.3G | exit10 0B 1.8MB 0.02s | same |
| H-multi100xMAX | 8001B | 214G | exit10 0B 2.0MB 0.02s | same |
| crafted COMP ds=MAX+1 / 0xFFFFFFFF | ~30B | 0 (C3 guard) | exit10 | same |
| crafted RAW ds=MAX | 7B | 0 (END-inexact) | exit10 | same |

14/289 corpus mutants walk >= MAX32; all fail closed fast and bounded
on both CLIs. No malloc-failure crash, no hang, no swap death.

Valid huge-walks — output-proportional RSS is legitimate, and bytes
are exact (roundtrip + sha verified vs input):

| stream | slen | walk/out | new CLI | old CLI |
|---|---|---|---|---|
| zeros 16M/64M/256M COMP | 27B | 16M/64M/256M | exit0 exact, RSS ~= out | same |
| zeros 1G..MAX-1K COMP | 27B | 1G..2G-1K | exit0 exact | same (exit0 exact) |
| zeros MAX-768..MAX COMP | 27B | ..2G-1 | exit0 exact (2.15GB RSS / 7.8s at MAX) | exit10 0B 1.7MB 0.15s |
| enc zeros 2G / 3G (src gate) | 2-3GB in | reject | exit10 both (S6.5 src-side gate) | same |

Old-CLI fail-closed boundary bracketed to (MAX-1024, MAX-768]
= (2147482623, 2147482879]: passes at MAX-1K, fails at MAX-768 and
everything probed above (MAX-512/511/256/64/1/0). Every old failure
is clean (exit 10, 0 bytes, instant, ~1.7MB) — under-reach, not
unsafety. Mechanism (which pad/overflow) needs the port_cli.c diff;
out of this lane (build+run only).

Selector forms (enc 'A'): e01/E01/0xe01/0XE01/e00/E09 all exit0 same
7B; bare '1' exit10 (full-only); 'zz' exit10; new==old all 8.

## M17 delta (new vs old CLI)

7 diffs, all one signature — valid walk in (MAX-1024, MAX]: new
exit0 + full correct output, old exit10 + empty. Keys: dec-compMAX,
dec-MAXm64, dec-MAXm1, dec-MAXm256, dec-MAXm768, dec-MAXm512,
dec-MAXm511. Direction: M17 EXTENDS correct reach to full MAX; it
does not newly reject anything (no key where new fails and old
succeeds). Invalid-huge handling identical (both capped). Lib delta
is exactly zero (B1..B10: 1447/1447 EQ), so the merge's observable
effect is CLI-dec-only on valid near-MAX walks.

## B10 END-cut cell (triage flag, not a defect)

4/4 DIVERGE are one cell: COMP stream with END cut off and ds > cap
(z16/z64/z256 pre26: port 90000 = full cap-prefix, apple 0). Port
follows SPECFINAL S2.4-fallback / S4.8 exhaustion verbatim
(END-less probe -> written==cap ? written : 0); apple fails closed.
Old lib byte-identical (D-EQ) => pre-existing, not M17, not a
regression. R2 never probed it (D_TRUNC prefixes skipped near-full
COMP). END-cut with ds<cap MATCHes (both 0: s104/s106/s101/s14);
payload-cut MATCHes (both 0). Flag for spec side (spec-vs-apple gap:
spec text sanctions the port's answer); harness MUST NOT assert
apple-parity on this cell until the gap closes.

## B10a entry-gate note (S6.5/Q22 confirmed on apple)

cap/len = 2^31-1 -> apple traps (SIGSEGV, port ret0, FAIL-CLOSED-OK);
>= 2^31 -> both ret0 (MATCH): exact bit31 flip on E_NS_LEN_F,
D_ND_CAP, D_NS_LEN. E_ND_CAP_F traps at all 5 huge caps (encode gate
is src-side-only per Q22; small src => no gate => M1 trap). Port
ret0 on all 35; W_NS_LEN (incl len 2^64-1) ret0 wall0.

## Delta vs R2 (1158 keys, 2316 procs baseline)

- B1..B9: ZERO delta (counts, classes, root causes identical).
- Lib (B10 new surface): zero new-vs-old delta (578/578 EQ); 1 new
  triage flag (END-cut cell, pre-existing both libs).
- CLI (B11 new surface + ladder): 7 diffs, all M17 extended-reach;
  no new rejects, no behavior change on invalid-huge, garbage,
  trunc, valids <= MAX-1024, enc-side, or selector forms.
- R2 limit #3 (E_NS_LEN bare len0 stricter-than-oracle) unchanged;
  still spec-flagged, not a defect.
- Corpus note: port enc emits COMP for 64K+ zero runs (s16 27B) and
  27B for 256M zeros — u10/u11 COMP path live; apple emits RAW for
  tiny/rand (TIER-2 veto), matching S5.3.

## Repros (from tmp/apifuzz/round3/)

- Worker: `cc -O2 -std=c11 -Wall -Wextra -Ibuild/include
  -o af_worker_r3 af_worker.c build/liblzmesh.a` (old-lib worker:
  same with `-I../round2/build/include .../liblzmesh.a.r2`)
- Legacy: `python3 apifuzz.py Bn` (B1..B9); logs in logs/Bn.log
- Huge-walk: `python3 hugefuzz.py B10|B10a|B11|B11b|B11c|B11d|B11e|B11f|B11g`
- 81B->2G-1 walk: flip ds of X_HEX-104 dump to MAX, feed W_STDIN /
  `port_cli dec e01` (exit 10, ~1.8MB)
- M17 demo: 27B zeros-MAX COMP -> new CLI exit0 2G-1 zeros, R2 CLI
  exit10 empty (`frozen/port_cli.r3` vs `../round2/frozen/port_cli.r2`)
- END-cut cell: `E-endcut1-z16` in logs/B10.log (port 90000 vs apple 0)

## Build state

- Port: live-tree M17 state. `make all` in round3/build/ exit 0, zero
  warnings. Sources at copy: dec 2cebd683 enc a8c6e7c9 cli 9b51f788
  (all differ from R2-frozen: tree moved). Extracted .o members match
  live .a members (dec c2d50667 enc 14c10693) => R3 build == live
  code (.a md5 diff is ar timestamps). port_cli r3 == live prebuild
  bit-identical (b083aea9). Frozen: liblzmesh.a.r3 (980bb5de),
  port_cli.r3, lzmesh.h, *.prebuild. Non-git tree; version = M17 live
  state pinned by these md5s.
- Harness: round3/af_worker.c (R2 worker + W_STDIN/D_STDIN/X_HEX) +
  round3/apifuzz.py (WORKER repoint) + round3/hugefuzz.py (289-mutant
  shared lib+CLI corpus, B10/B10a/B11/B11b-g). R2 files untouched.

## Unresolved / limitations

1. Old-CLI flip point bracketed to a 256-wide window, not exact;
   mechanism needs source diff (out of lane).
2. Valid walks above MAX untestable: single-block capped by C3, and
   replicated multi-block zeros-COMP does not decode (exit 10 both
   CLIs); genuine multi-block valids covered small only (H-validx2,
   87B->1025B, both exit0). No encoder emits valid >MAX walks.
3. B10 END-cut cell awaits spec-side ruling (port==spec, apple!=spec).
4. RSS measured is peak resident (ru_maxrss); pure-virtual allocs
   (untouched mallocs) are invisible to it — but no OOM, hang, or
   crash was observed in any run, which is the graded property.
5. RLIMIT_AS/malloc-failure injection unavailable on this macOS
   (ulimit -v rejected); malloc-fail paths untested directly.

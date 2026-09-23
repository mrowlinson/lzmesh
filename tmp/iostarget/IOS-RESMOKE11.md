# IOS-RESMOKE11.md — round11 rebuild + re-verify + sim re-smoke (M30)

Date: 2026-09-17. Lane: iOS re-smoker round11 (STAGE-6 BUILD, BIG).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE10.md`
(round10 M29, 446/446).
Code: **M30** (MERGE-M30 ACCEPTED enc-u27 SHAPE-R12CD wide-gap
rep-chain: U23-R12C interior G>=3 + U23-R12D lead L>=3 via
first/non-first lit esc3 + 255-chain rest, tok all-eq->REPEAT incl
tc==1, U27-REM9 rlast>=10 native, at 1/5/9, L0 out; u6v NOT final
-> no dec merge).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M30 build pins; sha256 unless noted):
- enc `5e130757…` (md5 `b385f105…` — the exact bytes round10 logged
  as the 10:37 racer, now merged) 4219 lines / 156281 B, mtime
  10:37:36, stable 10:37–10:59 (no racer this round)
- dec `2d962b7f…` 1515 lines (== M27/M28/M29), mtime 08:38
- cli `c1d663cb…` 226 lines (== M21–M29),
  header `c5f46459…` 70 lines (== M21–M29)
- DECISIONS `0ead0b28…` (md5 `7076ca9f…`) 1050 lines, ends at M30
  (entry 10:42)
- test-lane-owned post-merge re-pin 10:47 (`test_m26_shaper12b_veto.c`
  G3-12 3 pins -> COMP-exact, `test_m30_*.c` present): read as pin
  source + fresh-compiled cross-check only, not shipped
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)
- Binary identity: NEW (enc changed) — host_cli `464e2bbe…`,
  sim-arm64 build product `412c7d0e…` (staged signed copy
  `a2b10416…`); round10 staged copies untouched on disk

RACER NOTE: none. Enc/dec/DECISIONS mtimes frozen for the whole
session (build 10:49, sim run 10:53–10:59, all after the 10:42 M30
entry). Artifacts + smoke pure M30. Test-lane `.c` edits 10:47 are
that lane's own files, consumed here as read-only pins.

## 0. Task flush log

- T1 DONE 10:49: M30 LANDED pre-session (DECISIONS 10:42, zero wait).
  u27 R12CD ACCEPTED oracle-identical; all 5 COMP EXP hexpins + 6
  veto + G3-flip constructions in-lane (`tests/unit/test_m30_*.c`,
  `test_m26_shaper12b_veto.c` — portrepo build files, no oracle
  contact).
- T2 DONE 10:49: rebuild exit 0, zero warnings; host_cli + signed
  sim_cli staged; growth is u27 `__text` only (see §2).
- T3 DONE 10:50: verify exit 0 (7.0 / 14.0-ld / 7.0, no forbidden
  syms, `nm -u` 19/19/18 identical, 129 globals = 126 + 3 u27).
- T4 DONE 10:59: host dry-run 558/558 (after fixing 2 own-Arithmetic
  pin typos, bytes were correct) + sim 558/558, exit 0.
- T5 DONE (this file).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 10:49. Log: `ios/build/resmoke11-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 68,168 B (65,048, +3,120) | 91,816 B (91,664, +152) |
| sim-arm64 | 71,096 B (67,976, +3,120) | 109,112 B (108,952, +160) |
| sim-x86_64 | 76,752 B (73,144, +3,608) | 75,368 B (71,120, +4,248) |

Real growth is the u27 section (`__text` +2,692 on sim-arm64,
4219-line enc, old-vs-new `size -m` on staged copies): libs
+3.1–3.6 KB all slices. No boundary event this round (`__TEXT`
65536 both rounds) — device/sim-arm64 CLIs grow by code bytes only
(+152/+160). x86_64 CLI +4,248 is that slice's fatter codegen for
the same section (its lib grew most too, +3,608). No anomaly.

Host baseline `resmoke11/host_cli` (macOS `cc`, same sources/flags)
exit 0, zero warnings (log: `host-build.log`). Round10 baseline
survived `clean` (separate dir). Full suite pre-passed on host
558/558 (`run11h.sh`, log: `hostdry.log`) before the sim run.

Cross-check (not shipped, `resmoke11/t_veto` + `t_cd`, fresh-built
from portrepo `tests/unit/*.c` + current src): m30 veto 18/18,
m30 COMP 21/21 — pins agree with the CLI path; the 2 host-dry
misses were this lane's own n-arithmetic typos (TIER n15 not 16,
TR2 n35 not 38), vector bytes already correct.

Hygiene: `src/*.o` droppings present (mtime 10:37:41, not this lane's —
some lane built in-src); untouched, and this lane's build uses
explicit `-o` under `ios/build/` only.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke11-verify.log`.

## 3. Symbols: PASS — undefined zero delta (9th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` on all three CLIs: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a` (all three slices probed
  individually); 129 `_lzmesh_*` globals per `.a` (was 126: +3 new
  `_lzmesh_u27_want` / `_lzmesh_u27_emit` / `_lzmesh_u27_layout`
  from the u27 section — same harmless-in-a-`.a` class as before).
- Undefined syms identical to RESMOKE2–10 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new imports.

## 4. Smoke: PASS — 558/558 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — two sims booted this run, bare
`booted` ambiguous — ad-hoc-signed copy under `ios/build/resmoke11/`,
explicit UDID, shell stdio redirect; runner: `ios/build/resmoke11/
run11.sh`, vectors: `gen11.py`, log: `run.log`)

Prior 446 reproduced with ZERO drift (every frozen pin held —
u27 fires only where u12/u15/u18/u19/u21/u23 want==0, as M30 T1 predicts):
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc).
- n032768 vector, e05: ROUNDTRIP-OK (59 B enc).
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.
- M21 behavior holds: ascii60 at e01/e05/e09 encodes to 39 B COMP
  (e00 stays RAW 66 B). Full-only boundary: bare 5, e02 reject with
  enc exit 10 + zero stdout (2/2). Empty e05: enc exit 0, 1 B out.
- M16 periodic pins hold: p2n35 e05 25 B, p7n100 e05 31 B,
  zeros100 e05 23 B — all ROUNDTRIP-OK, stderr silent.
- M24 E2a u22 remainder (frozen): 16393 e00 27 B freeze; slivers
  16394-16397 41/42/43/44 B; 49162-49165 67/68/69/70 B; non-sliver
  schedule 16398/16399 49 B, 22027/32768/49153/49154 53 B,
  49166/49167 75 B, 62880/62881/62882/65535 79 B; layout pins
  `fffd3f`/`fffd7f` hold. All ROUNDTRIP-OK, sim==host each.
- M24 U10-CNT frozen: 65536 e00 65542 B, 70000 e00 70006 B
  (both n+6 RAW), ROUNDTRIP-OK, sim==host byte-identical.
- run22 e05 23 B pin: ROUNDTRIP-OK + ZA-unused base.
- M22 SHAPE-R k-run rep-chain (E2c veto intact): r24 e00 30 B RAW /
  e01/e05/e09 25 B COMP + layout hexpin `0e000e00414207470240`
  EXACT; r3x10 e05 27 B / e00 36 B; r12+20 e05 26 B / e00 38 B;
  r4x8 e01/e05/e09 **38 B RAW** (E2c rlast-8 veto live) / e00 38 B;
  r6x6 42 B RAW all sels (rlast-6 veto live) — all ROUNDTRIP-OK,
  stderr silent, sim==host byte-identical.
- M29 E2b-TERM (frozen): n39/n107 32 B COMP x e01/e05/e09, n307
  36 B COMP x e01/e05/e09, e00 RAW n+6, bo/fo + term hexpins EXACT,
  TIER-veto n19/n27 RAW, determinism, o32 decode pin byte-exact;
  ABC family 32 B COMP x e01/e05/e09 + e00 RAW45 + layout hexpin
  EXACT + determinism. All green, sim==host each.
- M21 SHAPE-P-SUF, zero drift: e05 sweep p9..32 @ n100 pinned exact
  p+29 (38..61 B, 24/24 COMP); e01 spot p9/16/24/31/32 + e09 spot
  p9/16/24/32 all COMP incl **p31e01 60 B**; boundaries p9n35 RAW
  41 B / p9n36 COMP 37 B / p32n58 RAW 64 B / p32n59 RAW 65 B;
  e00-RAW p9n100 / p32n100 = 106 B each.
- M25 SHAPE-R12 + M27 u24 TOKREPEAT (frozen): lead1a 25 B, lead1b
  26 B, lead1c 26 B, lead1d 26 B, lead2 27 B, litsingle 26 B,
  single3 31 B (x e01/e05/e09); e00 RAW n+6 x7; modes hexpin
  `43470248` PASS. All ROUNDTRIP-OK, sim==host byte-identical.
- M26 SHAPE-R12B (frozen): 27/29/29/29/31/35/28 B COMP x e01/e05/
  e09 + e00 RAW n+6 x7 + lit3 determinism. All ROUNDTRIP-OK,
  sim==host byte-identical.
- e00 vectors (frozen): all 10 `tests/unit/vectors/*.bin` @ e00
  ROUNDTRIP-OK (7/13/20/33/29/29/29/33/33/59 B — identical to
  RESMOKE10), sim==host 10/10.
- L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
  16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
  RESMOKE10), sim==host 9/9.
- M16 ZA vectors on sim: V1 40B -> 41 B exact, V2 40B -> 43 B
  exact, flats same, fo==bo sb>0 refuse both sides,
  unused-nonempty 22 zeros exact, ib0 refuse — 14/14 total,
  stderr silent on accepts.

M30 SHAPE-R12CD (112 checks, all green — every sim byte equals the
in-lane EXP pin, which M30 T5 proved byte-identical to oracle enc):
- A1 [X1,Y1,Z1,A30] n33: **27 B COMP** x e01/e05/e09 (tc1-REPEAT
  modes 0x08), ROUNDTRIP-OK, stderr silent, sim==host x3; e00
  stays RAW39. Full-hex EXACT on sim bytes (tag 01 ds33 bo16 fo16,
  lit 58 59 5a 41, tok C7, len 00 14, modes 0800, footer 1/2/4/0).
- B [A20,X1,Y1,Z1,B12] n35: **30 B COMP** x e01/e05/e09 (R12C
  modes 0), ROUNDTRIP-OK, sim==host x3; e00 stays RAW41.
  Full-hex EXACT (ds35 bo19 fo19, tok 07 C7, len 0a 01 02).
- C [X1,A20,Y1,Z1,W1,B12] n36: **31 B COMP** x e01/e05/e09
  (mixed lead+interior), ROUNDTRIP-OK, sim==host x3; e00 stays
  RAW42. Full-hex EXACT (ds36 bo20 fo20, tok 47 C7).
- LR [X1,Y1,Z1,A10,B10,C10] n33: **30 B COMP** x e01/e05/e09
  (len-REPEAT modes 0x40, rlast-10 boundary), ROUNDTRIP-OK,
  sim==host x3; e00 stays RAW39. Full-hex EXACT (tok c7 47 47).
- E [A300,X1,Y1,Z1,B12] n315: **34 B COMP** x e01/e05/e09 (5B len
  esc), ROUNDTRIP-OK, sim==host x3; e00 stays RAW321. Full-hex
  EXACT (ds315 bo23 fo23, len ff 22 01 00 00 01 02).
- G3 flip [A14,X1,Y2,B14] n31 (the M30-accepted flip, m26-veto ->
  COMP): **30 B COMP** x e01/e05/e09, ROUNDTRIP-OK, sim==host x3;
  e00 stays RAW37. Full-hex EXACT (ds31 bo19 fo19, lit 41 58 59
  59 42, tok 07 C7, len 04 01 04).
- Determinism: A1 + E + G3 sim 2x identical.
- Vetoes (RAW n+6 x e01/e05/e09, all ROUNDTRIP-OK, sim==host each):
  TIER n15 -> 21 B, lit-HUF n42 -> 48 B, REM8 n31 -> 37 B,
  REM9/LR-9 n32 -> 38 B (knife-edge vs LR rlast-10 COMP, + sim 2x
  determinism), trailing-short n15 -> 21 B, trailing-r2 n35 ->
  41 B.
- m26-veto-hold guards (stay RAW n+6 despite the R12C/D close):
  G3-111 n27 -> 33 B, lead-L3-111 n27 -> 33 B, lead-L3-12 n27 ->
  33 B, all x e01/e05/e09 ROUNDTRIP-OK, sim==host each.

Mutant agreement sweep (sources frozen: p9n36-e05 37B, z62881-e00
79B 3-block, p2n35-e05 25B): 51-mutant trunc/flip sweep over three
valid COMP encodings, each decoded on sim AND host: **51/51 agree**
(46 refuse rc=10, 5 accept rc=0 with byte-identical output — the
accepts are the SAME 5 as RESMOKE5–10: z62881
tr28/tr32/tr77/tr78/fl78, multi-block prefix decode per S4.8
END-return). The u27 merge flipped ZERO mutant cells. Zero crashes
(all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates): prefix caps (ascii60-e00 cap 10, p9n36-e05 cap 5,
rc=0) + mutants-with-env (tr04 cap 100, tr00 cap 64, rc=10 both
sides).

Sim-vs-host enc bytes: 231/231 byte-identical across every valid
roundtrip cell (180 prior + 51 new: 24 COMP + 27 veto; host CLI
built in-lane, same sources/flags, zero warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE10.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: undefined-set none — `nm -u` identical on all three
  slices (ninth round with zero import delta). Globals 126 -> 129
  (+3 `_lzmesh_u27_*` from the u27 section, expected, same
  harmless-in-a-`.a` class).
- Sizes: libs +3.1–3.6 KB all slices (u27 `__text` +2,692);
  sim-arm64/device CLIs +160/+152 (code only, no boundary cross),
  x86_64 CLI +4,248 (fatter codegen, same section).
- Binaries: new md5s (enc changed — no identity expected this
  round; round10's logged 10:37 racer bytes are exactly what M30
  merged, closing that loop).
- Smoke: 446 -> 558 checks (+112, all new, ZERO drift on 446
  frozen). New: (1) 6 COMP-exact cells x e01/e05/e09 + e00 RAW
  (36 roundtrip + 12 e00 + 24 host-agree); (2) 6 full-hex pins
  (sim bytes == M30-T5 oracle-proven EXP bytes); (3) 9 veto/guard
  RAW cells x e01/e05/e09 (54 roundtrip + agree); (4) 4 sim
  determinism pins. The G3 flip cell is new to the sim suite (no
  prior sim pin to flip — the unit-test flip is test-lane-owned
  and already re-pinned there).
- Coverage hardened: R12CD exact pins (27/30/31/30/34/30 COMP +
  e00 RAWs + full-hex layouts) + veto RAWs (incl REM9/LR-9
  knife-edge 9-vs-10 + G3-111/L3 hold-guards) + o32 term pin
  carried; mutant sweep still 51/51 same-5.
- Hygiene: M30 awaited zero-min (landed pre-session, built current);
  no racer this round (src frozen 10:37–10:59); host dry-run 558/558
  pre-passed (2 own-pin typos caught there, bytes correct); run log
  kept (`resmoke11/run.log`).

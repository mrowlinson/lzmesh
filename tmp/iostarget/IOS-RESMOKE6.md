# IOS-RESMOKE6.md — round6 rebuild + re-verify + sim re-smoke (M24)

Date: 2026-09-17. Lane: iOS re-smoker round6 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE5.md`
(round5 M22, 248/248).
Code: **M24** (MERGE-M24 dec-u6q P1-mech e00-overlong-FAIL + ZA-slack
tolerance + enc-u22 E2a-remainder SPLITMIN-9/RAWMAX-12 RAW-tail;
port_cli M20 env-cap carried).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M24 close pins, stable start-to-finish):
- enc `c226da…` 2704 lines (M24: u22 +44 over M22 2660), mtime 08:39:24
- dec `2d962b…` 1515 lines (M23 u6r + M24 u6q over M22 1506), mtime 08:38:22
- cli `c1d663…` 226 lines (== M21/M22), header `c5f464…` 70 (== M21/M22)
- DECISIONS `3b5d4f…` 655 lines, ends at M24 (entry 08:43:38)
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)

RACER NOTE: none. Src bytes were already in place when the M24 entry
landed (enc/dec mtimes 08:38–08:39, entry 08:43:38); close pins taken
08:44:38 are byte-identical post-smoke (08:52, incl DECISIONS
`3b5d4f…`, no M25). All artifacts + smoke below are pure M24.

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 08:45. Log: `ios/build/resmoke6-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 55,096 B (54,976) | 91,224 B (91,224) |
| sim-arm64 | 57,792 B (57,664) | 92,008 B (92,008) |
| sim-x86_64 | 61,952 B (61,776) | 62,496 B (62,496) |

Growth negligible: libs +120/+128/+176 (u22 tail section + u6q
2 hunks); all three CLIs byte-identical sizes to R5.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke6-verify.log`.

## 3. Symbols: PASS — zero delta (4th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device + sim-arm64 CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a`.
- Undefined syms identical to RESMOKE2/3/4/5 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new symbols.

## 4. Smoke: PASS — 284/284 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — four sims booted this run, bare
`booted` would be ambiguous — ad-hoc-signed copy under
`ios/build/resmoke6/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke6/run.sh`, vectors: `gen.py`, log: `run.log`)

Prior 4/4 reproduced (nvec e05 sizes frozen):
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc —
  unchanged vs RESMOKE5).
- n032768 vector, e05: ROUNDTRIP-OK (59 B enc — unchanged).
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

M21 behavior holds: ascii60 at e01/e05/e09 encodes to 39 B COMP
(e00 stays RAW 66 B). Full-only boundary: bare 5, e02 reject with
enc exit 10 + zero stdout (2/2). Empty e05: enc exit 0, 1 B out.

M16 periodic pins hold: p2n35 e05 25 B, p7n100 e05 31 B,
zeros100 e05 23 B — all ROUNDTRIP-OK, stderr silent.

M24 E2a u22 remainder (new — M22 TAIL13 27/53 pins SUPERSEDED,
expected: R7-oracle split sizes per M24 T5/T6; the 5 stale m22-e2a
unit pins assert the refuted absorbs — test-lane-owned):
- 16393 e00: 27 B single-block FREEZE pin, ROUNDTRIP-OK.
- Slivers 16394/16395/16396/16397 e00: 41/42/43/44 B 2-block,
  ROUNDTRIP-OK, sim==host byte-identical each.
- 49162/49163/49164/49165 e00: 67/68/69/70 B 3-block (new pins),
  ROUNDTRIP-OK, sim==host byte-identical each.
- Non-sliver schedule frozen: 16398/16399 49 B, 22027/32768/
  49153/49154 53 B, 49166/49167 75 B, 62880/62881/62882/65535 79 B
  (16399/32768/49153/49154/49167 newly pinned exact this round).
- Layout pins hold: blk1 `fffd3f` in z22027 + z62881 encodings,
  blk2 `fffd7f` in z62881 (u22 touched tails only, not blk1/blk2).
- All ROUNDTRIP-OK byte-exact, stderr silent (21/21 cells).

M24 U10-CNT frozen (new pins): 65536 e00 65542 B, 70000 e00 70006 B
(both n+6 RAW), ROUNDTRIP-OK, sim==host byte-identical.

run22 e05 23 B pin (new): ROUNDTRIP-OK + ZA-unused base.

M22 SHAPE-R k-run rep-chain, zero drift: r24 e00 30 B RAW /
e01/e05/e09 25 B COMP + layout hexpin `0e000e00414207470240`
EXACT; r3x10 e05 27 B / e00 36 B; r12+20 e05 26 B / e00 38 B;
r4x8 e01/e05/e09 28 B each / e00 38 B — all ROUNDTRIP-OK, stderr
silent, sim==host byte-identical.

M21 SHAPE-P-SUF, zero drift: e05 sweep p9..32 @ n100 pinned exact
p+29 (38..61 B, 24/24 COMP); e01 spot p9/16/24/31/32 + e09 spot
p9/16/24/32 all COMP incl **p31e01 60 B**; boundaries p9n35 RAW
41 B / p9n36 COMP 37 B / p32n58 RAW 64 B / p32n59 RAW 65 B;
e00-RAW p9n100 / p32n100 = 106 B each.

e00 vectors (frozen): all 10 `tests/unit/vectors/*.bin` @ e00
ROUNDTRIP-OK (7/13/20/33/29/29/29/33/33/59 B — identical to
RESMOKE5), sim==host 10/10.

L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
RESMOKE5), sim==host 9/9.

M16 ZA vectors on sim (new — forges verbatim ex test_m16_mtf_za.c,
in-portrepo; u6q P1-P5 overlong/slack forges are merge-transient
with no kept bytes, not reproducible from this lane):
- V1 40B -> 41 B exact, V2 40B -> 43 B exact (MTF dedup bytes
  incl byte39=C / byte41=E), sim-exact + sim==host (4/4).
- V1/V2 flats (fo==bo, 35B, no lanes) -> same 41/43 B exact (4/4).
- fo==bo sb>0: sim + host both rc=10 zero-stdout (2/2).
- unused-nonempty (run22 base + 5B valid lanes, 28B) -> 22 zeros
  exact, sim + host (2/2); ib0 variant both rc=10 (2/2).
- 14/14 total, stderr silent on accepts.

Mutant agreement sweep (z62881 src still 79B 3-block; cuts adapt):
51-mutant trunc/flip sweep over three valid COMP encodings,
each decoded on sim AND host: **51/51 agree** (46 refuse rc=10,
5 accept rc=0 with byte-identical output — the accepts are the
SAME 5 as RESMOKE5: z62881 tr28/tr32/tr77/tr78/fl78, multi-block
prefix decode per S4.8 END-return). u6q flipped ZERO mutant cells.
Zero crashes (all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates — as RESMOKE5): prefix caps (ascii60-e00 cap 10,
p9n36-e05 cap 5, rc=0) + mutants-with-env (tr04 cap 100, tr00
cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 104/104 byte-identical across every valid
roundtrip cell (host CLI built in-lane, same sources/flags, zero
warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE5.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (fourth
  round with zero symbol delta).
- Sizes: libs +120/+128/+176, CLIs ±0 on all slices (u22 + u6q
  are small additive sections/hunks).
- Smoke: 248 -> 284 checks (+36). One merge-predicted behavior
  delta, verified sim==host byte-exact: E2a sliver re-split (u22):
  16394-16397 27->41/42/43/44 B, 49165 53->70 B. Everything else
  frozen (nvec e05 33/33/59, ascii60 66/39, M16 25/31/23, SUF p+29
  + p31e01 60 B, boundaries 41/37/64/65, L0 sweep, unit-vector
  sizes, SHAPE-R family + layout hexpin, `fffd3f`/`fffd7f` pins).
- u6q decode-side: zero observable delta on this lane's sweep —
  same 5 mutant accepts, ZA suite green both directions.
- Coverage hardened: E2a-tail exact pins (41/42/43/44 +
  67/68/69/70 + 16393 freeze), 5 new mid-schedule pins
  (16399/32768/49153/49154/49167), U10-CNT RAW pins
  (65536/70000), run22 23 B pin, and a 14-check ZA decode-exact
  suite (V1/V2 + flats + sb>0/ib0 refuses + unused-nonempty).
- Hygiene: no mid-run racers (close pins == post-smoke pins);
  host baseline built in-lane; run log kept
  (`resmoke6/run.log`).

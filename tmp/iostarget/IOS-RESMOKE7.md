# IOS-RESMOKE7.md — round7 rebuild + re-verify + sim re-smoke (M25)

Date: 2026-09-17. Lane: iOS re-smoker round7 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE6.md`
(round6 M24, 284/284).
Code: **M25** (MERGE-M25 enc-u21 SHAPE-R12 k-run rep-chain with
lead-short r0 in {1,2} + isolated interior singletons at 1/5/9,
U21-LIT2 oracle-confirmed; dec byte-identical to M24; port_cli M20
env-cap carried).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M25 close pins, stable start-to-finish):
- enc `01261f…` 3007 lines (M25: u21 +303 over M24 2704), mtime 08:53:54
- dec `2d962b…` 1515 lines (== M24), mtime 08:38:22
- cli `c1d663…` 226 lines (== M21/M22/M24), header `c5f464…` 70 (== M21/M22/M24)
- DECISIONS `b15e133…` 711 lines, ends at M25 (entry 08:59:08)
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)

RACER NOTE: none. Close pins taken 09:06 are byte-identical
post-smoke (09:11+, incl DECISIONS `b15e133…`, no M26). All
artifacts + smoke below are pure M25.

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 09:06. Log: `ios/build/resmoke7-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 57,568 B (55,096) | 91,384 B (91,224) |
| sim-arm64 | 60,256 B (57,792) | 92,168 B (92,008) |
| sim-x86_64 | 64,640 B (61,952) | 62,648 B (62,496) |

Growth: libs +2472/+2464/+2688 (u21 292-line section + want/seam
route hunks); CLIs +160/+160/+152 on all slices.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke7-verify.log`.

## 3. Symbols: PASS — zero delta (5th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device + sim-arm64 CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a`.
- Undefined syms identical to RESMOKE2/3/4/5/6 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new symbols.

## 4. Smoke: PASS — 341/341 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — three sims booted this run incl a
tvOS sim, bare `booted` would be ambiguous — ad-hoc-signed copy under
`ios/build/resmoke7/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke7/run.sh`, vectors: `gen.py`, log: `run.log`)

Prior 284/284 reproduced (every pin frozen):
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc —
  unchanged vs RESMOKE6).
- n032768 vector, e05: ROUNDTRIP-OK (59 B enc — unchanged).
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
- M22 SHAPE-R k-run rep-chain, zero drift: r24 e00 30 B RAW /
  e01/e05/e09 25 B COMP + layout hexpin `0e000e00414207470240`
  EXACT; r3x10 e05 27 B / e00 36 B; r12+20 e05 26 B / e00 38 B;
  r4x8 e01/e05/e09 28 B each / e00 38 B — all ROUNDTRIP-OK,
  stderr silent, sim==host byte-identical (u19/u21 disjoint
  confirmed: u19 cells frozen).
- M21 SHAPE-P-SUF, zero drift: e05 sweep p9..32 @ n100 pinned exact
  p+29 (38..61 B, 24/24 COMP); e01 spot p9/16/24/31/32 + e09 spot
  p9/16/24/32 all COMP incl **p31e01 60 B**; boundaries p9n35 RAW
  41 B / p9n36 COMP 37 B / p32n58 RAW 64 B / p32n59 RAW 65 B;
  e00-RAW p9n100 / p32n100 = 106 B each.
- e00 vectors (frozen): all 10 `tests/unit/vectors/*.bin` @ e00
  ROUNDTRIP-OK (7/13/20/33/29/29/29/33/33/59 B — identical to
  RESMOKE6), sim==host 10/10.
- L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
  16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
  RESMOKE6), sim==host 9/9.
- M16 ZA vectors on sim: V1 40B -> 41 B exact, V2 40B -> 43 B
  exact, flats same, fo==bo sb>0 refuse both sides,
  unused-nonempty 22 zeros exact, ib0 refuse — 14/14 total,
  stderr silent on accepts.

M25 SHAPE-R12 (new — 7 cells x e01/e05/e09 + e00, 56 checks +
determinism = 57):
- lead1a [1,12,12] n25: 26 B COMP x3, e00 RAW 31 B.
- lead1b [1,10,10,10] n31: 28 B COMP x3, e00 RAW 37 B.
- lead1c [1,12,20] n33: 27 B COMP x3, e00 RAW 39 B.
- lead1d [1,8,8,8,8] n33: 29 B COMP x3, e00 RAW 39 B.
- lead2 [2,12,12] n26: 27 B COMP x3, e00 RAW 32 B.
- litsingle [12,1,12] n25 (U21-LIT2): 26 B COMP x3, e00 RAW 31 B.
- single3 [9,1,9,1,9,1,9] n39 (U21-LIT2 x3): 31 B COMP x3,
  e00 RAW 45 B.
- All ROUNDTRIP-OK byte-exact, stderr silent, sim==host
  byte-identical each (28/28); lit2 determinism sim 2x identical.
- Note re M25 T5: the lane's 7 cells pinned 26/27/26/24/27/31/30 B
  with a lead1-family tok-REPEAT style delta vs oracle
  (U21-TOKREPEAT, G8-class, both legs exact); this lane's cells are
  independently chosen (26/28/27/29/27/26/31 B) and pin port-side
  bytes only — no oracle contact from this lane.

Mutant agreement sweep (z62881 src still 79B 3-block; cuts adapt):
51-mutant trunc/flip sweep over three valid COMP encodings,
each decoded on sim AND host: **51/51 agree** (46 refuse rc=10,
5 accept rc=0 with byte-identical output — the accepts are the
SAME 5 as RESMOKE5/6: z62881 tr28/tr32/tr77/tr78/fl78, multi-block
prefix decode per S4.8 END-return). u21 flipped ZERO mutant cells.
Zero crashes (all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates — as RESMOKE6): prefix caps (ascii60-e00 cap 10,
p9n36-e05 cap 5, rc=0) + mutants-with-env (tr04 cap 100, tr00
cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 132/132 byte-identical across every valid
roundtrip cell (host CLI built in-lane, same sources/flags, zero
warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE6.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (fifth
  round with zero symbol delta).
- Sizes: libs +2472/+2464/+2688, CLIs +160/+160/+152 on all
  slices (u21 292-line section + want/seam route hunks).
- Smoke: 284 -> 341 checks (+57). One merge-predicted behavior
  delta, verified sim==host byte-exact: SHAPE-R12 short-bearing
  k-run COMP (u21): 7 new cells flip RAW n+6 -> COMP
  26/28/27/29/27/26/31 B at e01/e05/e09, e00 stays RAW. Everything
  else frozen (nvec e05 33/33/59, ascii60 66/39, M16 25/31/23,
  E2a-tail 41/42/43/44 + 67/68/69/70 + 16393 freeze + schedule,
  U10-CNT, run22 23 B, SHAPE-R family + layout hexpin, SUF p+29
  + p31e01 60 B, boundaries 41/37/64/65, L0 sweep, unit-vector
  sizes, `fffd3f`/`fffd7f` pins, ZA suite).
- u21 decode-side: N/A (encode-only merge; dec byte-identical to
  M24) — mutant sweep confirms zero decode drift (same 5 accepts).
- Coverage hardened: R12 exact pins (26/28/27/29/27/26/31 COMP +
  e00 RAW n+6 x7) incl two U21-LIT2 shapes (interior singleton +
  3x singleton) + lit2 determinism spot.
- Hygiene: no mid-run racers (close pins == post-smoke pins);
  host baseline built in-lane; run log kept
  (`resmoke7/run.log`).

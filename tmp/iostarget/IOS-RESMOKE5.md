# IOS-RESMOKE5.md — round5 rebuild + re-verify + sim re-smoke (M22)

Date: 2026-09-17. Lane: iOS re-smoker round5 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE4.md`
(round4 M21, 201/201).
Code: **M22** (MERGE-M22 enc-u19 SHAPE-R k-run rep-chain COMP at
1/5/9 + enc-u20 E2a e00-L0 S5.4 budget-split multi-block; dec-u6p
unchanged; port_cli M20 env-cap carried).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (start pins):
- enc `3f17f3…` 2660 lines (M22: u19 +252, u20 sched), mtime 08:08:36
- dec `429322…` 1506 lines (== M21, unchanged), mtime 07:46:20
- cli `c1d663…` 226 lines (== M21), header `c5f464…` (== M21)
- DECISIONS `c528e0…`, ends at M22
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0

RACER NOTE (RESMOKE2-class, clean separation): `src/lzmesh_dec.c`
grew 1506 -> 1508 lines (`429322…` -> `c89dba…`) at 08:19:35, AFTER
every artifact was built (iOS CLIs 08:17:05–08:17:07, host_cli +
sim_cli copy 08:17:45). DECISIONS.md unchanged (`c528e0…`, still
ends at M22) — the +2 lines are unmerged, next-round-owned. All
artifacts + smoke below are pure M22. Close pins otherwise
identical to start (enc `3f17f3…`, cli `c1d663…`, header
`c5f464…`). Sim run completed 08:21.

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 08:17.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 54,976 B (51,016) | 91,224 B (91,016) |
| sim-arm64 | 57,664 B (53,704) | 92,008 B (91,800) |
| sim-x86_64 | 61,776 B (57,176) | 62,496 B (58,192) |

Growth expected: u19 +252-line SHAPE-R section + u20 E2a
sched/blocksize since M21. Modest vs M21 jump (libs +3.9K/+4.0K/
+4.6K; CLIs +208/+208/+4,304 — x86_64 CLI absorbs most).

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).

## 3. Symbols: PASS — zero delta (3rd round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device + sim-arm64 CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a`.
- Undefined syms identical to RESMOKE2/3/4 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new symbols.

## 4. Smoke: PASS — 248/248 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — three sims booted this run, bare
`booted` would be ambiguous — ad-hoc-signed copy under
`ios/build/resmoke5/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke5/run.sh`, vectors: `gen.py`, log: `run.log`)

Prior 4/4 reproduced (nvec e05 sizes newly pinned, frozen):
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc —
  unchanged vs RESMOKE4).
- n032768 vector, e05: ROUNDTRIP-OK (59 B enc — unchanged).
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

M21 behavior holds: ascii60 at e01/e05/e09 encodes to 39 B COMP
(e00 stays RAW 66 B). Full-only boundary: bare 5, e02 reject with
enc exit 10 + zero stdout (2/2). Empty e05: enc exit 0, 1 B out.

M16 periodic pins hold: p2n35 e05 25 B, p7n100 e05 31 B,
zeros100 e05 23 B — all ROUNDTRIP-OK, stderr silent.

M22 E2a L0 budget-split (new — M19 27/53 pins SUPERSEDED, expected:
oracle-confirmed 3-block bytes per M22 T6, same bytes the stale
m19-m12 unit pins assert against — test-lane-owned):
- Sliver absorb (U20-TAIL13): n=16393..16397 e00 all 27 B
  single-block, ROUNDTRIP-OK, sim==host byte-identical each.
- n=16398 e00: 49 B 2-block. n=22027 e00: 53 B ([16385,5642]).
  n=49165 e00: 53 B 2-block. n=49166 e00: 75 B 3-block.
  n=62880/62881/62882/65535 e00: 79 B 3-block each
  ([16385,32768,tail]).
- All ROUNDTRIP-OK byte-exact, stderr silent, sim==host
  byte-identical (13/13 cells).
- Layout pins: blk1 `fffd3f` present in z22027 + z62881 encodings,
  blk2 `fffd7f` in z62881 (replaces M19 `ffcd7a` pin, which was
  the even-split blk1 shape).

M22 SHAPE-R k-run rep-chain (new — all ROUNDTRIP-OK, stderr
silent, sim==host byte-identical):
- r12+12 n24: e00 30 B RAW; e01/e05/e09 25 B COMP each + layout
  hexpin `0e000e00414207470240` (ds24 bo14 fo14, lit 41 42,
  tok 07 47, len 02, modes 0x40 — M22 T5 layout EXACT).
- r3x10 n30: e05 27 B, e00 36 B RAW.
- r12+20 n32: e05 26 B, e00 38 B RAW.
- r4x8 n32: e01/e05/e09 28 B each (new pin), e00 38 B RAW.

M21 SHAPE-P-SUF, zero drift: e05 sweep p9..32 @ n100 now pinned
exact p+29 (38..61 B, 24/24 COMP); e01 spot p9/16/24/31/32 + e09
spot p9/16/24/32 all COMP incl **p31e01 60 B**; boundaries
p9n35 RAW 41 B / p9n36 COMP 37 B / p32n58 RAW 64 B / p32n59
RAW 65 B; e00-RAW p9n100 / p32n100 = 106 B each.

e00 vectors (sizes newly pinned): all 10 `tests/unit/vectors/*.bin`
@ e00 ROUNDTRIP-OK (7/13/20/33/29/29/29/33/33/59 B — identical to
RESMOKE4), sim==host 10/10.

L0 zeros sweep @ e00 (sizes newly pinned): n=21/22/100/258/259/
300/4096/8192/16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B —
identical to RESMOKE4), sim==host 9/9.

Mutant agreement sweep (z62881 src now 79B 3-block; cuts adapt):
51-mutant trunc/flip sweep over three valid COMP encodings,
each decoded on sim AND host: **51/51 agree** (46 refuse rc=10,
5 accept rc=0 with byte-identical output — the accepts are all
z62881 tail damage: tr28/tr32/tr77/tr78/fl78, multi-block
prefix decode per S4.8 END-return, same class as RESMOKE4's 6).
Zero crashes (all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates, bare `DECODE_SIZE` does not — as RESMOKE4): prefix
caps (ascii60-e00 cap 10, p9n36-e05 cap 5, rc=0) + mutants-with-
env (tr04 cap 100, tr00 cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 93/93 byte-identical across every valid
roundtrip cell (host CLI built in-lane pre-racer, same
sources/flags, zero warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE4.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (third
  round with zero symbol delta).
- Sizes: libs +3.9K/+4.0K/+4.6K, CLIs +208/+208/+4.3K (u19
  +252-line section + u20 sched; x86_64 CLI absorbs most).
- Smoke: 201 -> 248 checks (+47). Two expected behavior deltas,
  both merge-predicted, both verified sim==host byte-exact:
  (1) L0 e00 n>=16398 re-split (E2a): 62880 27->79 B,
  62881/62882 53->79 B, `ffcd7a` -> `fffd3f`/`fffd7f` pins;
  (2) k-run shapes at L1/L5/L9 now COMP (SHAPE-R): n24 30->25 B
  + 28/27/26 B family pins. Everything else frozen (nvec e05
  33/33/59, ascii60 66/39, M16 25/31/23, SUF p+29 + p31e01 60 B,
  boundaries 41/37/64/65, L0 sweep, unit-vector sizes).
- Coverage hardened: nvec e05, unit-vector e00, L0-sweep, and
  SUF-sweep sizes all upgraded from reported-only to exact pins;
  r4x8n32 newly pinned 28 B.
- Hygiene: mid-run dec racer (+2 lines, 08:19:35) landed AFTER
  all builds — artifacts pure M22, documented above; host
  baseline built in-lane pre-racer; run log kept
  (`resmoke5/run.log`).

# IOS-RESMOKE8.md — round8 rebuild + re-verify + sim re-smoke (M27)

Date: 2026-09-17. Lane: iOS re-smoker round8 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE7.md`
(round7 M25, 341/341).
Code: **M27** (MERGE-M27 enc-u24 U21-TOKREPEAT + enc-u26 E2c S5.4
take-gate over M26 u23 SHAPE-R12B; dec byte-identical to M24;
port_cli M20 env-cap carried; u25 reads-only, nothing merged).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M27 build pins):
- enc `9302f4…` 3407 lines (M27: u24 6 hunks + u26 2 hunks over M26
  3369), mtime 09:39:55, stable 09:39:55–09:47:24+ (quiescence watch)
- dec `2d962b…` 1515 lines (== M24/M25/M26), mtime 08:38:22
- cli `c1d663…` 226 lines (== M21/M22/M24/M25/M26), header `c5f464…`
  70 lines (== M21/M22/M24/M25/M26)
- DECISIONS `fd8159…` 845 lines, ends at M27-Close (entry 09:43:27)
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)

RACER NOTE: mergeround15 landed M27 mid-watch (DECISIONS 774 -> 845
lines at 09:43:27, enc stable 09:39:55). Quiescence confirmed 09:47
(DECISIONS stable 4 min, enc stable 7.5 min, M27 entry Closed, u25
reads-only) — build started after. POST-SMOKE racer: enc moved again
09:57:31 (`028b4ee7…`, 3407 -> 3834 lines, +427) with NO new DECISIONS
entry (still `fd8159…`, ends at M27). Artifacts below are pure M27 by
mtime ordering: all six slices + host_cli + sim_cli built 09:48:07–
09:50:25, before the 09:57 move; sim run used those binaries only.
Next round must rebuild (post-09:57 bytes are unmerged/untracked here).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 09:48. Log: `ios/build/resmoke8-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 60,696 B (57,568) | 91,544 B (91,384) |
| sim-arm64 | 63,368 B (60,256) | 92,328 B (92,168) |
| sim-x86_64 | 68,088 B (64,640) | 66,896 B (62,648) |

Growth vs M25: libs +3128/+3112/+3448 (u23 ~350-line section +
u24/u26 hunks; enc 3007 -> 3407 lines); arm64 CLIs +160/+160;
x86_64 CLI +4248 (codegen/padding distribution across slices —
`__text`: device 40,632, sim-arm64 43,280, sim-x86_64 48,567,
first recording; new-code liveness in the sim slice is proven
behaviorally by the R12B/TOKREPEAT/E2c pins in §4, not by size).

Host baseline `resmoke8/host_cli` (macOS `cc`, same sources/flags)
exit 0, zero warnings (log: `host-build.log`). M25 baseline
`resmoke7/host_cli` survived `clean` (separate dir) and served as
the pre/post oracle for §4 deltas. Full suite pre-passed on host
407/407 (`run8h.sh`, log: `hostdry.log`) before the sim run.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke8-verify.log`.

## 3. Symbols: PASS — zero delta (6th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` on all three CLIs: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a` (all three slices probed
  individually); 124 `_lzmesh_*` globals per `.a` (5 public + 119
  non-static lane helpers — helpers grew with the u21/u23 sections,
  same harmless-in-a-`.a` class as the ~110 noted in IOS-BUILD.md).
- Undefined syms identical to RESMOKE2/3/4/5/6/7 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new symbols.

## 4. Smoke: PASS — 407/407 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — three sims booted this run incl a
tvOS sim, bare `booted` would be ambiguous — ad-hoc-signed copy under
`ios/build/resmoke8/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke8/run8.sh`, vectors: `gen8.py`, log: `run.log`)

Prior 341 reproduced (every pin frozen except the merge-predicted
M26/M27 deltas below):
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc —
  unchanged).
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
- M22 SHAPE-R k-run rep-chain (M27 E2c delta isolated to r4x8):
  r24 e00 30 B RAW / e01/e05/e09 25 B COMP + layout hexpin
  `0e000e00414207470240` EXACT (modes 0x40 kept — u19 untouched);
  r3x10 e05 27 B / e00 36 B (rlast 10 kept); r12+20 e05 26 B /
  e00 38 B (rlast 20 kept); r4x8 e01/e05/e09 **38 B RAW** (was 28 B
  COMP — E2c rlast-8 veto, matches M27 T4) / e00 38 B — all
  ROUNDTRIP-OK, stderr silent, sim==host byte-identical.
- M27 E2c witness r6x6 n36 (new, 8 checks): 42 B RAW at
  e01/e05/e09/e00 (rlast 6 <10 veto, matches M27 T4 6x6->RAW42).
- M21 SHAPE-P-SUF, zero drift: e05 sweep p9..32 @ n100 pinned exact
  p+29 (38..61 B, 24/24 COMP); e01 spot p9/16/24/31/32 + e09 spot
  p9/16/24/32 all COMP incl **p31e01 60 B**; boundaries p9n35 RAW
  41 B / p9n36 COMP 37 B / p32n58 RAW 64 B / p32n59 RAW 65 B;
  e00-RAW p9n100 / p32n100 = 106 B each.
- M25 SHAPE-R12 (M27 u24 TOKREPEAT delta, lead1-family only):
  lead1a [1,12,12] n25 **25 B** (was 26); lead1b [1,10,10,10] n31
  **26 B** (was 28); lead1c [1,12,20] n33 **26 B** (was 27);
  lead1d [1,8,8,8,8] n33 **26 B** (was 29); lead2 27 B, litsingle
  26 B, single3 31 B all FROZEN; e00 stays RAW n+6 x7. Modes hexpin
  `43470248` (tok-REPEAT + modes 0x48) PASS on lead1a-e05 —
  corroborates the u24 recoding independently of the merge lane.
  All ROUNDTRIP-OK, sim==host byte-identical. (Deltas confirmed
  against M25 `resmoke7/host_cli`: 26/28/27/29 pre, all COMP.)
- e00 vectors (frozen): all 10 `tests/unit/vectors/*.bin` @ e00
  ROUNDTRIP-OK (7/13/20/33/29/29/29/33/33/59 B — identical to
  RESMOKE7), sim==host 10/10.
- L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
  16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
  RESMOKE7), sim==host 9/9.
- M16 ZA vectors on sim: V1 40B -> 41 B exact, V2 40B -> 43 B
  exact, flats same, fo==bo sb>0 refuse both sides,
  unused-nonempty 22 zeros exact, ib0 refuse — 14/14 total,
  stderr silent on accepts.

M26 SHAPE-R12B (new — 7 cells x e01/e05/e09 + e00, 56 checks +
determinism = 57):
- r12Ba lead-[1,1] [1,1,12,12] n26: 27 B COMP x3, e00 RAW 32 B
  (M25 baseline: 32 B RAW — genuine u23 flip; size coincides with
  the M26 veto cell 27 B).
- r12Bb interior-r2 [9,2,9,9] n29: 29 B COMP x3, e00 RAW 35 B
  (M25: 35 B RAW; coincides with M26 g2b 29 B).
- r12Bc interior-r2 [12,2,20] n34: 29 B COMP x3, e00 RAW 40 B
  (M25: 40 B RAW).
- r12Bd lead-[1,1] [1,1,10,10,10] n32: 29 B COMP x3, e00 RAW 38 B
  (M25: 38 B RAW).
- r12Be double-r2 [10,2,10,2,10] n34: 31 B COMP x3, e00 RAW 40 B
  (M25: 40 B RAW).
- r12Bf double-r2 [12,2,12,2,12] n40: 35 B COMP x3, e00 RAW 46 B.
- r12Bg lead-[1,1] [1,1,9,9,9] n29: 28 B COMP x3, e00 RAW 35 B.
- All ROUNDTRIP-OK byte-exact, stderr silent, sim==host
  byte-identical each (28/28); lit3 determinism sim 2x identical.
- Cells independently chosen (port-side pins only, no oracle
  contact — same discipline as the R12 suite in RESMOKE7).
- Spares probed-flipping but unpinned: [1,1,8,8,8,8] 30 B,
  [1,1,12,20] 28 B, [20,2,12,12] 32 B (all x3, roundtrip-ok).
- Boundary notes (probed, stay RAW n+6 at 1/5/9 — u23 does not
  fire): [12,1,1,12], [2,1,12,12], [12,2,1,12], [9,1,2,9,9],
  [1,2,12,12], [8,2,8,8], [12,2,12] (contrast: [12,2,20] flips).

Mutant agreement sweep (sources frozen: p9n36-e05 37B, z62881-e00
79B 3-block, p2n35-e05 25B): 51-mutant trunc/flip sweep over three
valid COMP encodings, each decoded on sim AND host: **51/51 agree**
(46 refuse rc=10, 5 accept rc=0 with byte-identical output — the
accepts are the SAME 5 as RESMOKE5/6/7: z62881
tr28/tr32/tr77/tr78/fl78, multi-block prefix decode per S4.8
END-return). u23/u24/u26 flipped ZERO mutant cells. Zero crashes
(all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates — as RESMOKE7): prefix caps (ascii60-e00 cap 10,
p9n36-e05 cap 5, rc=0) + mutants-with-env (tr04 cap 100, tr00
cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 164/164 byte-identical across every valid
roundtrip cell (host CLI built in-lane, same sources/flags, zero
warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE7.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (sixth
  round with zero symbol delta).
- Sizes: libs +3128/+3112/+3448, arm64 CLIs +160/+160, x86_64 CLI
  +4248 (u23 section + u24/u26 hunks; enc 3007 -> 3407 lines).
- Smoke: 341 -> 407 checks (+66). Three merge-predicted behavior
  deltas, all verified sim==host byte-exact against the M25
  baseline binary: (1) SHAPE-R12B short-gap k-run COMP (u23): 7 new
  cells flip RAW n+6 -> COMP 27/29/29/29/31/35/28 B at e01/e05/e09,
  e00 stays RAW; (2) TOKREPEAT (u24): R12 lead1-family
  26/28/27/29 -> 25/26/26/26 B + modes 0x48, rest frozen;
  (3) E2c take-gate (u26): r4x8 28 B COMP -> 38 B RAW at 1/5/9 +
  new r6x6 witness 42 B RAW. Everything else frozen (nvec e05
  33/33/59, ascii60 66/39, M16 25/31/23, E2a-tail 41/42/43/44 +
  67/68/69/70 + 16393 freeze + schedule, U10-CNT, run22 23 B,
  SHAPE-R kept family + layout hexpin, SUF p+29 + p31e01 60 B,
  boundaries 41/37/64/65, L0 sweep, unit-vector sizes,
  `fffd3f`/`fffd7f` pins, ZA suite).
- u23/u24/u26 decode-side: N/A (encode-only merges; dec
  byte-identical to M24) — mutant sweep confirms zero decode drift
  (same 5 accepts).
- Coverage hardened: R12B exact pins (27/29/29/29/31/35/28 COMP +
  e00 RAW n+6 x7) incl lead-[1,1] x3, interior-r2 x2, double-r2 x2
  + lit3 determinism spot; TOKREPEAT modes pin; E2c RAW pins.
- Hygiene: M27 built after quiescence (DECISIONS + enc stable);
  post-smoke enc racer (09:57, +427 lines, no DECISIONS entry)
  contained by mtime ordering — artifacts + smoke pure M27;
  host dry-run 407/407 pre-passed; run log kept (`resmoke8/run.log`).

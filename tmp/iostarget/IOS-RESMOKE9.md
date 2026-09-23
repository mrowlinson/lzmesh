# IOS-RESMOKE9.md — round9 rebuild + re-verify + sim re-smoke (M28-reverted)

Date: 2026-09-17. Lane: iOS re-smoker round9 (STAGE-6 BUILD, BIG).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE8.md`
(round8 M27, 407/407).
Code: **M28-reverted** (MERGE-M28 REFUSED u25 E2b SHAPE-R-TERM on
compverify refutation, M17 precedent — tree reverted to M27-green;
enc 3407 lines / 127544 B + 1-byte em-dash comment fix; dec/cli/
header byte-identical to M27; port_cli M20 env-cap carried).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M28-reverted build pins; sha256 unless noted):
- enc md5 `85b3f000…` 3407 lines / 127544 B, mtime 10:05 (revert),
  stable 10:05–10:19 (sha256 unrecoverable post-racer — see RACER
  NOTE; md5 measured pre-move at 10:08 + 10:12)
- dec `2d962b…` 1515 lines (== M27), mtime 08:38
- cli `c1d663…` 226 lines (== M21/M22/M24/M25/M26/M27),
  header `c5f464…` 70 lines (== M21–M27)
- DECISIONS `bda38ab7…` 928 lines, ends at M28-Close (entry 10:08)
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)
- Binary identity: round9 host_cli + sim_cli md5-IDENTICAL to
  round8 (`453cd2c4…` / `5a31660e…`) — the revert is code-identical
  to M27 (comment-only delta, zero codegen drift)

RACER NOTE: post-smoke enc move 10:19 (`1a70a47f…` md5, 3407 ->
3826 lines, +419, NO new DECISIONS entry — still `bda38ab7…`,
ends at M28-Close; stable 10:19–10:21+). Same class as round8's
09:57 racer. Artifacts below are pure M28-reverted by mtime
ordering: all six slices + host_cli + sim_cli built 10:12,
before the move; sim run 10:1x–10:20 used those binaries only
(md5-verified identical to round8 M27 binaries). Next round
must rebuild (post-10:19 bytes are unmerged/untracked here).

## 0. Task flush log

- T1 DONE 10:11: M28 LANDED 10:08 (within 15-min cap, ~3.5-min
  wait). u25 E2b SHAPE-R-TERM REFUSED on compverify — tree
  REVERTED to M27-green. Round9 builds the reverted tree +
  E2b-TERM vectors from M28 T5/T5b pins (all in-lane from
  DECISIONS.md, no oracle contact).
- T2 DONE 10:12: rebuild exit 0, zero warnings, sizes
  byte-identical to round8 M27.
- T3 DONE 10:14: verify exit 0 (7.0 / 14.0-ld / 7.0, no
  forbidden syms, `nm -u` 19/19/18 identical, 124 globals).
- T4 DONE 10:20: host dry-run 426/426 + sim 426/426, exit 0.
- T5 DONE (this file).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 10:12. Log: `ios/build/resmoke9-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 60,696 B (60,696) | 91,544 B (91,544) |
| sim-arm64 | 63,368 B (63,368) | 92,328 B (92,328) |
| sim-x86_64 | 68,088 B (68,088) | 66,896 B (66,896) |

Sizes byte-identical to round8 (revert == M27 code; the 1-byte
em-dash comment fix does not reach codegen — and both CLIs are
md5-identical to round8's, see VERSION NOTE).

Host baseline `resmoke9/host_cli` (macOS `cc`, same sources/flags)
exit 0, zero warnings (log: `host-build.log`), md5-identical to
`resmoke8/host_cli`. Round8 baseline survived `clean` (separate
dir). Full suite pre-passed on host 426/426 (`run9h.sh`, log:
`hostdry.log`) before the sim run.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke9-verify.log`.

## 3. Symbols: PASS — zero delta (7th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` on all three CLIs: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a` (all three slices probed
  individually); 124 `_lzmesh_*` globals per `.a` (5 public + 119
  non-static lane helpers — same harmless-in-a-`.a` class as the
  ~110 noted in IOS-BUILD.md).
- Undefined syms identical to RESMOKE2/3/4/5/6/7/8 on all three
  slices (`_memcpy` present all, `_bzero` absent from sim-x86_64
  only; raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new symbols.

## 4. Smoke: PASS — 426/426 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — two sims booted this run, bare
`booted` ambiguous — ad-hoc-signed copy under `ios/build/resmoke9/`,
explicit UDID, shell stdio redirect; runner: `ios/build/resmoke9/
run9.sh`, vectors: `gen9.py`, log: `run.log`)

Prior 407 reproduced with ZERO drift (every pin frozen — the
revert is behavior-identical to M27, as M28 T6 predicts):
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
- M22 SHAPE-R k-run rep-chain (E2c veto intact — the u25
  veto-removal was reverted with everything else): r24 e00 30 B
  RAW / e01/e05/e09 25 B COMP + layout hexpin
  `0e000e00414207470240` EXACT; r3x10 e05 27 B / e00 36 B;
  r12+20 e05 26 B / e00 38 B; r4x8 e01/e05/e09 **38 B RAW**
  (E2c rlast-8 veto live) / e00 38 B; r6x6 42 B RAW all sels
  (rlast-6 veto live) — all ROUNDTRIP-OK, stderr silent,
  sim==host byte-identical.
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
  RESMOKE8), sim==host 10/10.
- L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
  16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
  RESMOKE8), sim==host 9/9.
- M16 ZA vectors on sim: V1 40B -> 41 B exact, V2 40B -> 43 B
  exact, flats same, fo==bo sb>0 refuse both sides,
  unused-nonempty 22 zeros exact, ib0 refuse — 14/14 total,
  stderr silent on accepts.

M28 E2b-TERM (new — 19 checks, all green):
- n39 shape (32x0x23 + 3xAA + 4xBB, the refused u25 cell):
  **45 B RAW** at e01/e05/e09/e00 (the merge-refused COMP35 is
  gone — reverted tree emits the M28-T6 live pre-image),
  ROUNDTRIP-OK byte-exact, stderr silent, sim==host x4.
- r0-sweep siblings (same 3-run family): n19 25 B, n27 33 B,
  n107 113 B, n307 313 B — all RAW n+6 at e05, ROUNDTRIP-OK,
  sim==host byte-identical each.
- term39 determinism: sim 2x identical.
- Oracle-32B decode pin (M28 T5b hex, forged in-lane — no oracle
  contact): sim-dec e05 rc=0, stderr silent, output BYTE-EXACT
  n39 input; host agrees byte-exact (2 checks). Corroborates the
  merge's "port decodes oracle's 32B byte-exact" leg on-device.
- E2c-veto coherence (M28 T5 passing-legs, re-confirmed on sim):
  F2-analog r4x8 RAW38 + r6x6 RAW42 + F6-analog r3x10 COMP27
  kept — the veto-removal direction died with the revert, and
  the restored u26 veto holds (matches M28 T6 m27-e2c-veto
  corroboration).

Mutant agreement sweep (sources frozen: p9n36-e05 37B, z62881-e00
79B 3-block, p2n35-e05 25B): 51-mutant trunc/flip sweep over three
valid COMP encodings, each decoded on sim AND host: **51/51 agree**
(46 refuse rc=10, 5 accept rc=0 with byte-identical output — the
accepts are the SAME 5 as RESMOKE5/6/7/8: z62881
tr28/tr32/tr77/tr78/fl78, multi-block prefix decode per S4.8
END-return). The revert flipped ZERO mutant cells. Zero crashes
(all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates — as RESMOKE8): prefix caps (ascii60-e00 cap 10,
p9n36-e05 cap 5, rc=0) + mutants-with-env (tr04 cap 100, tr00
cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 172/172 byte-identical across every valid
roundtrip cell (164 prior + 8 new term cells; host CLI built
in-lane, same sources/flags, zero warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE8.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (seventh
  round with zero symbol delta).
- Sizes: none — all six artifacts byte-identical to round8
  (M28-reverted == M27 code; comment-only 1-byte delta).
- Binaries: round9 host_cli + sim_cli md5-IDENTICAL to round8's —
  strongest possible revert-fidelity proof, independently of the
  merge lane's 21/21 behavior check.
- Smoke: 407 -> 426 checks (+19). ZERO behavior drift on the
  prior 407 (every exact-size pin held, mutant accepts identical)
  — the u25 refusal/revert is a precise no-op on all previously
  pinned behavior. New coverage, all green: (1) n39 refused-cell
  pins RAW45 x4 sels (guards the E2b-TERM live pre-image: any
  future re-merge attempt must flip these to a *self-decoding*
  COMP, not back to the refused COMP35); (2) r0-sweep RAW pins
  n19/27/107/307; (3) oracle-32B decode-exact pin (true E2b
  packing decodes on-device — the target the u25 rework must
  match per M28 T5b); (4) term determinism spot.
- Coverage hardened: E2b-TERM exact pins (45/25/33/113/313 RAW +
  e00 RAW45) + 32B decode pin close the M28-T4 coverage gap
  (n39-shape pins) on the iOS side; unit/battery pins remain
  test-lane-owned per M28.
- Hygiene: M28 awaited in-cap (~3.5 min) and built after Close;
  post-smoke enc racer (10:19, +419 lines, no DECISIONS entry)
  contained by mtime ordering + binary-md5 proof — artifacts +
  smoke pure M28-reverted; host dry-run 426/426 pre-passed;
  run log kept (`resmoke9/run.log`).

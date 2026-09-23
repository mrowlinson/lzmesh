# IOS-RESMOKE4.md — round4 rebuild + re-verify + sim re-smoke (M21)

Date: 2026-09-17. Lane: iOS re-smoker round4 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE.md`
(round4 M14, boundary matrix), `IOS-RESMOKE2.md` (M16, 41/41),
`IOS-RESMOKE3.md` (M19, 26/26).
Code: **M21** (MERGE-M21 enc-u18 SHAPE-P-SUF: p-periodic 9..32
non-run single-token new-dist + suffix lanes COMP at L1/L5/L9; dec-u6p
lenbytes/mc+2 u32-wrap split; port_cli M20 env-cap carried).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits (tmp/portrepo is not a
checkout — `git status` reports no repo).

VERSION NOTE: M21 state confirmed at run start and stable throughout
(shas pinned at start AND close, identical: enc `9f0c70…`,
dec `429322…`, cli `c1d663…`, header `c5f464…`, DECISIONS
`7dee69…`; lines enc 2353 / dec 1506 / cli 226 match M21;
DECISIONS.md ends at M21). Mtimes drift vs the M21 close note
(enc 07:30:09 vs 07:18:32, dec 07:46:20 vs 07:25:03) is
pre-existing run-start state (re-copied same bytes + a sibling host
rebuild at 07:49:52) — zero movement during this run, cf. RESMOKE2's
mid-run racer. iOS build completed 07:50.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 51,016 B (46,728) | 91,016 B (74,368) |
| sim-arm64 | 53,704 B (49,416) | 91,800 B (91,528) |
| sim-x86_64 | 57,176 B (52,344) | 58,192 B (53,824) |

Growth expected: u18 +336-line SUF section + u6p wrap-split since
M19. Note: device CLI +16,648 B vs +272 sim-arm64 — the mirror of
RESMOKE2's sim-arm64 +17K note (that round device grew only +464).
The two arm64 CLIs have now converged (91.0K/91.8K); codegen
variance, not a gate failure (symbols stay libc-only, §3; sim
bytes match host exactly, §4).

## 3. Symbols: PASS — zero delta (2nd round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device + sim-arm64 CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms (`_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size`) present in each `.a`.
- Undefined syms identical to RESMOKE2/3 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior 17/17/16 convention
  plus dyld/guard lines — same sets). No new symbols of any kind.

## 4. Smoke: PASS — 201/201 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — three sims booted this run, bare
`booted` would be ambiguous — ad-hoc-signed copy under
`ios/build/resmoke4/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke4/run.sh`, vectors: `gen.py`, log: `run.log`)

Prior 4/4 reproduced:
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B enc —
  unchanged vs RESMOKE3).
- n032768 vector, e05: ROUNDTRIP-OK (59 B enc — unchanged).
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

M21 BEHAVIOR DELTA (stale-pin catch, verified lane behavior — not a
sim defect): ascii60 at e01/e09 now encodes to **39 B COMP** (was
66 B RAW all prior rounds). Root: ascii60 (`ABCDEFGHIJ`×6) is
period-10 n=60, inside u18's p 9..32 window. Probed both sides:
host AND sim emit 39 B byte-identical at e01/e05/e09, all six legs
roundtrip byte-exact, stderr silent. Runner pins updated 66->39
plus new ascii60e05 case; e00 stays RAW 66 B (SUF fires at 1/5/9
only). First run caught it 195/197; final gate 201/201.

Full-only boundary (M14 contract, spot re-check): bare 5, e02
reject with enc exit 10 + zero stdout (2/2). Empty e05: enc exit
0, 1 B out.

M16 periodic pins hold: p2n35 e05 25 B, p7n100 e05 31 B,
zeros100 e05 23 B — all ROUNDTRIP-OK, stderr silent.

M12 multi-block holds: z62880 e00 27 B, z62881 e00 53 B (blk1
`ffcd7a` pin re-green), z62882 e00 53 B (newly pinned, was
reported-only) — all ROUNDTRIP-OK byte-exact.

M21 SHAPE-P-SUF (new this round — M21 proof family
`tile(bytes(range(p)))`, all ROUNDTRIP-OK, stderr silent):
- e05 sweep p9..32 @ n100: 24/24 COMP, sizes exactly linear
  38..61 B (p+29), each sim==host byte-identical.
- e01 spot p9/16/24/31/32, e09 spot p9/16/24/32 @ n100: 9/9
  COMP, sizes level-independent (== e05 cells); **p31e01 60 B**
  (M21 L1 take-point pin, port-side value).
- Boundaries @ e05 (M21 pins, all exact): p9n35 RAW 41 B,
  p9n36 COMP 37 B, p32n58 RAW 64 B, p32n59 RAW 65 B.
- e00-RAW pins: p9n100 / p32n100 e00 = 106 B (n+6) each.

e00 vectors (new this round):
- All 10 `tests/unit/vectors/*.bin` @ e00: ROUNDTRIP-OK each
  (7/13/20/33/29/29/29/33/33/59 B enc), sim==host 10/10.
- L0 zeros sweep @ e00, n=21/22/100/258/259/300/4096/8192/
  16384: ROUNDTRIP-OK each (27/23/23/23/27/27/27/27/27 B;
  zeros100 23 B pin holds), sim==host 9/9.

u6p wrap-split substitute: the REV-8 / ZA-417 forged-probe bytes
live in merge scratch, outside this lane's read-allow — not
re-run byte-for-byte (RESMOKE2 MTF precedent). Substituted with a
51-mutant trunc/flip sweep over three valid COMP encodings
(p9n36-e05 37 B, z62881-e00 53 B, p2n35-e05 25 B; cuts
0..len-1 + xor-FF flips at 0/mid/last), each decoded on sim AND
host: **51/51 agree** (45 refuse rc=10, 6 accept rc=0 with
byte-identical output — the accepts are all z62881 tail damage,
multi-block prefix decode per S4.8 END-return). Zero crashes
(all rc in {0,10}). Flip/trunc coverage drives fail-closed incl
wrap/saturate paths with exact cross-side agreement.

M20 CLI-cap on sim (new — first round to test env-cap on sim):
bare `DECODE_SIZE=10` does NOT propagate through `simctl spawn`
(sim emitted full 60 B); `SIMCTL_CHILD_DECODE_SIZE=` does, and
matches host byte-exact. 4/4 agree: valid-input prefix caps
(ascii60-e00 cap 10, p9n36-e05 cap 5, rc=0) + mutants-with-env
(tr04 cap 100, tr00 cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 70/70 byte-identical across every valid
roundtrip cell (host CLI built in-lane, same sources/flags, zero
warnings — no sibling-rebuild caveat).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE3.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (second
  round with zero symbol delta).
- Sizes: all artifacts larger (u18 SUF section + u6p split);
  device CLI +16.6K catch-up noted, benign (arm64 slices
  converged; RESMOKE2 mirror).
- Smoke: 26 -> 201 checks. Prior cases green (nvec e05 sizes
  33/33/59 frozen); M16/M12 pins re-green; new: 24-cell SUF e05
  sweep + e01/e09 spots + 4 M21 boundary pins + p31e01 60 B pin,
  10 e00 unit vectors + 9-cell L0 sweep, 51-mutant sim==host
  agreement sweep, 4 SIMCTL_CHILD_ cap checks. One behavior
  delta found + verified: ascii60 L1/L5/L9 66 B RAW -> 39 B
  COMP (u18 coverage, both sides identical).
- Hygiene: no mid-run lane racers (shas start==close); host
  baseline built in-lane; run log kept (`resmoke4/run.log`).

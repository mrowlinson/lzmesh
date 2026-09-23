# IOS-RESMOKE10.md — round10 rebuild + re-verify + sim re-smoke (M29)

Date: 2026-09-17. Lane: iOS re-smoker round10 (STAGE-6 BUILD, BIG).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE9.md`
(round9 M28-reverted, 426/426).
Code: **M29** (MERGE-M29 ACCEPTED enc-u28 E2b SHAPE-R-TERM rework to
oracle-32B: lit ZERO overhang, tok 0xC0 kept, len ONE term extra
R-3; u26 broad veto replaced by E2b branch; u27 EXCLUDED non-final).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE (M29 build pins; sha256 unless noted):
- enc `3038ff43…` (md5 `1a70a47f…` — the exact bytes round9 logged
  as the 10:19 racer, now merged) 3826 lines / 141310 B, mtime
  10:19, stable 10:19–10:37 (then next move, see RACER NOTE)
- dec `2d962b7f…` 1515 lines (== M27/M28), mtime 08:38
- cli `c1d663cb…` 226 lines (== M21–M28),
  header `c5f46459…` 70 lines (== M21–M28)
- DECISIONS `a2d305a0…` 998 lines, ends at M29 (entry 10:25)
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as priors)
- Binary identity: NEW (enc changed) — host_cli `f628bb4d…`,
  sim-arm64 build product `f4bfa7d1…` (staged signed copy
  `37df3873…`); round9 baselines stable on disk (`453cd2c4…` /
  `5a31660e…` md5-verified — still the M28-reverted bytes)

RACER NOTE: post-smoke enc move 10:37:36 (`b385f105…` md5, 3826 ->
4219 lines, +393, NO new DECISIONS entry — still `a2d305a0…`,
ends at M29). Same class as round8's 09:57 + round9's 10:19 racers
(next merge in progress, u27-candidate per M29-remaining — not this
round's business). Artifacts below are pure M29 by mtime ordering:
all six slices built 10:33:15, host_cli + sim_cli staged 10:34:23,
all before the move; host dry-run + sim run used those binaries
only (fixed files, no src re-read after build). Next round must
rebuild (post-10:37 bytes are unmerged/untracked here).

## 0. Task flush log

- T1 DONE 10:33: M29 LANDED pre-session (DECISIONS 10:25, zero wait).
  u28 E2b-TERM rework ACCEPTED oracle-identical; E2b-TERM 32B pins +
  ABC family from M29 T5/T5b in-lane (DECISIONS.md, no oracle contact).
- T2 DONE 10:34: rebuild exit 0, zero warnings; host_cli + signed
  sim_cli staged; sizes grow (u28 section, see §2).
- T3 DONE 10:34: verify exit 0 (7.0 / 14.0-ld / 7.0, no forbidden
  syms, `nm -u` 19/19/18 identical, 126 globals = 124 + 2 term).
- T4 DONE 10:40: host dry-run 446/446 + sim 446/446, exit 0.
- T5 DONE (this file).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
exit 0, zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 /
SDK 27.0. Build completed 10:33. Log: `ios/build/resmoke10-build.log`.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 65,048 B (60,696, +4,352) | 91,664 B (91,544, +120) |
| sim-arm64 | 67,976 B (63,368, +4,608) | 108,952 B (92,328, +16,624) |
| sim-x86_64 | 73,144 B (68,088, +5,056) | 71,120 B (66,896, +4,224) |

Real growth is the u28 section (`__text` +4,104 on sim-arm64,
3826-line enc): libs +4.3–5.1 KB on all slices, x86_64 CLI +4,224.
Device CLI +120 only (already sat at a 16K `__TEXT` boundary, new
text fit inside padding). Sim-arm64 CLI +16,624 = +16,384 `__TEXT`
16K-boundary padding (old segment 49152 -> new 65536, `size -m`
old-vs-new verified) + code — alignment, not bloat. No anomaly.

Host baseline `resmoke10/host_cli` (macOS `cc`, same sources/flags)
exit 0, zero warnings (log: `host-build.log`). Round9 baseline
survived `clean` (separate dir). Full suite pre-passed on host
446/446 (`run10h.sh`, log: `hostdry.log`) before the sim run.

Hygiene: `src/*.o` droppings present (mtime 10:20, not this lane's —
some lane built in-src); untouched, and this lane's build uses
explicit `-o` under `ios/build/` only.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).
Log: `ios/build/resmoke10-verify.log`.

## 3. Symbols: PASS — undefined zero delta (8th round running)

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` on all three CLIs: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms present in each `.a` (all three slices probed
  individually); 126 `_lzmesh_*` globals per `.a` (was 124: +2 new
  `_lzmesh_u25_term_emit` / `_lzmesh_u25_term_layout` from the u28
  reworked section — same harmless-in-a-`.a` class as before).
- Undefined syms identical to RESMOKE2–9 on all three slices
  (`_memcpy` present all, `_bzero` absent from sim-x86_64 only;
  raw `nm -u|sort -u|wc -l` 19/19/18 = prior). No new imports.

## 4. Smoke: PASS — 446/446 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, same UDID as priors — two sims booted this run, bare
`booted` ambiguous — ad-hoc-signed copy under `ios/build/resmoke10/`,
explicit UDID, shell stdio redirect; runner: `ios/build/resmoke10/
run10.sh`, vectors: `gen10.py`, log: `run.log`)

Prior 407 base reproduced with ZERO drift (every frozen pin held —
the u28 rework touches only 9B-blocked SHAPE-R shapes, as M29 T4 predicts):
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
- M22 SHAPE-R k-run rep-chain (E2c veto intact — the u26 broad
  veto was removed but E2c is preserved via the terminator
  HUF/TIER veto instead): r24 e00 30 B RAW / e01/e05/e09 25 B
  COMP + layout hexpin `0e000e00414207470240` EXACT; r3x10 e05
  27 B / e00 36 B; r12+20 e05 26 B / e00 38 B; r4x8 e01/e05/e09
  **38 B RAW** (E2c rlast-8 veto live) / e00 38 B; r6x6 42 B RAW
  all sels (rlast-6 veto live) — all ROUNDTRIP-OK, stderr silent,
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
  RESMOKE9), sim==host 10/10.
- L0 zeros sweep @ e00 (frozen): n=21/22/100/258/259/300/4096/8192/
  16384 ROUNDTRIP-OK (27/23/23/23/27/27/27/27/27 B — identical to
  RESMOKE9), sim==host 9/9.
- M16 ZA vectors on sim: V1 40B -> 41 B exact, V2 40B -> 43 B
  exact, flats same, fo==bo sb>0 refuse both sides,
  unused-nonempty 22 zeros exact, ib0 refuse — 14/14 total,
  stderr silent on accepts.

M29 E2b-TERM (39 checks, all green — the round9 RAW45 guard pins
flipped to self-decoding COMP exactly as round9 required):
- n39 23-shape (32x23 + 3xAA + 4xBB): **32 B COMP** at e01/e05/e09
  (was RAW45), ROUNDTRIP-OK byte-exact, stderr silent, sim==host
  x3; e00 stays RAW45. Layout hexpins EXACT on sim bytes:
  `012700000015001500` (tag 01 ds39 bo21 fo21) + `07c01604`
  (term tok + ONE term extra). Sim 32B == host 32B (in-suite) ==
  M28-T5b oracle-32B pin (probe `IDENT`, full 32B hex) — the
  u28 rework is oracle-identical on-device by transitivity.
- r0-sweep siblings: n19 25 B + n27 33 B stay RAW n+6 at e05
  (TIER veto, frozen); n107 **32 B COMP** x e01/e05/e09 (was
  RAW113), n307 **36 B COMP** x e01/e05/e09 (was RAW313) —
  all ROUNDTRIP-OK, sim==host byte-identical each.
- term39 determinism: sim 2x identical.
- Oracle-32B decode pin (M28 T5b hex, forged in-lane — no oracle
  contact): sim-dec e05 rc=0, stderr silent, output BYTE-EXACT
  n39 input; host agrees byte-exact (2 checks). Still green —
  and now the port's own emission equals the pin too.
- ABC family (M29 T5 B, new — 32x41 + 3x42 + 4x43): **32 B COMP**
  x e01/e05/e09, ROUNDTRIP-OK, sim==host x3; e00 stays RAW45;
  layout hexpin `414242424343434307c01604` EXACT (lit 41 42 42 42
  43 43 43 43, tok 07 C0, len 16 04); determinism sim 2x identical.
- E2c-veto coherence (veto-removal direction safe): F2-analog r4x8
  RAW38 + r6x6 RAW42 + F6-analog r3x10 COMP27 kept (in base
  above) — the terminator HUF/TIER veto preserves every E2c cell
  the broad veto used to hold.

Mutant agreement sweep (sources frozen: p9n36-e05 37B, z62881-e00
79B 3-block, p2n35-e05 25B): 51-mutant trunc/flip sweep over three
valid COMP encodings, each decoded on sim AND host: **51/51 agree**
(46 refuse rc=10, 5 accept rc=0 with byte-identical output — the
accepts are the SAME 5 as RESMOKE5/6/7/8/9: z62881
tr28/tr32/tr77/tr78/fl78, multi-block prefix decode per S4.8
END-return). The rework flipped ZERO mutant cells. Zero crashes
(all rc in {0,10}).

M20 CLI-cap on sim: 4/4 agree (`SIMCTL_CHILD_DECODE_SIZE`
propagates — as RESMOKE9): prefix caps (ascii60-e00 cap 10,
p9n36-e05 cap 5, rc=0) + mutants-with-env (tr04 cap 100, tr00
cap 64, rc=10 both sides).

Sim-vs-host enc bytes: 180/180 byte-identical across every valid
roundtrip cell (172 prior + 8 new term cells: 107/307 e01/e09 x4
+ ABC x4; host CLI built in-lane, same sources/flags, zero warnings).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE9.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: undefined-set none — `nm -u` identical on all three
  slices (eighth round with zero import delta). Globals 124 -> 126
  (+2 `_lzmesh_u25_term_*` from the u28 section, expected, same
  harmless-in-a-`.a` class).
- Sizes: libs +4.3–5.1 KB all slices (u28 `__text` +4,104);
  sim-arm64 CLI +16,624 (16K `__TEXT` boundary padding + code),
  x86_64 CLI +4,224, device CLI +120 (fit inside existing padding).
- Binaries: new md5s (enc changed — no identity expected this
  round; round9's identity was the revert-fidelity proof).
- Smoke: 426 -> 446 checks (+20 net). ZERO drift on 416 frozen
  checks (407 base + 9 round9-term: e00 RAW45, n19/n27 RAW,
  determinism, o32 decode pin). 10 pins flipped by design (n39
  45->32 x3 sels, n107 113->32, n307 313->36 — the accepted E2b
  class move, each self-decoding + oracle-identical). 20 new,
  all green: (1) n107/n307 e01/e09 COMP pins x8; (2) ABC-family
  32B COMP pins x6 + e00 RAW45 x2; (3) layout hexpins x3
  (bo/fo, term tok+len, ABC lit lane); (4) ABC determinism.
- Coverage hardened: round9's guard ("any future re-merge must
  flip these to a *self-decoding* COMP") is now satisfied and
  pinned — E2b-TERM exact pins (32/32/36 COMP + e00 RAW45 +
  TIER-veto RAW n19/n27) + 32B layout pins + o32 decode pin;
  unit/battery pins remain test-lane-owned per M29 (m27-e2c-veto
  F5 3-pin flip).
- Hygiene: M29 awaited zero-min (landed pre-session, built current);
  post-smoke enc racer (10:37, +393 lines, no DECISIONS entry)
  contained by mtime ordering (binaries 10:33–10:34, before the
  move) — artifacts + smoke pure M29; host dry-run 446/446
  pre-passed; run log kept (`resmoke10/run.log`).

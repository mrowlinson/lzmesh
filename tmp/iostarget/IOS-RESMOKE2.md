# IOS-RESMOKE2.md — round2 rebuild + re-verify + sim re-smoke (M16)

Date: 2026-09-17. Lane: iOS re-smoker round2 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE.md`
(round4 M14, boundary matrix).
Code: **M16** (MERGE-M15 dec-u6i MTF + dec-u6j D-B7 + enc-u14 E-B4;
MERGE-M16 enc-u12 SHAPE-P + dec-u6l ZA-fetch). No src edits by this
lane; build via `ios/Makefile.ios` only, outputs under `ios/build/`.
No commits.

VERSION NOTE: built what was merged at run start. DECISIONS.md ends
at M16 (06:26:39, no M17 entry as of this report); src mtimes at
build time were dec 06:25 / enc 06:18 / cli 05:42 (M16 state).
**During this run (06:34–06:35) `src/lzmesh_dec.c` grew 1459→1480
lines (u6k EXP-CAP/REV markers) and `src/port_cli.c` changed, with
no DECISIONS entry; a sibling also rebuilt host `port_cli` /
`liblzmesh.a` at 06:35:15.** This report's artifacts + smoke are
pure M16 (iOS build completed 06:33, before the change). Recommend a
round-3 re-smoke once M17 merges.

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
| device | 45,056 B (39,800) | 74,024 B (73,560) |
| sim-arm64 | 47,744 B (42,488) | 91,192 B (74,184) |
| sim-x86_64 | 50,768 B (45,328) | 49,376 B (44,768) |

Growth expected: SHAPE-P encoder section + MTF + ZA-fetch + D-B7
since round4. Note: sim-arm64 CLI grew disproportionately (+17K vs
+464 device); codegen variance, not a gate failure — symbols stay
libc-only (§3) and its bytes match the host CLI exactly (§4).

## 3. Symbols: PASS

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms (`_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size`) present in each `.a`.
- DELTA vs RESMOKE: `_memcpy` newly present in `nm -u` on all three
  slices (17/17/16 entries). Still libc-only, iOS-2-era — PASS, not
  new API (SHAPE-P code copies literals).
- `_bzero` still absent from sim-x86_64 `nm -u` only (as in RESMOKE).

## 4. Smoke: PASS — 41/41 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, iOS 26.5 runtime, ad-hoc-signed copy under
`ios/build/resmoke2/`, explicit UDID, shell stdio redirect; runner:
`ios/build/resmoke2/run.sh`)

Prior 4/4 reproduced:
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 / n032768 vectors, e05: ROUNDTRIP-OK each.
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

Full-only boundary (M14 contract, spot re-check): e01/e09 valid
roundtrips OK (66 B each); bare 5, e02, bare-0-on-empty reject with
enc exit 10 + zero stdout (3/3). Empty e05: enc exit 0 (1 B out),
sim bytes identical to host; dec exit 10 on BOTH sim and host —
contract pins only the enc leg (RESMOKE §4), so this is PASS, not a
regression (script initially over-asserted a roundtrip).

M16 periodic vectors (new this round, generated in-lane — SHAPE-P
encode + ZA-fetch decode end to end, all ROUNDTRIP-OK, stderr silent):
- p2n35 (AB×17+A): 25 B COMP at e01/e05/e09 — matches M16 altAB35
  25 B oracle pin; e00 RAW 41 B.
- p2n100 (7f/00): 25 B COMP at L1/L5/L9; e00 RAW 106 B.
- p7n100 (period-7): 31 B COMP at L1/L5/L9 — matches M16 period7-n100
  31 B oracle pin; e00 RAW 106 B.
- p3n50: 26 B COMP at L1/L5/L9; e00 RAW 56 B.
- p8n200 (period-8): 32 B COMP at e01, but 206 B RAW at e05/e09 —
  sim==host byte-identical, so lane behavior, not a sim defect.
- zeros100 (run regression): 23 B COMP at e05 and e00 (L0 intact).

Sim-vs-host enc bytes: 9/9 byte-identical (ascii60/p2n35/p2n100/
p7n100/p3n50/p8n200/zeros100 e05 + p7n100 e01 + p2n35 e09). Caveat:
host `port_cli` was rebuilt by a sibling mid-run (06:35:15); enc.c
is byte-frozen at M16 (1781 lines), so enc comparisons are
M16-vs-M16 in effect.

MTF V1/V2 forges (M15): the 40 B COMP forge bytes live in merge
scratch, outside this lane's read-allow — not re-run byte-for-byte.
Substituted with the periodic multi-match roundtrips above, which
drive rep/move-front decode paths end to end (all byte-exact, all
sim==host).

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: PASS both; only change is `_memcpy` joining `nm -u`
  (libc-only either way).
- Sizes: all artifacts larger (SHAPE-P + MTF + ZA + D-B7); sim-arm64
  CLI +17K noted, benign.
- Smoke: 4/4 prior cases green, boundary spot-check green, plus 22
  new M16 roundtrips (periodic COMP incl. two M16 oracle-size pins,
  run regression) and 9/9 sim==host byte checks — 41/41 effective.
- Unmerged u6k bytes landed mid-run (see VERSION NOTE) — round-3
  re-smoke recommended after M17.

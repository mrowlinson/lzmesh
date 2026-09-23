# IOS-RESMOKE3.md — round3 rebuild + re-verify + sim re-smoke (M19)

Date: 2026-09-17. Lane: iOS re-smoker round3 (STAGE-6 BUILD).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE.md`
(round4 M14, boundary matrix), `IOS-RESMOKE2.md` (M16, 41/41).
Code: **M19** (MERGE-M19 enc-u17 M12 later-block fix: rest=bs-3 +
i==0 branches; dec u6k-final untouched; port_cli M17 EXP-CAP).
No src edits by this lane; build via `ios/Makefile.ios` only,
outputs under `ios/build/`. No commits.

VERSION NOTE: M19 state confirmed at run start and stable throughout
(no mid-run racers this round, cf. RESMOKE2). DECISIONS.md ends at
M19; src mtimes enc 07:03:22 (2017 lines, u17) / dec 06:34:47
(1480 lines, u6k) / cli 06:35:06 (M17 cap fix); all unchanged at
close. iOS build completed 07:07.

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
| device | 46,728 B (45,056) | 74,368 B (74,024) |
| sim-arm64 | 49,416 B (47,744) | 91,528 B (91,192) |
| sim-x86_64 | 52,344 B (50,768) | 53,824 B (49,376) |

Growth expected: u16 multi-block + u15 SHAPE-P-LONG + u17
later-block fix since M16. Note: sim-x86_64 CLI +4,448 B vs
+344 device — codegen variance, not a gate failure (symbols stay
libc-only, §3; same class as RESMOKE2's sim-arm64 +17K note).

## 3. Symbols: PASS — zero delta

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms (`_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size`) present in each `.a`.
- Undefined syms byte-identical to RESMOKE2 on all three slices
  (17/17/16 entries incl `_memcpy`, `_bzero` absent from
  sim-x86_64 only). No new symbols of any kind.

## 4. Smoke: PASS — 26/26 (sim-arm64 CLI on booted iPhone 17 Pro sim
7AF381E4, iOS 26.5 runtime, ad-hoc-signed copy under
`ios/build/resmoke3/`, explicit UDID — two iPhones booted this run,
bare `booted` would be ambiguous — shell stdio redirect; runner:
`ios/build/resmoke3/run.sh`)

Prior 4/4 reproduced:
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 vectors, e05: ROUNDTRIP-OK each (33 B COMP enc).
- n032768 vector, e05: ROUNDTRIP-OK (59 B COMP enc).
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

Full-only boundary (M14 contract, spot re-check): e01/e09 valid
roundtrips OK (66 B each); bare 5, e02 reject with enc exit 10 +
zero stdout (2/2). Empty e05: enc exit 0, 1 B out.

M16 periodic spot (SHAPE-P pins hold): p2n35 e05 25 B, p7n100 e05
31 B (both M16 oracle-size pins), zeros100 e05 23 B — all
ROUNDTRIP-OK, stderr silent.

M12 multi-block (new this round — M19 u17 fix end to end on sim):
- z62880 e00: 27 B single-block COMP, ROUNDTRIP-OK.
- z62881 e00: **53 B 2-block COMP, ROUNDTRIP-OK byte-exact**
  (was self-refused rc=10 pre-u17); blk1 len bytes `ff cd7a`
  (extra 31437 = ds-3) pin present.
- z62882 e00: 53 B, ROUNDTRIP-OK byte-exact.
- All enc 0 / dec 0, stderr silent.

Sim-vs-host enc bytes: 10/10 byte-identical (ascii60 e00,
n001000/n004096/n032768 e05, p2n35/p7n100/zeros100 e05,
z62880/z62881/z62882 e00). Host CLI built in-lane this round
(`ios/build/resmoke3/host_cli`, same sources/flags, zero
warnings) — no sibling-rebuild caveat as in RESMOKE2.

No physical-device run (none attached); device slice verified
statically as before.

## 5. Delta vs IOS-RESMOKE2.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: none — `nm -u` identical on all three slices (first
  round with zero symbol delta).
- Sizes: all artifacts larger (u16 + u15 + u17 sections);
  sim-x86_64 CLI +4.4K noted, benign.
- Smoke: 4/4 prior cases green, boundary spot-check green, M16
  oracle pins re-green, plus M12 62881/62882 multi-block
  roundtrips (the RESMOKE2 headliner gap, now closed) and 10/10
  sim==host byte checks — 26/26 effective.
- Hygiene: no mid-run lane racers observed (RESMOKE2's u6k/u16
  window did not recur); host baseline built in-lane.

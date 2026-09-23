# IOS-R4.md — absolute pins on silicon (M38 DUT run)

Date: 2026-09-17. Lane: ios-runner round4 (BIG). No src edits, no commits,
no oracle contact. Status: FINAL — 179/179 DUT legs, DUT==M38 IDENT 179/179.

## 0. DUT + freeze

- DUT: booted sim iPhone 17 Pro `7AF381E4-27D1-4E84-9F12-4B57C438E66C`,
  iOS 26.5 (== R3 DUT UDID). Spare `BE1547E8…` (17 Pro Max, 26.5) held,
  unused unless a leg records `(trans)` fallback. All legs so far: primary.
- DUT runner: `work/sim_m38` — fresh M38 build TODAY:
  `xcrun --sdk iphonesimulator clang -target arm64-apple-ios7.0-simulator
  -O2 -std=c11 -Wall -Wextra` (Makefile.ios sim-arm64 flags), zero warnings,
  ad-hoc signed. Spawn: `xcrun simctl spawn $UDID $SIM dec|enc e05 < pin`.
- M38 freeze (portrepo src TODAY): dec `549d27ab…` (H4), enc `c605ad41…`
  (== M35 pin verbatim, no enc change), cli `c1d663cb…` (== M21–M34),
  header `c5f46459…` (== M21–M34).
- Host column: `work/host_m38` (same sources/flags, macOS cc), zero warnings.
- Reference column: R3 `host_cli` (M35) — existing runner, read-only.
- Vectors: `vec-iosr1/` verbatim; MANIFEST-IOSR1 264/264 OK before run.
- CLI contract (port_cli.c): exit 0 = accept (bytes on stdout), 10 = refuse.
  sel `e05` = 0xE05 (dec ignores value, argv-checked only). stderr silent always.

## 1. Host column (M38 redrive TODAY, 179/179)

179/179 legs redrove on host_m38 (161 dec e05 + 18 enc raw×sel).
M35-vs-M38 drift on host: EXACTLY 29 legs — the WATCH set, all
refuse(rc10/0B) → accept(rc0, 50–100B, lens match pin n-numbers).
All other 150 legs M35==M38 byte-exact: OL 18/18 refuse both, CC 64/64
exact both (accepts u=2,3,4,u=18 @31B pair-identical + replicas),
R19 32/32 exact both (accepts u=18,19,20 @45B pair-identical + replicas),
ENC-dec 18/18 roundtrip-exact both, ENC-enc 18/18 golden-exact both
(e-flip sha `e6eeb6dd…` == table E; all 6 inputs sel-identical x3).
Vs M36-expected (IOS-PINSET-R1): 29 WATCH = H4 drift (predicted);
u=18 CC pair (c042/c043) = CAP-PATH artifact, not drift: M38 direct-decode
refuses @cap70000 (rig-style, == M36) but accepts @cap31=walk (CLI-style);
143-pin census proves u=18 the ONLY cap-sensitive pair (§4 FINDING 2).

## 2. DUT run (per-leg table, M38 expected vs DUT got)


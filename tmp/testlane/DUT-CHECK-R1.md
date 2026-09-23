# DUT-CHECK-R1 — iOS DUT availability for IOS-PINSET rerun (plan only, no run)

## Verdict: DUT YES (sim-DUT, R3 UDID still booted)

- 2 booted sims, iOS 26.5 (`com.apple.CoreSimulator.SimRuntime.iOS-26-5`):
  - `7AF381E4-27D1-4E84-9F12-4B57C438E66C` iPhone 17 Pro (Booted) == R3 DUT UDID (STATUS.md T3 floor: 558/558 FOR REAL on 7AF381E4)
  - `BE1547E8-CBCC-4F5A-AD61-C31B548B50DB` iPhone 17 Pro Max (Booted, spare)
- Runtimes installed: iOS 26.5 (23F77), iOS 27.0 (24A434), tvOS 27.0 (24J360). 9 more devices Shutdown (iOS 27.0 + tvOS).
- No physical device attached (same as R1–R3; sim-DUT is the DUT).

## R3 DUT record (found)

- `tmp/ios/round3/IOS-R3.md` (+ `STATUS.md`, `run13.sh`, `run.log`)
- DUT merge-state: M35 CLOSED (enc 5735L/206343B sha `c605ad41…`, dec 1767L sha `e181dbf0…`)
- Staged runners (arm64, exist TODAY):
  - `SIM=tmp/ios/round3/sim_cli` (Mach-O arm64, 125,632 B)
  - `HOST=tmp/ios/round3/host_cli` (Mach-O arm64, 109,720 B)
- No `sim_cli`/`host_cli` under `tmp/testlane/` — rerun must reference round3 paths.

## Rerun-ready? YES, pending 2 pre-flight checks (plan only, not run)

1. Re-verify DUT merge-state FIRST (R3 §0 pins above; if DUT moved past M35, Task-3 caveat changes).
2. Confirm `sim_cli` sel spelling (`e05` vs numeric level — run13.sh passes `$lv`; IOS-R1 recipe says `dec e05`).

## Exact rerun command-line (IOS-PINSET-R1 DUT-day, from repo root)

```bash
UDID=7AF381E4-27D1-4E84-9F12-4B57C438E66C
SIM=tmp/ios/round3/sim_cli
HOST=tmp/ios/round3/host_cli
V=tmp/testlane/vec-iosr1
W=tmp/testlane/out-iosdut-r1   # new; mkdir
# 0. manifest guard
(cd $V && sha256sum -c MANIFEST-IOSR1.txt)   # adjust to manifest's tool (shasum -a 256 on macOS)
# 1. host dry-run (per-pin, example; loop all 161 .bin)
"$HOST" dec e05 < $V/ol/r01-flip-rep.bin > $W/host.ol01.bin 2>$W/host.ol01.err; echo rc=$?
# 2. decode legs, 161 files (ol/ + cc/ + r19/ + r7r1/ + enc/*.bin), e05 canonical:
xcrun simctl spawn "$UDID" "$SIM" dec e05 < $V/ol/r01-flip-rep.bin > $W/dut.ol01.bin 2>$W/dut.ol01.err; echo rc=$?
#    record rc + output bytes per pin; compare vs IOS-PINSET-R1 M36 expects:
#    OL→EXPECT DIVERGE (c19 split: 13 over-long ACCEPT, 5 minimal 1B refuse),
#    CC/R19→expect exact, W→record-only (delta vs M36-0), ENC .bin→roundtrip-exact.
#    optional: repeat e01/e09 (sel-ident assert).
# 3. encode legs, 18 (6 raws x e01/e05/e09), expect golden sha table E + silent stderr:
xcrun simctl spawn "$UDID" "$SIM" enc e05 < $V/enc/e-flip.raw > $W/dut.e-flip-e05.bin 2>$W/dut.e-flip-e05.err; echo rc=$?
# 4. score: append DUT-DAY section to IOS-PINSET-R1.md (per-pin DUT ret + out-sha + delta-vs-M36).
#    healthy-at-M35 gate: OL diverge pattern + CC/R19 exact + ENC exact + W recorded.
```

## Gaps (not run-blockers)

- `sim_cli` sel vocabulary unverified (e05 spelling vs numeric) — 1 probe spawn settles it.
- Physical device: none (expected; recipe is sim-based).
- u32-fire unconfirmed on ENC inputs (carried gap from IOS-R1; needs merge-lane trigger, forbidden here).

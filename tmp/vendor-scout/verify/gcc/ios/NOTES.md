# ios/ — iOS cross-build notes

Cross-builds the port for older iOS. Full report (floor proof, symbol
gate, smoke log, device-install steps): `tmp/iostarget/IOS-BUILD.md`.

## Prereqs

Stock Xcode + `xcrun` (iphoneos + iphonesimulator SDKs). No other deps.
Proven with Xcode 27.0 / SDK 27.0.

## Targets

From repo root:

```
make -f ios/Makefile.ios all      # device + sim-arm64 + sim-x86_64
make -f ios/Makefile.ios verify   # minos stamp + undefined-symbol gate
make -f ios/Makefile.ios clean
```

`IOS_MIN` overrides the floor (default 7.0). All outputs land under
`ios/build/` — `src/` and repo root are never touched.

## Floor

Device arm64 + sim x86_64 stamp honest iOS 7.0 (oldest arm64 iOS; the
code is pure C11 + libc, zero Apple API). Sim arm64 stamps 14.0: ld
bumps it, no arm64-sim runtime exists below 14 (Apple Silicon era).
Linker-enforced, not code — nothing to fix.

## Running the sim slice

Ad-hoc sign a copy, spawn on a booted iPhone sim with shell redirection
(this simctl has no --stdin/--stdout spawn flags; `booted` is ambiguous
when several sims run — pass the iPhone UDID):

```
cp ios/build/sim-arm64/port_cli /tmp/p && codesign -s - /tmp/p
UDID=$(xcrun simctl list devices | grep -m1 'iPhone.*Booted' \
  | grep -o '[0-9A-F-]\{36\}')
xcrun simctl spawn $UDID /tmp/p enc e00 < in.bin > out.enc
xcrun simctl spawn $UDID /tmp/p dec e00 < out.enc > back.bin
cmp in.bin back.bin
```

Device has no CLI shell: ship `liblzmesh.a` inside a test-host app (see
IOS-BUILD.md device section). `port_cli` on device is for diagnostics
over a debug bridge only.

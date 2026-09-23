# DEVICE.md — cleanroom-re simulator device (approach-2 validation)

- Name: cleanroom-re
- UDID: 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1
- Runtime: iOS 27.0 (24A434), com.apple.CoreSimulator.SimRuntime.iOS-27-0
- DeviceType: iPhone 16, com.apple.CoreSimulator.SimDeviceType.iPhone-16
- State: Booted (left booted for follow-up dynamic work per brief; verified 2026-09-16)
- Driven via `xcrun simctl` only. Simulator.app never launched.

## Teardown (track end per R3.37 — recorded, NOT executed)

```bash
xcrun simctl shutdown 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1
xcrun simctl delete 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1
```

Verify gone: `xcrun simctl list devices | grep 5AA8FDFD` (expect no hits).

## DYLD_ROOT_PATH (cryptex mount; suffix may change across reboots)

```
/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot
```

## Probe result (spawn1.log)

```
enc=27 dec=1024 match=1 dec_scratch=65536 enc_scratch=1388428
```

## Dylib linkage (spawn2.log probe2-sim)

- dladdr(compression_encode_buffer) -> $DYLD_ROOT_PATH/usr/lib/libcompression.dylib
- dyld_image[1] = same path, dyld_image_count=48
- No standalone file at that path: 27.0 sim ships libcompression cache-resident only.
- Cache: $DYLD_ROOT_PATH/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64 (+ .01), image 1722, v212.0.1.0.0
- ipsw symaddr: 708 lines total, 622 unique defined (~621 per 03), Msh/msh_=11, posctrl _compression_decode_buffer present
- 26.5 contrast: standalone file exists, nm -a = 621, Pal/pal_ = 11, Msh = 0 (rename differential holds)

## Log index (this dir)

- runtimes.txt, runtimes-list.txt, devicetypes.txt, devices-before.txt
- create.txt (wrong runtime id, failed), create2.txt (UDID), boot.log, bootstatus.log, device-state.txt, device-final-state.txt
- probe.c, build2.log (probe-sim OK), spawn1.log (enc/dec OK)
- probe2.c (dladdr+dyld images), build-probe2b.log, spawn2.log
- probe3.c (full image list), build-probe3.log, spawn3.log (46 images)
- probe4.c (in-sim stat+magic), build-probe4.log, spawn4.log (all stat FAIL = cache-resident proof)
- dylib-ls.log, spawn-env*.log, spawn-sh.log, spawn-absls.log (no shell/host-bin in sim; introspection via own probes only)
- runtime-root.txt, find-libcomp.log, cryptex-*.log, rr-*.log, bundle-*.log, sim-caches-ls.log, sim-cache-find.log, device-data-ls.log, coresim-ls.log, coresim-dyld-find.log, host-dyld-cache-*.log
- rr-dyldcache-ls.log (prebuilt cache files+sizes), cache-file.log, cache-shasum.log, cache-info.log, cache-dylibs-*.log, cache-image-head.log, cache-symaddr.txt/.err/-count.log, cache-msh.log, cache-kinds.log
- ref265-stat.log, ref265-nm-count.log, ref265-pal-count.log, ref265-pal.log, ref265-posctrl.log, ref265-msh.log
- sdk-path.txt, build.log (wrong xcrun syntax, failed), build-probe2.log (missing stdlib.h, failed)

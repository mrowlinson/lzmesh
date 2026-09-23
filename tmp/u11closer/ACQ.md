# U11CLOSER acquisition log (design-a) — B270 retry

Date: 2026-09-17. Lane: u11closer. All commands logged, transcripts in logs/ACQ/.

## Attempts (all read-only except where noted)

A1. `xcrun simctl runtime list -v` → 3 runtimes: iOS27.0-24A434, iOS26.5-23F77,
    tvOS27.0-24J360. No B270-named runtime. No new runtime vs XBLD3 record.
A2. `find -L /Library/Developer/CoreSimulator -name libcompression.dylib
    -path '*RuntimeRoot*'` → ONE hit: 26.5-23F77 standalone dylib only.
A3. iOS27 cryptex RuntimeRoot/usr/lib listing → 46 entries, zero compress*
    (confirms XBLD3: sim27 cache-only, no standalone dylib).
A4. MobileAsset iOSSimulatorRuntime dir → 2 assets only (23F77, 24A434). No B270.
A5. `simctl list devices | grep -i b270` → zero hits. No B270 UDID/device.
A6. `ipsw download ipsw --device iPhone17,1 --version 27.0 --urls` (no-download
    list) → single URL: iPhone17,1_27.0_**24A437**_Restore.ipsw. No B270 build
    in Apple 27.0 line. "B270" matches no Apple 27-cycle build-ID pattern
    (27.0=iOS 24Axxx / macOS 26Axxx; host=26A428).

## Outcome

B270 UNACQUIRABLE. No such build on disk, no such device/UDID, no such remote
IPSW. Same verdict as XBLD3 DEVIATION-1, re-verified this lane + remote check.
Proceeding with 3 legs: L0 host27-26A428, L1 sim27-24A434, L2 Pal26.5-23F77.

## Owner-lane note (not attempted here)

arm64e ramdisk cross-check still acquirable via 24A437 remote IPSW (one rev
newer than on-disk 24A434):
  ipsw download ipsw --device iPhone17,1 --version 27.0 --output <dir>  # ~GBs
  ipsw extract --dmg ramdisk <ipsw> --output <dir>/rd                    # 03 §2.6
Not run: multi-GB foreground download, session budget; verdict reachable on 3 legs.

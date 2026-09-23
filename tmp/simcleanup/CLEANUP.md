# CLEANUP.md — simulator track-end cleanup (03 R3.37)

Per `03-clean-room-re.md` R3.37: devices driven via `xcrun simctl` only, Simulator.app
never launched, our devices shut down + deleted at track end.
Coordinator confirms: no running agent uses sim devices; all sim work done.

## Our devices (exact UDID + name match, unambiguous)

- `cleanroom-re` / `5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1` / iOS 27.0 (was Booted)
  — UDID from `tmp/simdev/DEVICE.md`
- `palparity-265` / `034C4C27-D475-475D-B1DC-B9CD0BE003DE` / iOS 26.5 (was Booted)
  — UDID from `tmp/palparity/PALPARITY.md`

All other listed devices belong to other tracks. Matched by exact UDID only.
No other device touched.

## Commands + outputs

1. Baseline: `xcrun simctl list devices` → `devices-before.txt` (this dir)
2. Shutdown:
   ```
   $ xcrun simctl shutdown 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1
   (no output) exit=0
   $ xcrun simctl shutdown 034C4C27-D475-475D-B1DC-B9CD0BE003DE
   (no output) exit=0
   ```
3. Delete:
   ```
   $ xcrun simctl delete 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1
   (no output) exit=0
   $ xcrun simctl delete 034C4C27-D475-475D-B1DC-B9CD0BE003DE
   (no output) exit=0
   ```

## Verification

- `xcrun simctl list devices` → `devices-after.txt`
- `grep -c -E '5AA8FDFD|034C4C27' devices-after.txt` → `0`
- `grep -c -E 'cleanroom-re|palparity-265' devices-after.txt` → `0`
- `xcrun simctl list devices available | grep -c -E '...'` → `0`
- `ps aux | grep -i Simulator.app` → no match (exit=1); Simulator.app never ran
- `ps aux | grep -E '5AA8FDFD|034C4C27'` → no match (exit=1); no leftover
  sim processes attributable to our UDIDs. Nothing killed.
- `ls ~/Library/Developer/CoreSimulator/Devices/<both UDIDs>` →
  `No such file or directory` for both. Data dirs gone.

## Evidence lines

- DEVICES=2 deleted: 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1, 034C4C27-D475-475D-B1DC-B9CD0BE003DE
- VERIFIED=yes

## Unresolved

None.

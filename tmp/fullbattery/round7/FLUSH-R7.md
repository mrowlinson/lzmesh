# R7 STAGE — flush log

## Flush 1 — base read done
- R6 rig: 77 seeds x 776 cells = 59752 + adv 180; sels e00/e01/e05/e09;
  11 slices x 7 seeds + --resume; wall 4065.1s sliced sum; FAIL-valid
  (ENC_DIFF 17731 only).
- R6 DUT: M28-close (enc M27 3407 lines + dec u6p/u6r/u6q), sha 1712c060, 75768B.
- Current tree: M35-CHECKPOINT (enc-u32 5158->~5724? wholesale cp done,
  dec-c19 region+wiring, M23 re-apply + gates PENDING; u6x ZERO bytes).
- S5.2: conformance = byte-compare vs Apple per cell, never formula-alone.
- P0 ctx (FUZZDEC-R10): M33 u6w over-refusal, 47 VALID newly refused;
  R7 RUNS ONLY on post-u6x clean dec. Current dec = M35-checkpoint c19
  (u6w still in, u6x not merged) => DUT NOT campaign-ready.
- Oracle live sha: 60080c8a... (first fullbattery pin; R6 recorded none;
  differs from fuzzdec-R10 frozen pin 5bd4fef5 = different artifact).
- Cloned 7x .py scripts round6 -> round7 (verify vs cmp next flush).

## Flush 2 — clone + pin + DUT done
- Clone cmp 7/7 SAME. Harness flags confirmed live: --oracle --port
  --out --seeds [--resume] (--selectors/--timeout also exist).
- Oracle re-pin: live oracle_probe sha256 60080c8a... = NEW PIN (R6
  recorded no sha; first fullbattery pin. Fuzzdec-R10 frozen pin
  5bd4fef5 is a different artifact, cross-lane compare only).
- DUT build: `make -B port_cli` rc=0 zero warnings; port_cli 109720B
  sha d02535f3; src sizes match M35-T1 wholesale (enc 206343B, dec
  63544B, mtime 12:10); results/ empty (nothing destroyed, no backup
  needed). Frozen round7/bin-port-r7-1213-109720, cmp OK.
- Smoke: enc e05 "test" 10B oracle==port IDENT (0004...74ff).
- Dry-run slice 0-6 LAUNCHED 12:14 (frozen snap, --resume, fresh out).
  Early signal: cache-audit 112/112 live==cache; seed00 231 findings
  incl DEC_ZERO_ASYM 17 (u6w over-refusal visible, as expected on
  pre-u6x DUT — staging signal only, campaign waits for clean dec).

## Flush 3 — dry-run done (12:19)
- Slice 0-6: rc=1, 5432/5432 cells, 0 skip, adv 180. ENC_DIFF 1586
  (R6: 1664), DEC_ZERO_ASYM 153 (pre-u6x DUT, expected). 300.8s.
- Cache-audit 112/112. Harness smoke PASS. STOP — no more shards.

## Flush 4 — STAGE-R7.md final (run-book + re-stage checklist + gaps)
- Verdict: STAGED, NOT-READY (DUT = M35-checkpoint pre-u6x; campaign
  needs post-M35-close + post-u6x re-freeze). All flushes on disk.

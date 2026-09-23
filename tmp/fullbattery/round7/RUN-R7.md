# RUN-R7 — campaign run log (GRIND-R7-RUN, M36 DUT)

## Task 1 — build DUT + pin check (DONE 13:08)

- Preconditions: DECISIONS M35 CLOSED (Round-23, gates green) + M36 dec-u6x
  P0-fix merged (Round-24, unit 933/0). HELD.
- Build: `make clean && make all` rc=0, zero warnings (-O2 -std=c11
  -Wall -Wextra). Build via make ONLY; zero port-source reads.
- Merge-state: M36-close. enc 5735 lines / 206343B (u32-final, mtime 12:10,
  untouched by M36) + dec 1879 lines / 68842B (u6x-final + M23 line).
  Sizes match DECISIONS-M36 exactly.
- Gates: `make unit` exit 0, 933 PASS / 0 FAIL over 34 binaries (M36-T4
  baseline reproduced exactly); `make selftest` OK. Log: unit.log.
- results/: smoke/ backed up to portrepo-results-backup/ + restored.
- Freeze: round7/bin-port-r7-1308-109720, cmp FREEZE-OK, 109720B,
  sha256 8fcc95b88803169cf2af0c53ffccbba7c8541672eb0f0fc6eb6e1f3ca0ce7589.
- Oracle pin: 60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d
  = SAME as staged pin (no drift).
- Smoke: enc e05 "test" oracle==port IDENT. probe.py re-pointed at campaign
  binary; probe.log: F1-n29 IDENT RAW35, n39 IDENT COMP32 (u28 live),
  zeros43-e00 IDENT COMP23, s14shape(range24)-e01 IDENT RAW30 (note: probe
  input is bytes(range(24)), NOT the R6 runs-v1 texture — no contradiction),
  s313-maxlen both-refused. PROBE-DONE.
- Dry-run dir round7/run/ removed (pre-u6x cells must not mix).

## Task 2 — campaign slices (11 x 7 seeds + --resume)

Target: 59752 cells + 180 adv, 0 skipped. Per-slice rc=1 expected.

- Slice 0-6 DONE 13:30:28, rc=1. 5432/5432 cells, 0 skipped, adv 180/180.
  ENC_DIFF 1586 (R6 same slice: 1664; dry-run pre-u6x: 1586 — enc identical,
  u6x dec-only as expected), DEC_ZERO_ASYM 6 (dry-run: 153 — u6x killed 147,
  6 REMAIN). Wall 1272.8s (slow box vs R6 455s / dry 300.8s).
  P0-WATCH named R7R1: 6x DEC_A e00 oracle-ok/port-refused VALID rows:
  s00-n57-runs, s01-n63-edge-v1, s02-n59-zeros-v1, s05-n64-runs,
  s06-n74-random, s06-n100-zeros. Full triage in Task 3.
- Slice 7-13 DONE 13:34:33, rc=1. 5432 cells, 0 skipped, adv reused.
  Slice ENC +1544 (cum 3130), DEC +4 (cum 10). Wall 207.2s (box recovered).
- INCIDENT 13:34: slice 14-20 crashed FileNotFoundError: tmp/oraclecache/
  e00.zip (+e01/e05/e09) DELETED mid-campaign by person/agent unknown
  (dir mtime 13:32; zips present 13:09-13:34). No backup existed; old
  manifest.json (11344315B) overwritten by regen (regret: no pre-backup).
  FIX: regen via oracle_cache_run.py (documented recipe, 45s): 59752 cells,
  0 fails, raw totals match README anchors exactly (88.2/48.6/47.3/47.3M).
  ANCHOR: 40/40 random cells live==zip==manifest + input-sha clean.
  Seeds 0-13 ran on old zips (same deterministic pipeline + totals);
  Task-3 supplemental live re-encode of ALL failing vectors re-anchors
  every finding. Campaign VALID contingent on that audit.
- Slice 14-20 DONE 13:40:58, rc=1 (retry after regen OK). Slice ENC +1510
  (cum 4640), DEC +2 (cum 12). Wall 211.2s.
- Slice 21-27 DONE 13:44:59, rc=1. Slice ENC +1531 (cum 6171),
  DEC +3 (cum 15). Wall 231.7s.
- Slice 28-34 DONE 13:48:43, rc=1. Slice ENC +1533 (cum 7704),
  DEC +2 (cum 17). Wall 216.7s.
- Slice 35-41 DONE 13:57:14, rc=1. Slice ENC +1570 (cum 9274),
  DEC +5 (cum 22). Wall 503.3s (seed 41 slow).
- Slice 42-48 DONE 14:03:00, rc=1. Slice ENC +1446 (cum 10720),
  DEC +0 (cum 22). Wall 329.3s.
- Slice 49-55 DONE 14:09:56, rc=1. Slice ENC +1462 (cum 12182),
  DEC +3 (cum 25). Wall 407.8s.
- Slice 56-62 DONE 14:20:20, rc=1. Slice ENC +1578 (cum 13760),
  DEC +4 (cum 29). Wall 615.3s.
- Slice 63-69 DONE 14:29:40, rc=1. Slice ENC +1514 (cum 15274),
  DEC +0 (cum 29). Wall 551.3s.
- Slice 70-76 DONE 14:36:54, rc=1. Slice ENC +1520 (cum 16794),
  DEC +0 (cum 29). Wall 421.0s (no slow tail this round).
- CAMPAIGN COMPLETE 14:36:54: 11/11 slices rc=1, CHAIN-DONE, no BREAK.
  cells 59752, ENC_DIFF 16794, DEC_ZERO_ASYM 29, adv 180.
  Sliced wall sum: 1272.8+207.2+211.2+231.7+216.7+503.3+329.3+407.8+615.3+551.3+421.0 = 4967.6s.

## Task 3 — classify + audit (DONE)

- Full-tier summary recomputed: 77 checkpoints (59752 cells) + counts.json
  + findings 16823 lines all agree; 0 skipped; adv 180/180, 0 findings.
  summary_fulltier.json written.
- Triage scripts re-pointed round6->round7 + campaign binary (probe.py,
  triage_pre/deep, census_all, plo_census, shapes, audit_supplement).
- ENC split (plo_census): E1 16032 (e00 4515/e01 3879/e05 3811/e09 3827),
  E2b 654 (e01 458/e05 98/e09 98), E2c 108 (58/25/25), E2a 0 (all e00
  fails E1). Sum 16794. p<=o legs 750/750 exact both sides, 0 bad.
- Tag census: fail+01 16686, fail+00 108, pass+01 13746, pass+00 28596,
  pass+ff 616. COMP byte-match 13746/30432 = 45.2% (R6 42.1%).
  Oracle-side totals (30432 COMP / 29320 RAW) identical to R6 — regen
  cache consistent.
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 16794 failing vectors 16794/16794 + per-cell input/output sha
  validation → campaign VALID (regen incident closed).
- Shapes: E2b firstdiff@5 627/654 + @14 27/654; port bo/fo 15/15+16/16 =
  543/654, oracle spread 17..47. E2c firstdiff@0 108/108.
- DEC: 29/29 DEC_A e00 redrive CONFIRM (oracle-ok-exact + port-refused-
  empty) → P0-RESURRECTION named R7R1. ALL olen EXACTLY 51, tag 01,
  n=50..100. 470 e00-51B oracle streams exist; 29 refused / 441 accepted
  (89 RAW-51B + 352 COMP-51B). Same-12B-header pairs split accept/refuse
  (s00-n56-runs-v1 acc vs s10-n56-random-v1 ref). All 29 also ENC_DIFF
  (E1 overlap). Zero 59B/75B rows (F9c arm holds). Zero DEC_DIFF/CROSS/
  ROUNDTRIP/NONDET/CRASH/TIMEOUT; DEC_P clean.
- Repro: r7r1-e00-n50-olen51.bin (s37-n000050-runs, port rc=10 0B /
  oracle rc=0 50B) + hex in log.
- Floor check: s14-n24-runs-v1 now IDENT COMP25 e01/e05/e09 (R6 E1 floor
  converted); s01-n43-zeros e00 still DIFF (floor holds).

## Task 4 — report + verdict (DONE)

- DIVERGENCE-R7.md written. Verdict: FAIL (valid campaign) +
  P0-RESURRECTION R7R1 (29 e00-51B valid-row refuses, repro saved).
- No commits (per brief). Portrepo results/ restored. Zero port-source
  reads all run (CLI + make + ls/sha only). Wall intact.

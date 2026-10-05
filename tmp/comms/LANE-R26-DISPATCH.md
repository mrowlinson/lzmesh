# LANE-R26-DISPATCH — wave dispatcher log (r26-dispatch, lanes/r26-dispatch) FINAL

Shift: 2026-10-04 19:53 – 2026-10-05 00:20 EDT (all hunters closed; LAND started).
Role: route-only (no measurements) + orch batch-floodgate order executed.
Bus: main-checkout `tmp/comms/` (inboxes r26-dispatch/dispatcher/r26-matrix/r26-memo/r26-mL9/r26-tL5d/r26-land/r26-sidecar/r26-memosc/r26-docs/r26-flex1..10).
Daemons: `ackd.py --run-secs 28800 --no-backfill` + `dispatch.py --run-secs 28800`
(logs NVME waves/r26-dispatch/logs/; runtime-managed bg, die at session end).
Base: 3acc740e6 (lane-4 tip, R25 land). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP first.
Selftest: A/B/C PASS sub-1s, Part-D COMMS-NEW FAIL known-env (R15/R22-R25 same).

## Counts

- msgs tripled: **138/138** (136 m-id + 2 custom DONE-docs), 0 slow. Dispatcher-originated ~46.
  Manual stamps 16 (race-won pops). Daemon triples 122.
  ack-log.jsonl: base 1286 + R26 164 appended = 1450 (APPEND, prefix-verified).
- Q: 1 (mL9-1 2569B). Answers: PRELIM 7914B (sidecar, LATE +45min) + FORMAL 7468B (sidecar
  own-numbers) + ADD1 6286B (memosc). Q/A CLOSED 21:49, diff 0. BREACH stood.
- Drops: **25**, all verified + live-acked — memo 3, mL9 6 (rsvoid1/prereg1/pre1/scanbed1/h3bed1/bpre1),
  tL5d 6 (d1/d3/prereg1/verdict1/prereg2/verdict2), matrix 2, flex1 2, flex5/6/7/8/9/10 1 each.
- Witnesses: 3 (mL9-prereg1 643a6ac4, tL5d-prereg1 0d50ad8c, tL5d-prereg2 de17ab9d; all prospective PASS).
- Nanny: PRELIM due-3min ping + NANNY-2 + BREACH pair + 2 REALERT (memo-dark) + 1 resolve (memosc cover)
  + 3 matrix nudges/pings + 2 flagship light pings. Resends: matrix BUS-UP, tL5d x2 (truncation footguns x3 total).
- Lanes: 18 (memo/mL9/tL5d/matrix/land/sidecar/memosc/docs/flex1-10). 6/6 core ANNOUNCED; rest late-logged.

## Latency

- recv→ack: 138/138 sub-1s. send→ack (ackd log, 113 daemon-acked): 110 sub-1s, 3 in 1-2s
  (1.287/1.373/1.966, scheduling), 0 over 15s. Live ack<15s: **100%**. No pre-boot backlog.

## Air serial (claim + idle-check + CONFIRM + 60s cool-down; all verified first-hand)

1. matrix 20:01–22:43: CONFIRM (idle 1.15/0bench/27.0.1/ncpu8, queue empty). n=70 RUN 618s exit 0
   (23SEP/1OV, oracle-gate 24/24) → gap ~2h → PGO RUN 79s exit 0 (5SEP/19OV, mL5e flip, 0-slower x17)
   → REPORT + 2 drops → RELEASE verified (claim rm'd, remote ev gone, load 1.24). DONE @f1fa205ec.
2. mL9 22:57–23:0x: QUEUED 2nd (claim verified) → CONFIRM on matrix RELEASE (idle 2.09/0bench,
   cool-down passed; early claim-file corrected). B-pre n=14 exit 0 RED (mL9e+2.4/mL0e+5.5/tL0e-1.0,
   P3 killed) → RELEASE verified (claims rm'd, remote wiped, load 1.04). DONE-HOLD @8ca0f5d20.
3. tL5d 23:05–00:12: QUEUED 3rd → CONFIRM on mL9 RELEASE (idle 1.04/0bench + tL5d 1.14, cool-down
   passed). P1 n=14 exit 0 RED (code-d1 +5.0 SEP / stackW +2.8 / d3 RED) → v2 witnessed → G1 n=35
   exit 0 HOLD (warmed +1.5 OV + tL0e -1.3 SEP-slower veto; std +3.3; code +4.9 + L0 +18-20 banked)
   → RELEASE verified (0 claims, load 1.50). DONE-HOLD @95d03b6ba.
- Holders 3, conflicts 0, cool-downs honored. Air FREE, 0 R26 claims on file.

## Verdicts (hunter-stated, dispatcher-verified branches)

- mL9 HOLD @8ca0f5d20 (4 commits): B-pre RED + A no-vehicle + C no-candidate, burns 1/5.
- tL5d HOLD d1 @95d03b6ba: G1 flagship +1.5 OV + tL0e -1.3 SEP-slower (0-slower veto), burns 2/5.
- matrix RANKED @f1fa205ec (858 files): n=70 23/1 + PGO 5/19 + SHIP-CONFIRM tL5d EXACT/tL9d + HOLD reconfirms.
- Wave: R26 all-HOLD (no ship). WAVE SUCCESS 3/3 (matrix committed + both flagships fully-gated HOLD).

## Routing actions (substance)

1. 6/6 core announces ack-replied; 12 late lanes logged (flex2-10/sidecar/memosc/docs).
2. mL9 Q-forward routed + SLA notice; PRELIM BREACH 20:17 (proceed-on-proofs); sidecar recovery → CLOSED.
3. Memo dark 2h+ (hb 19:57, 9 undrained, scratch dead): NANNY-2 + REALERT x2 → memosc self-assumed role
   (recognized lane 17, claim re-file ordered, ADD1 filed, hello resent, exited). Restart never needed.
4. Matrix oversight: remote DONE detected first-hand (45min unreported), 3 nudges → REPORT+RELEASE.
5. mL9 early claim-file corrected (QUEUED cited as CONFIRM; real CONFIRM followed, accepted once).
6. Truncation footguns x3 (matrix, tL5d, matrix-drain2): all owned + fixed + resent.
7. flex1→flex3 overlap relay; mL9 flex1-retask suggestion logged (no order, self-pivoted).
8. Orch batch-floodgate order: lib/limits-{darwin,linux}.sh vendored @9028d9540; smoke GREEN at gate-free
   (batch exit 0, limits line in status+logs, lib/ synced); policy announced (land); conf keys proposed;
   confirm-back sent. No batch authorized before smoke-green.

## Catches

- macOS no setsid + session-bound daemons: LAND/successor MUST reboot (cmds below).
- Memo dark whole wave after 19:57 (cause unknown); sidecar+memosc covered fully.
- Matrix alive-locally but bus-quiet 104min with done results (nudges worked).
- tL5d P1 pid gone with no RUN-STOP for ~25min (reported P1 verdict next, no issue).

## Finals (all verified first-hand: branch tips + commits + claims + Air)

- mL9 DONE-HOLD @8ca0f5d20 (4 commits, Q/A 1/1+ADD1, 6 drops, prereg witnessed).
- tL5d DONE-HOLD @95d03b6ba (G1+P1 ev, 6 drops, v1+v2 witnessed, Q/A 0).
- matrix DONE @f1fa205ec (858 files, RANKED+PGO+bytes, 2 drops).
- docs DONE @bca904603 (README/WAVES split, export x2-identical).
- sidecar EXITED (Q-1 PRELIM+FORMAL). memosc EXITED (ADD1 + hello + drain 9/9). flex6/7/8/9 wrapped.

## Handoff (LAND started 3/3 at 00:1x; dispatcher shift over)

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` +
  `python3 tmp/comms/dispatch.py --run-secs N` (logs NVME waves/r26-dispatch/logs/).
- LAND owns: merges (matrix/mL9/tL5d/docs + dispatch lib/ + LANE), R26 verdicts (all-HOLD),
  L0-bank rulings (mL0e/tL0e/tL5d-L0d fresh gates owed), batch policy (smoke-green, land may offload).
- Serials FREE (Air gate + no queue), 0 R26 claims. Q/A diff 0. No LAND-GATED-SILENT entries (no open Qs).
- Inboxes: land has 3 DONEs + policy; memo has 0 (memosc drained); matrix 6 stale (closed, ignore).

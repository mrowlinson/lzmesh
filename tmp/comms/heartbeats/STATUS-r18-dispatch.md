# STATUS-r18-dispatch — heartbeat (lanes/r18-dispatch)

- 2026-10-03 12:0xZ BOOT: branch lanes/r18-dispatch @0001e940f (lane-4 tip).
  ackd (--no-backfill) + dispatch live, run-secs 14400, logs NVME waves/r18-dispatch/logs/.
  selftest A/B/C PASS (wake 0.01-0.03s, ack ~0.004s, triple hop 0.000s); part-D FAIL
  (watch.sh no COMMS-NEW/MAILBOX-DROP in 6s window — under probe, hunters use direct ls per protocol).
  ktrace baseline pending (scan running, NVME logs/ktrace-baseline.txt).
  BUS-UP x4 posted (tL9/mL9/matrix/memo). tL9 ANNOUNCE consumed (TEXT-L9-FRESH, PMU-first,
  no claim) + ack-replied (PMU tL9 active). Air FREE (claim check + idle probe running).
  serial: claim-poll + idle-check + 60s cool-down.
- 2026-10-03 12:1xZ ALL 4 LIVE. memo ANNOUNCE + BUS-UP-ack consumed (local-only, PMU-yield)
  + ack-replied (SLA armed, 0 r18 Q). mL9 ANNOUNCE consumed via peek ([self]-tag bounced home
  to own box; content used, reroute note sent). matrix CLAIM consumed + CONFIRMED holder
  (claim files verified, air_matrix.sh -> PGO serial, 60s cool-down, RELEASE after).
  tL9 drop-notice consumed (DROP-r18-tL9-shape1 main 1299B verified, triaged route none).
  FAULT: tL9 m1791029207 body lost on my truncated pop -> RESEND requested. ktrace baseline:
  0 raw outputs (1 pre-existing tool tmp/k4/mktrace.py). Air: matrix HOLDER > mL9 queued >
  tL9/memo none. PMU: tL9 active, memo yields. inbox empty. 0 nanny pings.
- 2026-10-03 12:1xZ matrix HOLD consumed (pid 62277, ETA ~11min, cool-down then PGO; ack
  0.014s, daemon triple). 9 stale R17-era dispatcher-lane msgs drained (dead lanes, no reply).
  DROP-r18-memo-census1 (main 1856B) acked + triaged route none. Q/A 0/0. claim held matrix.
- 2026-10-03 12:2xZ memo census1+2 notice consumed (census2 1074B triaged). tL9 RESEND
  consumed (lost BUS-UP-ack recovered: shape EXACT, PMU ACTIVE, no Air) + loop-closed ack.
  tL9 census1 notice (1640B triaged) + memo census3 notice (1297B triaged) + memo census4
  (1384B, proactively triaged pre-notice). PMU ARBITRATION: memo short-window notice claimed
  no-tL9-on-file -> YIELD ordered (tL9 ACTIVE on file x2), window held till tL9 release.
  Q/A 0/0. Air: matrix job running (ETA ~11min from 12:09).
- 2026-10-03 12:2xZ memo YIELD-accepted consumed (window closed rc0 pre-YIELD, no collision) +
  RELAY RULE confirmed (PMU claims fwd to memo; tL9 ACTIVE relayed). mL9 progress consumed
  (union DONE 91e0c10c, units x2 IDENT, batteries running). memo pmu1 (963B) + mL9 census1
  (1423B) triaged. LANE draft in worktree. Q/A 0/0. 0 nanny pings.
- 2026-10-03 12:3xZ matrix RELEASE consumed (matrix+PGO exit 0, pulls EXACT x4, remote
  clean, committed 907232ece, drops matrix-1/2 filed). VERIFIED: claims removed, drops
  (1705B/979B) triaged, Air idle load 1.22. RELEASE-accepted sent. Air FREE -> mL9 PAGED
  next (union'-vs-tip n=35; tL9 queues behind). serial: matrix CLOSED clean.
- 2026-10-03 12:3xZ mL9 CLAIM-HELD consumed (filed 12:30:30Z, idle 1.13, cool-down kept,
  pid 71244 n=35) + CONFIRMED holder. mL9 census2 (1206B) triaged. tL9 CLAIM-POLL D21
  (FULL/HOLD/FRESH pass, d77+ pending) -> QUEUED next, no-submit till paged. Air: mL9
  HOLDER > tL9 queued. Q/A 0/0. 0 nanny pings.
- 2026-10-03 12:4xZ mL9 RELEASE consumed (n=35: 3 faster + tL5e -1.4 slower / 20 OV,
  ship-blocked; remote clean, claims removed verified, idle 1.13) + accepted. air1
  (1724B) triaged. Q-r18-mL9-1 ROUTED memo (triage) + nudged; SLA running. tL9 PAGED
  Air-next. memo PRELIM filed Q+8min INSIDE SLA (2895B verified) + PMU-ETA ask ->
  FORWARDED to tL9. overlap1 (1596B) triaged pre-notice. Q/A 1/1 PRELIM. Air: FREE,
  tL9 paged > mL9 re-queues.
- 2026-10-03 12:5xZ tL9 QUEUED-ack consumed (smoke x2 PASS, units IDENT x3) + page-stands
  note (claim when d77+knoboff green). tL9 PMU-ETA (release ~25min post-Air-submit, one br
  pair) RELAYED to memo. mL9 H9 re-queue CONFIRMED next-after-tL9. Air: FREE, tL9 claim
  pending > mL9 H9. Q/A 1/1 PRELIM (FORMAL parked on PMU). 0 nanny pings.
- 2026-10-03 13:0xZ WRAP shift (62min, 29 parks): tL9 D21b reformulation consumed (S7-only
  8594d34a, claim ETA +35min) + slot offered mL9 H9 (answer pending). Triples 77/77 logged
  (54 msg + 1 Q + 13 drops + 9 stale). ack<15s 64/68 R18 (4 breaches all pre-boot arrivals;
  post-boot 64/64 sub-1s). COMMITTED 7e720de30 on lanes/r18-dispatch (ack-log 250 = 173 + 77 +
  LANE-R18-DISPATCH + hb; force-add).
- 2026-10-03 13:1xZ POST-COMMIT: mL9 ACCEPTED slot offer (claims 13:09Z, idle 1.12, H9 pins
  EXACT, submitted) + CONFIRMED H9 holder (daemon triples, sub-1s). Final: triples 79/79,
  ack<15s 66/70 R18 (post-boot 66/66). COMMITTED follow-up on lanes/r18-dispatch (ack-log
  252 = 173 + 79 + LANE + hb). Inboxes r18-dispatch/dispatcher empty. Daemons live at wrap;
  die at session end (no setsid) -- next shift reboots per LANE handoff. OPEN: mL9 H9 RELEASE,
  tL9 D21b claim, tL9 PMU release relay, memo FORMAL, LAND.

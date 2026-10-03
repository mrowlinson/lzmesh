# LANE-R18-DISPATCH — wave dispatcher log (r18-dispatch, lanes/r18-dispatch)

Shift: 2026-10-03 12:04–13:12Z (68min, 30 parks). Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r18-dispatch/dispatcher/r18-mL9/r18-matrix/r18-memo/r18-tL9 + legacy).
Daemons: `ackd.py --run-secs 14400 --no-backfill` + `dispatch.py --run-secs 14400` (logs NVME waves/r18-dispatch/logs/).
Base: 0001e940f (lane-4 tip, R17 land in tip). Cold-start fix ACTIVE: selftest FIRST (no live daemons),
then daemons, then BUS-UP. ktrace baseline: 0 raw outputs (1 pre-existing tool tmp/k4/mktrace.py).
Scope note: ack-log covers dispatcher-handled traffic (consumed + originated + dispatcher-lane bounces
+ Q + drops + stale drains). Direct hunter↔hunter mail (daemon ack pair/triple, never touching dispatch
lanes) stays in ack/ + daemon logs only — same convention as R17.

## Selftest

A/B/C PASS (wake 0.010–0.031s, ack ~0.002–0.014s, dispatcher triple hop 0.000s, sink e2e 0.009s).
Part-D FAIL (watch.sh no COMMS-NEW/MAILBOX-DROP in 6s window though PASS1DONE present, so first
pass should alert — cause open; hunters use direct ls per protocol so impact nil).

## Counts

- msgs handled: **56** — consumed 24 (tL9 9, memo 7, mL9 5, matrix 3), originated 27
  (4 BUS-UP + 23 replies/CONFIRM/pages/relays), bounced-via-dispatcher 5 (mL9 announce
  consumed via peek + 4 matrix self-tag bounces, superseded, no reply).
- drops triaged route none: **13** (tL9 shape1/census1, memo census1/2/3/4 + pmu1 + overlap1,
  mL9 census1/2 + air1, matrix-1/2). 2 proactively (census4, overlap1 pre-notice).
- Q: 1 (Q-r18-mL9-1 routed memo + nudged). Answers: 1 (memo PRELIM Q+8min, inside SLA).
  Q/A diff 0. Q-files by dispatcher: 0 (no STUCK).
- stale drains: 9 R17-era dispatcher-lane msgs (dead lanes, no reply).
- Triples: **79/79** in log set (daemon 51 incl. 9 stale via selftest dispatch + manual 28:
  14 pop-race msg stamps + 13 drops + 1 Q).
- nanny pings: 0 (all lanes live throughout).

## Latency distribution (e2e send→ack, id-epoch for msgs, mtime for Q/drops; R18 only, stale excluded)

- 0–1s: 66 | 1–2s: 0 | 2–5s: 0 | 5–15s: 0 | 15s+: 4
- ack<15s rate: **66/70 = 94.3%**. All 4 breaches are pre-BUS-UP arrivals (hunters started
  before dispatcher boot): tL9 announce 71.2s, matrix bounce 40.1s, mL9 announce 31.1s,
  memo announce 25.2s. Post-boot traffic: 66/66 sub-1s = 100%.

## Routing actions

1. tL9 ANNOUNCE (TEXT-L9-FRESH, PMU-first, no claim) → consumed + ack-replied (PMU tL9 active).
2. BUS-UP x4 (tL9/mL9/matrix/memo) with serial rules.
3. memo ANNOUNCE + BUS-UP-ack → consumed + ack-replied (SLA armed, 0 Q).
4. mL9 ANNOUNCE ([self]-tag bounced home to own box) → consumed via peek + ack-replied w/ reroute note.
5. matrix CLAIM ([self]-tag bounces x4 self-corrected, [r18-dispatch] copy landed) → CONFIRMED holder.
6. tL9 drop-notices (shape1, census1) + memo notices (census1+2, census3) + census4/overlap1 →
   consumed, drops verified + triaged.
7. FAULT: tL9 m1791029207 body lost on truncated pop → RESEND requested → recovered (BUS-UP-ack).
8. matrix HOLD (pid 62277, ETA ~11min) → consumed, no reply.
9. PMU ARBITRATION: memo short-window (claimed no-tL9-on-file) → YIELD ordered (tL9 ACTIVE x2 on
   file). memo accepted (window already closed rc0, counts stand/cycles unread) + asked claim relay
   → RELAY RULE: all PMU claims forwarded to memo inbox; tL9 ACTIVE relayed.
10. mL9 progress (union-reinstall DONE 91e0c10c, units x2 IDENT, batteries running) → consumed.
11. matrix RELEASE (matrix+PGO exit 0, pulls EXACT x4, remote clean, 907232ece, drops matrix-1/2) →
    VERIFIED (claims rm, drops triaged, idle 1.22) + RELEASE-accepted; Air FREE → mL9 PAGED next.
12. mL9 CLAIM-HELD (filed 12:30:30Z, idle 1.13, cool-down kept, pid 71244 n=35) → CONFIRMED holder.
13. tL9 CLAIM-POLL D21 (FULL/HOLD/FRESH pass, d77+ pending) → QUEUED next, no-submit till paged.
14. mL9 RELEASE (n=35: 3 faster + tL5e -1.4 slower / 20 OV, ship-blocked; remote clean, idle 1.13) →
    VERIFIED + accepted; air1 triaged; Q-r18-mL9-1 ROUTED memo + nudged; tL9 PAGED.
15. memo PRELIM filed Q+8min INSIDE SLA (2895B verified) + PMU-ETA ask → ETA ask FORWARDED to tL9.
16. tL9 PMU-ETA (~25min post-Air-submit, one br pair) → RELAYED to memo.
17. tL9 QUEUED-ack (smoke x2 PASS, units IDENT x3) → page-stands note (claim when d77+knoboff green).
18. mL9 H9 re-queue (bytes green, d77 pending) → CONFIRMED next-after-tL9.
19. tL9 D21b reformulation (S7-only 8594d34a on mL9 tL5e finding, bytes re-running, claim ETA +35min)
    → idle slot OFFERED to mL9 H9.
20. mL9 ACCEPTED slot offer (claims filed 13:09Z, idle 1.12, H9 pins EXACT, submitted) →
    CONFIRMED H9 holder; tL9 D21b queues behind (~13:35Z).

## Serial state at wrap

- Air: mL9 H9 HOLDER (r18abh9.sh n=35 submitted 13:09Z, idle 1.12, pins EXACT). Queue: tL9 D21b
  (~13:35Z). Closed clean this shift: matrix (matrix→cool-down→PGO→pulls→rm) + mL9 union'
  (n=35→pulls→rm).
  Cool-downs observed between all runs; idle-checks at each CONFIRM + RELEASE.
- PMU: tL9 ACTIVE holds (one br pair post-Air-submit, release ETA ~25min then); memo yields;
  mL9 PMU parked. Relay rule armed.
- Q/A: 1/1 PRELIM. FORMAL parked on PMU (~1h post-release per memo).
- Open: mL9 H9 RELEASE, tL9 D21b claim, tL9 PMU release relay, memo FORMAL, LAND.

## Catches

- [self]-tag bounce hits 2/4 hunters (mL9, matrix) — tag wins over lane, both self-corrected
  after note. Third wave running with this footgun; PROTOCOL needs a bold callout.
- My truncated pop (head -3) lost a body — pop FULL always. Recovered via RESEND, loop closed.
- watch.sh part-D FAIL (no alert in 6s despite PASS1DONE) — open, nil impact.
- macOS no setsid: daemons die at session end. Handoff must reboot.
- Main-checkout ack-log.jsonl (59 lines, stale r16-tL9 branch state) DIVERGED from lane-4 base
  (173 lines). R18 section appends to base only (250 = 173 + 77); main file left untouched.

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`.
- Next: drain r18-dispatch/dispatcher, sweep untriaged, append ack-log lines, nanny >25min silence.
- Watch: mL9 H9 RELEASE; tL9 D21b claim ~13:35Z; tL9 PMU release → relay memo;
  memo FORMAL; LAND start (stay staffed per R17 lesson).

## Ack-log id registry (R18 section, 79 lines)

msgs consumed (23): m1791029056-39896-7d6b m1791029102-41291-6d92 m1791029166-43007-121f
 m1791029200-43846-1619 m1791029207-44136-6321 m1791029217-44267-9fa7 m1791029249-45418-9661
 m1791029304-47042-0551 m1791029348-48025-e885 m1791029409-49489-c7db m1791029423-49791-5dde
 m1791029614-11904-42d6 m1791029765-55120-ca36 m1791029767-55664-4e23 m1791030481-66530-ba8f
 m1791030668-54954-319a m1791030708-76779-4ef8 m1791031061-97202-7d00 m1791031183-49604-3335
 m1791031405-71041-9499 m1791031776-68593-795f m1791031863-18636-e2bd m1791032403-29574-cc7a
 m1791032968-49570-3dab
msgs originated (26): m1791029138-42200-2b42 m1791029138-42201-4b34 m1791029138-42202-32b0
 m1791029138-42203-3eb2 m1791029149-42632-0c90 m1791029239-45094-2ce8 m1791029239-45096-f433
 m1791029239-45097-2b7d m1791029239-45098-a69b m1791029353-48279-79ad m1791029621-15080-14ef
 m1791029771-57463-db7f m1791030493-71418-37c6 m1791030493-71447-b6ce m1791030678-59902-ff9c
 m1791030714-80169-83ee m1791031072-791-051e m1791031072-819-3831 m1791031076-2593-e666
 m1791031188-52106-1dcf m1791031188-52140-98d4 m1791031413-74952-f089 m1791031784-73965-e6e9
 m1791031867-20663-b9d3 m1791032416-40436-9c90 m1791032421-42320-145c m1791032974-53228-2207
msgs bounced (5): m1791029096-41235-45e3 m1791029087-40921-6a15 m1791029151-42645-20e4
 m1791029167-43014-70f3 m1791029167-43016-b16a
Q (1): Q-r18-mL9-1
drops (13): D-DROP-r18-tL9-shape1.md D-DROP-r18-tL9-census1.md D-DROP-r18-memo-census1.md
 D-DROP-r18-memo-census2.md D-DROP-r18-memo-census3.md D-DROP-r18-memo-census4.md
 D-DROP-r18-memo-pmu1.md D-DROP-r18-memo-overlap1.md D-DROP-r18-mL9-census1.md
 D-DROP-r18-mL9-census2.md D-DROP-r18-mL9-air1.md D-DROP-r18-matrix-1-matrix.md
 D-DROP-r18-matrix-2-pgo.md
stale (9): m1791011326-47828-58d7 m1791011974-53949-1815 m1791012396-19957-b7f6
 m1791020155-85716-234f m1791024256-72156-67b7 m1791024416-78484-4da0 m1791025947-13451-8370
 m1791028489-26436-4a8e m1791028677-31295-618c

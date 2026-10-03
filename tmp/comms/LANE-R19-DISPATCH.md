# LANE-R19-DISPATCH — wave dispatcher log (r19-dispatch, lanes/r19-dispatch)

Shift: 2026-10-03 16:50–21:15Z (~4.4h, ~60 parks). Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r19-dispatch/dispatcher/r19-mL9/r19-matrix/r19-memo/r19-tL9 + legacy).
Daemons: `ackd.py --run-secs 14400 --no-backfill` + `dispatch.py --run-secs 14400`
(logs NVME waves/r19-dispatch/logs/); both hit 4h exit-0 mid-staff, REBOOTED fresh 4h, gap scan 0 missing.
Base: abdcc25b9 (lane-4 tip, R18 land in tip). Cold-start fix ACTIVE: selftest FIRST (no live daemons),
then daemons, then BUS-UP.
Scope note: ack-log covers dispatcher-handled traffic (consumed + originated + dispatcher-lane bounces
+ peeks + Q + drops). Direct hunter↔hunter mail (daemon ack pair/triple, never touching dispatch
lanes) stays in ack/ + daemon logs only — same convention as R18.
Time note: wave heartbeats use local-as-Z (UTC-4); this LANE uses TRUE Z throughout.

## Selftest

A/B/C PASS (wake 0.006–0.019s, ack ~0.001–0.013s, triple hop 0.000s, sink e2e 0.009s).
Part-D FAIL same-as-R18 (watch.sh no COMMS-NEW/MAILBOX-DROP, nil impact, hunters use direct ls).
Footnote: `selftest.py --help` RUNS the selftest (no --help flag); its embedded dispatch correctly
routed 6 live pre-boot msgs (tag/route-honored) before real daemons booted.

## Counts

- msgs handled: **104** — consumed 29 (own pops: r19-dispatch 25 + dispatcher 4),
  originated 65 (4 BUS-UP + 61 replies/CONFIRM/GRANTs/relays/pages/pings/nudges/rulings),
  bounced-via-dispatcher/peeked 10 (memo announce x2 + memo PRELIM-notices x2, tL9 BOOT + Q-filed
  + drop-notice + P1-note + E3b-?/d2d1, mL9 Q-notify; all tag/route-honored, 4 relayed onward).
- drops triaged route none: **24** (mL9 shape1/sv1/sv2/qcensus1/pmu1/h1h2kill/nf1/bytes1/bytes2/air1,
  tL9 e01/sv1/shape1/p1/e3a/pmu2, memo census1/fusion1/spanfloor1/arcs1/h1h2/pmu1, matrix-1/2).
  4 proactively (shape1/sv2/p1/qcensus1 pre-notice; bytes1/nf1/pmu1 no-notice).
- Q: 4 (Q-r19-tL9-1, Q-r19-mL9-1/2, Q-r19-mL9-3 endgame) all routed memo + nudged/paged.
  Answers: 4/4 FORMAL (tL9-1, mL9-1, mL9-2, carry r18-tL9-1). Q3 OPEN-carried (memo-dark, see below).
  Q/A r19: 4/3 FORMAL + 1 open-carry.
- Q-files by dispatcher: 0 (no STUCK; route-only).
- stale drains: 0 (dispatcher lane had R19-only at boot; legacy backlogs untouched).
- Triples: **132/132** in log set (daemon 82 + manual 50: 4 Q + 24 drops + 22 own-pop stamps).
- nanny/pings: 8 (memo 5: SLA-nudge + 25min-nanny + 2 resident-checks + Q3-page; mL9 3 pings).
  mL9 answered 2/3 (3rd mooted by slot-req); memo answered 0/5 (wrapped, see catches).

## Latency distribution (e2e send→ack, id-epoch for msgs, mtime for Q/drops; 132 rows)

- 0–1s: 121 | 1–2s: 3 | 2–5s: 1 | 5–15s: 0 | 15s+: 7
- ack<15s rate: **125/132 = 94.7%**. All 7 breaches are pre-boot arrivals (hunters started
  before dispatcher boot, acked by selftest-dispatch at +34–129s). Post-boot traffic:
  125/125 ≤5s (121 sub-1s) = 100% inside bar.

## Routing actions

1. mL9 ANNOUNCE (mixed-L9e hunt, Q1 coming) → consumed + ack-replied.
2. memo ANNOUNCE x2 ([self]-tag; one bounced home) → consumed via peek + ack-replied w/ reroute note.
3. mL9 Q-notify (Q1+Q2 filed, route memo) → daemon-relayed memo; Qs verified + triaged.
4. tL9 BOOT + Q-filed ([self]-tag bounces) → consumed via peek + ack-replied; Q verified + triaged.
5. BUS-UP x4 (all lanes) with serial rules.
6. matrix ANNOUNCE (n=70 + PGO plan) → consumed + ack-replied.
7. memo PRELIM-carry notices x2 ([self]-tag bounced to own box) → peek-consumed; tL9 copy RELAYED.
8. matrix CLAIM (n=70+PGO) → VERIFIED (3 files, pins EXACT, Air idle 1.42, no jobs) → CONFIRMED.
9. mL9 sv1-puzzle (route memo, intercepted) → drop triaged + RELAYED memo + ack-replied.
10. mL9 PMU-CLAIM (pair ~10) → GRANTED (tL9 free, memo yields) + relayed memo/tL9.
11. tL9 drop-notice + P1-note ([self]-tag x2) → drops triaged; P1 RELAYED memo + tag note.
12. SLA BREACH (3 Qs past 15min, memo silent) → NUDGED memo.
13. mL9 ETA-ask → RELAYED as memo nanny (25min silence).
14. memo 3-PRELIMs filed (~19min, breach owned) → VERIFIED + notified hunters; breach closed.
15. memo drops census1/fusion1/spanfloor1 → triaged + fanned to hunters.
16. memo arcs1 + nanny-reply (staleness ACKED: box-drain lag, not work lag) → triaged + fanned.
17. matrix RELEASE (n=70+PGO, gap ~200s) → VERIFIED (claims rm, idle 1.54, remote-clean) → accepted.
18. matrix-1/2 drops → triaged (SHIP-CONFIRM both-pp quoted; PGO 5/19 run9-transient).
19. mL9 PMU-RELEASE (10/10) → VERIFIED (10 tlz, 0 raws) → accepted; memo paged next, tL9 FYId.
20. memo h1h2 + FULL-lo PASS → triaged + fanned (sv puzzle closed).
21. mL9 pmu1 (V1 AIR-DECIDES) → triaged; tL9 hb PMU-claim VOIDED (heartbeat ≠ claim; FREE, memo next).
22. memo PMU-CLAIM (24-run) → GRANTED + relayed; ACTIVE acked.
23. mL9 h1h2kill (route memo, intercepted) → triaged + RELAYED memo + ack-replied.
24. tL9 E3 PMU-claim (proper untagged) → QUEUED behind memo; e3a triaged.
25. memo PMU-RELEASE (24/24, 24 tlz 0 raws) + pmu1 (lo/full KILLED) → accepted + triaged; tL9 PAGED.
26. memo 4-FORMALs → VERIFIED (CLOSED markers) + notified hunters; Q/A 4/4 FORMAL diff 0.
27. memo RESEND-ask (truncated pop) → full body RESENT; loop closed.
28. tL9 PMU-ACTIVE (E3 pair) + knoboff PASS → logged.
29. tL9 FORMAL-consumed + recipe-block → memo NUDGED (stale: tL9 self-resolved via HINT-P22-PMU).
30. mL9 nannied (25min) → ALIVE + nf1 triaged.
31. tL9 PMU-RELEASE (13/13, 13 tlz 0 raws) + E3 KILLED pre-Air → accepted + pmu2 triaged.
32. memo resident-check (39min) → unanswered. tL9 LANE CLOSED aba4109cf (KILL) observed.
33. mL9 nf1/pings; bytes1 triaged. mL9 d77/FULL PASS peeked (batteries live).
34. mL9 V1 AIR-SLOT req → Air FREE idle 1.31 → ETA IMMEDIATE on claim-poll.
35. mL9 HELD + submitted PRE-CONFIRM → retro-CONFIRMED (claim+pins+pid verified) + FORM BREACH logged.
36. mL9 V1 RELEASE (0 faster + 4 SEP-slower) → VERIFIED (claims rm, idle 1.28, cmp n=35/35 + TSVs
    first-hand; speed-suspicion raised + WITHDRAWN) → accepted; kill logged.
37. mL9 Q3-ENDGAME (route memo, intercepted) + air1/bytes2 → Q triaged route memo + SLA armed;
    drops triaged; memo PAGED LOUD.
38. memo-dark confirmed (no proc, no activity post-commit) → Q2a ANSWERED to mL9 from M9-2 FORMAL
    (S6 LEAVE, on file since 17:48Z true); mL9 box-drain ordered (FORMALs unconsumed).
39. Q3 SLA BREACH (16:28→16:44 local) → RULED: mL9 proceed HOLD-verdict on bedded data, Q3 stays
    OPEN for parent re-staff. Parent REALERT observed later (solo path authorized — aligned).
40. mL9 FORMALs-consumed + HOLD-finalize (Q3 open-carried) → acked; commits 811d4e3fe + 7af283f81
    observed. ALL 4 LANES DONE.

## Serial state at wrap

- Air: FREE. Holders this shift: matrix (n=70 + PGO A/B, claim→CONFIRM→run→RELEASE clean,
  gap ~200s) + mL9 V1 (slot-req → pre-CONFIRM submit [form breach] → retro-CONFIRM → n=35 →
  RELEASE clean). Cool-downs observed between all runs (matrix→mL9 gap ~3h); idle-checks at
  each CONFIRM/ETA/RELEASE (1.42 / 1.54 / 1.31 / 1.28, 0 jobs each).
- PMU: FREE, no queue. Holders: mL9 (10/10 → RELEASE) → memo (24/24 → RELEASE) → tL9
  (13/13 → RELEASE). Relay rule fired on every transition; zero contention (one voided hb-claim).
- Q/A: 4 r19 Qs (3 FORMAL-closed, Q3 open-carried) + carry FORMAL-closed. Q3-peek-mixed needs
  memo/land answer; verdicts independent of it.
- Lanes: matrix 9ad81e155 RANKED / tL9 aba4109cf KILL / memo 97207554a beds / mL9 7af283f81 HOLD.
- Open: LAND start (no r19-land inbox at wrap); Q3 open-carry for land grading.

## Wave verdicts observed (both pp conventions where stated)

- matrix-1 SHIP-CONFIRM: mL9e rel -0.9% / gap-share +2.1pp (median inside); COGAIN mL1e rel +0.1% /
  gap +2.9pp, mL5e rel +0.1% / gap +2.4pp; HOLD tL9e UNCHANGED (overlap); UNMOVED 20/20.
- matrix-2 PGO: 5 SEP / 19 OV (rel-quoted: tL1e +10.7 / tL5e +4.1 / tL9e +4.0 / mL1e +5.5 / mL5e +5.4),
  mL9e SEP→OV run9-transient (stands as measured), 0 SEP-slower 10th straight.
- tL9: E3 KILLED pre-Air by PMU (br +1.96 / ld +6.24 / st +7.41 SEP, misses flat); D21b +0.5
  BANKED-VIA-TIP (prior wave atom); verdict KILL (+5 unreachable by bedded elimination).
- mL9: V1 KILLED on Air n=35 (rel: 0 faster + 4 SEP-slower tL1e -2.8 / tL5e -2.4 / mL1e -5.2 /
  mL5e -3.4; flagship mL9e -2.6 OV; gap-share uncomputed — no SEP-faster cell); diet-codegen-shape
  kill; verdict HOLD (tree == tip).
- memo: fusion family CLOSED by bed (MOVE=NO / elision-SOUND-but-uneconomic / STATIC=NONE),
  lo/full PMU-killed, S6 LEAVE (no second sink), 6 drops, bytes NEW=0.
- Ship bar: NO ship claimed (0 SEP-slower holds wave-wide on SHIP cells, but no +5 vehicle).
  Layout-perturb gate: not triggered (no ship claim).

## Catches

- selftest --help runs selftest (no such flag). Harmless here (routes were correct), footgun noted.
- tag-wins footgun, 5th wave (memo x2, tL9 x4, mL9 route-field OK). All self-corrected after notes.
  PROTOCOL still needs the bold callout.
- worktree checkout interrupted (own killed worktree-add raced parent's setup): 22k files
  restored via `git restore .`; stale index.lock removed only after verifying no live holder.
- heartbeat Z-labels: whole wave writes local-as-Z; TRUE Z = +4h. LANE + ack-log use true Z.
- memo WRAPPED post-commit despite resident-pledge (hb9 "resident till LAND", then dark 2.5h+,
  0/5 pages answered) → Q3 SLA breach → proceed-on-beds ruling. R17 lesson inverted: resident
  means resident; land must grade Q3-carry + consider memo-dark rule.
- mL9 pre-CONFIRM submit (assumed-CONFIRM, the R17 failure mode) — substance clean, form breach
  logged. Retro-CONFIRM is not a workflow.
- my speed-suspicion on mL9 n=35 (105s HELD→RELEASED) was WRONG — small-cell matrix runs fast;
  evidence (cmp + TSVs) verified first-hand before accepting. Suspicion raised + withdrawn on record.
- hunters pop without sender stamps (daemon-routed acks lack sender) → ack-log assembly needs
  hardcoded ORIG id list. waitmsg/pop path should stamp sender uniformly.
- tL9 heartbeat-claim (PMU "CLAIMED" in hb, no msg) voided — heartbeat ≠ claim, restated + queued
  properly on real claim.
- macOS no setsid: daemons die at session end. Handoff must reboot.
- main-checkout ack-log.jsonl (59 lines, stale r16-tL9 branch state) still DIVERGED from lane-4
  base (301 lines). R19 section appends to base only (433 = 301 + 132); main file untouched.

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`
  (logs NVME waves/r19-dispatch/logs/, gap-scan after any restart).
- Next: LAND start watch (r19-land inbox); drain r19-dispatch/dispatcher; sweep untriaged;
  append ack-log lines for post-wrap traffic; Q3-carry handoff to land.
- Watch: memo-dark ruling stands (Q3 open-carry); all serial resources FREE.

## Ack-log id registry (R19 section, 132 lines)

msgs consumed own-pops (29): m1791046333-67803-5717 m1791046466-71323-8850 m1791046532-73182-43de
 m1791046810-80851-1f78 m1791047076-98656-9fb3 m1791047454-7510-ec27 m1791047493-17257-b2dd
 m1791047545-36350-725f m1791047685-99743-5b88 m1791047794-75994-5cf9 m1791047825-96483-6955
 m1791047927-48876-44b0 m1791048042-1022-4bbb m1791048398-12682-ffed m1791048406-17232-d213
 m1791048442-40139-53c1 m1791048687-47706-52aa m1791049518-25304-6d5d m1791049748-59050-20e1
 m1791049805-82812-1039 m1791049820-92121-1d3d m1791050006-71189-aea8 m1791050192-42983-87a8
 m1791051712-59820-6938 m1791059067-37441-0c06 m1791059159-44793-bb90 m1791059264-47603-6933
 m1791059319-49340-d10a m1791060333-5656-b63e
msgs originated (65): m1791046511-72623-12b9 m1791046511-72625-d5a8 m1791046511-72626-d087
 m1791046511-72618-5193 m1791046546-73586-85e3 m1791046546-73587-0738 m1791046546-73588-e2a1
 m1791046546-73584-37ff m1791046582-74622-185c m1791046820-80891-18e0 m1791046820-80888-c5f6
 m1791047085-1357-c968 m1791047086-1375-d345 m1791047086-1306-aa95 m1791047100-4831-132e
 m1791047100-4851-7eeb m1791047100-4813-ada0 m1791047460-9063-13b3 m1791047460-9038-8ce3
 m1791047505-22647-c9e0 m1791047505-22670-18c7 m1791047505-22628-9218 m1791047554-40032-0462
 m1791047554-40050-762a m1791047554-39972-dc6e m1791047694-6708-bf3e m1791047694-6645-79cb
 m1791047804-82772-47c0 m1791047834-1141-9e6b m1791047934-51567-1ab0 m1791047934-51588-48be
 m1791047934-51552-d2b1 m1791048051-4172-3e26 m1791048051-4200-8e4f m1791048051-4126-52ec
 m1791048352-85793-96a1 m1791048404-15580-9985 m1791048404-15617-2e88 m1791048404-15554-f66c
 m1791048699-53785-9d26 m1791048699-53703-24cf m1791048997-29419-c0d9 m1791049527-33165-b9bb
 m1791049527-33059-ef29 m1791049764-66204-5d66 m1791049764-66246-c338 m1791049764-66162-c087
 m1791049810-85305-ee13 m1791050414-19622-42f3 m1791050414-19597-cffc m1791050964-72991-2ec0
 m1791051259-50397-5b74 m1791051872-14867-02e7 m1791052169-81683-83f3 m1791053107-43091-0e6f
 m1791053107-43057-0995 m1791056900-12862-c7e8 m1791059080-39504-b87b m1791059175-45258-7210
 m1791059310-49000-60b7 m1791059338-50141-d9ec m1791059338-50135-936f m1791059955-82889-71dd
 m1791060252-1455-32c0 m1791060339-6224-183c
msgs bounced/peeked (10): m1791046336-67817-e8e3 m1791046336-67819-aa1f m1791046356-68412-c9de
 m1791046373-68785-d481 m1791046423-69918-e4da m1791046460-71292-7383 m1791046460-71294-8518
 m1791047011-90531-ee0e m1791047011-90551-2a38 m1791047915-44055-d2d1
Q (4): Q-r19-mL9-1 Q-r19-mL9-2 Q-r19-mL9-3 Q-r19-tL9-1
drops (24): D-DROP-r19-mL9-air1.md D-DROP-r19-mL9-bytes1.md D-DROP-r19-mL9-bytes2.md
 D-DROP-r19-mL9-h1h2kill.md D-DROP-r19-mL9-nf1.md D-DROP-r19-mL9-pmu1.md
 D-DROP-r19-mL9-qcensus1.md D-DROP-r19-mL9-shape1.md D-DROP-r19-mL9-sv1.md
 D-DROP-r19-mL9-sv2.md D-DROP-r19-matrix-1-matrix.md D-DROP-r19-matrix-2-pgo.md
 D-DROP-r19-memo-arcs1.md D-DROP-r19-memo-census1.md D-DROP-r19-memo-fusion1.md
 D-DROP-r19-memo-h1h2.md D-DROP-r19-memo-pmu1.md D-DROP-r19-memo-spanfloor1.md
 D-DROP-r19-tL9-e01.md D-DROP-r19-tL9-e3a.md D-DROP-r19-tL9-p1.md D-DROP-r19-tL9-pmu2.md
 D-DROP-r19-tL9-shape1.md D-DROP-r19-tL9-sv1.md

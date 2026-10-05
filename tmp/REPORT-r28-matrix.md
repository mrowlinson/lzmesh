# REPORT-r28-matrix (gate timing COMPLETE; slot RELEASED for mL9)

lane: r28-r28-matrix | filed: 2026-10-05T13:55Z | claim: CLAIM-air-slot.md HELD 13:25Z->RELEASE-this-report (GO-r28-matrix-1, matrix FIRST)

## jobs (both exit 0, uncapped gate-timing slot-holder)
- matrix pid 56465: on-box 13:31:25Z->13:41:43Z (618s, ==R27). push 3018f/77.7MB.
- pgo pid 64631: on-box 13:44:58Z->13:46:16Z (78s, ==R27). gap matrix-end->PGO-submit 187s (floor OK).

## gates matrix (all PASS, NO voids)
- SLOT-OK TREE-PIN-OK (fdd6327ba, enc 3fec8aa3/dec 5a147a81) CORPUS-PIN-OK BUILD-rc0/warn0 ORACLE-24/24 sha 1e627ce5==R23-R27 (vecs line EXACT vs R27).
- quiet-try0 load1 1.29, rc0, 264/264 PASS, 20/20x168/168, pin taskpolicy-t0l0, orders 5x[port apple]+5x[apple port], void0, suspect0.
- bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV md5 5d68b09c==R12-R27 (ship-tip dec change: 0 byte-divergence).
- EXACT: MATRIX 24/24 + MATRIX-UPLIFT 24/24 (recompute28.py verbatim md5 1c2551f3 + checker pair). row-audit 20/20x168. WARMUP x24+x2, raw-warmup ABSENT. 9 ns==0 skips = zL0d floor (n=61/70).
- idle-verify first-hand at submit: load 1.07, ncpu 8, 27.0.1, clang 21, 0 bench, disk 0.05MB/s, BB drained (bzserv 20-22% push-churn settled pre-submit; pre-submit gate passed).

## gates PGO (all PASS, no voids)
- try-0 (1.22), enc_base ABSENT, build-port rc0/w0, build-pgo rc0/w2 (log md5 2227c2df==R21-R27), PGO-IDENT 12/12, pgoab rc0, 22x168 rows (20+2 warmup), pin uniform, load1 1.44-1.48.
- EXACT: PGO 24/24 + PGO-UPLIFT 24/24 (shim symlinks, rm'd after per R27). WARMUP x4.

## results matrix: 23 SEP / 1 OV (zL0d n=61/70, same floor cell; 0 pattern flips)
- SHIP EFFECT (dec-side, port-dec-only; enc UNMOVED: mL9e 112.31 EXACT, tL9e +0.1%): tL0d 1552.80 (was 1272.27) / mL0d 1506.02 (was 1262.63) / tL9d 865.05 (was 827.81, bands disjoint) / tL5d 865.05 (was 827.81) / tL1d 875.66 (was 830.56) / mL9d 1533.80 (was 1462.04) / mL1d 1269.07 (was 1184.86). d1 ship lifts L0 flagship + spills +4-7% to L1/L5/L9 dec. full stability table in RANKING (follows).
- SHIP-CONFIRM prelim: tL0d tip 1552.80 vs ship-arm 1572.33 EXACT-x4 (-1.2%); mL0d tip 1506.02 vs 1488.10 (-/+1.2%); PGO legs 1572.33/1488.10 EXACT. bands check in LANE.

## results PGO: 6 SEP / 18 OV (count same, composition FLIPPED)
- +tL0e SEP-SLOWER -2.3% (was OV -1.4): RULE-2 PRIMARY-VETO CLASS. both rigs agree (drop-1 SEP -2.2), pack-level 9/10 (run9 opt 446.43 drag, SEP stands ex-run9), gap 2.68. lean deepened R24 -1.0 -> R26 -1.3 -> R27 -1.4 -> R28 -2.3. 0-slower streak ENDS at 18 (pending memo Q2; limitation does NOT cover std-primary per RULING-L0-DROP1-ENCODE rule 2).
- +mL1e SEP +5.1 (was OV +4.5): PGO reprice on ship tip (R27 drop-1 already SEP +4.2, consistent direction).
- -tL5d OV +5.9 (was SEP +9.2): ship-explained (code leg 827.81->868.06 == banked d1 EXACT incl band). -tL9d OV +6.2 (was SEP +7.7): ship-explained (code leg +3.8%).
- mL5e SEP +5.3 HOLDS (was +5.4): tripwire (i) tripped (drop-1 SEP +5.4 agrees) -> review DONE: pack-driven 10/10 (opt 148.28-148.81, base clean), NO T3 recurrence (run5 148.28 pack, run7 148.81 pack; counters stay run5 2/3, run7 1/3), gap 2.61 (was 1.46). STANDS.
- drop-1: 9 SEP / 15 OV (std 6 + tL5d SEP +5.9 + mL9e SEP +4.5 + mL0e SEP-slower -3.3). mL0e: std OV -3.4, drop-1-only SEP-slower, pack-level lean, rule-1 shape (std clean) — Q2 asks limitation-confirm given deepening (-2.7->-3.4).
- L0d PGO ~0 holds (tL0d -0.6 / mL0d -1.2 OV, 16th round dec-side). L0e PGO-lean streak dead.

## Q/A + drops + follow-ups (no slot needed)
- Q1 CLOSED (PRELIM+FORMAL: tripwire UNCHANGED, pattern=review-trigger, per-wave null). Q2 FILING: tL0e rule-2 confirm + mL0e rule-1 confirm + mL5e concur + flip concurrences.
- drops: DROP-r28-r28-matrix-1-matrix (anchors all-24 + tL5d/mL9 pointers + veto flag) + -2-pgo follow this report. RANKING.md + RANKING-mechanical.txt + LANE-R28-MATRIX + lane commit follow. tiers (FULL/HOLD/FRESH/d77 + units + smoke) need batch-window ruling (request follows; same posture as R27).
- remote-clean VERIFIED (matrix-ev/pgo-ev/bins/idle-logs rm'd, 0 bench, load 1.03). box IDLE.

## handoff
- RELEASE: CLAIM-air-slot.md removed with this report. box FREE for mL9 (queue-2nd). my next: drops -> Q2 -> RANKING -> LANE -> commit -> batch-window tiers -> DONE.

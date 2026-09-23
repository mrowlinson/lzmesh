# AUDIT-R31 — u6z-close chain audit

Date: 2026-09-17. Lane: audit, read_file only (REFRESH31 + OPEN-FIXES R31 + REFRESH22 + Q9-ANSWERS + GAPLOG-u6z + PROMOTE-R37 + MAILBOX #46). No .c, no base search, no commits.

## Verdict: CHAIN SOUND, 2 minor flags + 4 carry-overs

## (1) Triage-R31 closes — ALL UPHELD

- R19 CLOSED-compatible: UPHELD. u6z FLUSH2 first-hand: source proof b2_census L51-52 (lenc+=4) / L68-69 (OL 7 / 1B 3); 73-vec rebuild, natives 6/6 PIN-OK, XCHECK R19-FLIP-CC==u6y-c001 byte-ident; CC 6/6 + 13/13 accept exactly u=18/19/20 (45B) BOTH trees incl M36-live; frozen mirror 0/6+10/13; floors 3/3; zero M35→M36 delta. R31 restatement matches GAPLOG numbers exactly. R20 "REFUTE" = missing-lenc+=4 drift, not u6x regression — justified.
- M37 CLOSED-vacated: UPHELD. R30 conditional was merge-iff-verdict-names-defect else MOOT-record; u6z VERDICT NO-DEFECT zero edits → vacate correct. DUT routes M36.
- u18 EXPLAINED + P1 KEPT: UPHELD. Mechanism (ds-cap prefix artifact; @cap31 ACCEPT 31B byte-ident port_v057.out / @70000 REFUSE; lane@70000==oracle both-refuse) matches GAPLOG. Cap-watch KEPT not dropped: P1 count 2→2, R12 closes, port@70000 direct still owed (T3 tail), (floor,cap) sweep + S4.4-C17 carry. Correct.
- T4-split applied: UPHELD. Oracle-half REFUTED / port-half UNREFUTED-possibly-CC (lane-proven both trees) follows u6z-(c); revision still owed, zero decodes. Correct.
- T2-flag on u6z-(ii): UPHELD. u6z owed-(ii) repeats bare "MUST use count-consistent" with no T2 reconcile; R31 flags it, R12 keeps BOTH legs oracle-first. Correct — never cite u6z-(ii) bare.
- S5.13 reconciled: UPHELD as record hygiene (S5 ends S5.9; rule = S3.13; slip). Caveat: spec text unverifiable from audit lane.
- Counts: UPHELD. 2 substance + 2 intake + 0 notes; open 31 net-0; 0 P0 / 2 P1 / 10-21 unforked across R30/A30/R21/#44/#45/#46. OPEN-FIXES R31 split matches REFRESH31.

## (2) Verdict-R22 — UPHELD

- 10/21 HOLDS, zero flips: UPHELD. u6z touches no R11 row, no R7R1, no emission; Q9 answers absent at R22 read (Q9b running). G6 HOLD R7R1-gated correct.
- G16 narrow: UPHELD, RIGHT CALL. Drops mechanism leg (trace-proven + consumed) + R19 leg (answered-compatible first-hand both trees). NOTE: goes one leg beyond A30's "mechanism only" guidance — JUSTIFIED because u6z Final (post-A30) answers R19; A30 read u6y-partial only. Made explicit here.
- CC-leg added: WELL-FOUNDED (A30-T1). Q8 probed frozen-count only (byte-proven 4/4); lane CC-accepts (R20-CC 6/6+29/29, R19-CC 6/6+13/13) never oracle-probed. "M36 CORRECT holds frozen-class only" cite-form binding. Correct.
- ~97% HOLD: UPHELD. Legs gained wash against T1/T2 record-debt; R7/R12/emission still cap. Reasoning sound.
- Process note: R22 read REFRESH31 ENOENT → R30 fallback. Expected (R31 filed after R22 read); T5 fork PARTIAL at R31, full fold owed. Not an error.

## (3) Q9-answers — SOUND, all calls UPHELD

- Data: 21 encodes + 3 fault-probe = 24/60 budget. ALL container-RAW (outlen n+6, tag 00, verbatim + END, rt-ok), full hex + sha12 per vector. Honest negative result.
- Leg (a) NEITHER, no flip: UPHELD. a01..a10 + a11 unanimous RAW (no split → no A/B signal); c05 RAW predicted PASS; c11 RAW predicted REPEAT under BOTH readings FAIL → per REQUEST rule (controls must match else no ruling) no ruling for A or B. Correct. c11 fault probe byte-identical all 4 levels supports level-independence at n=11.
- Masking rule: SUPPORTED. Every Q9 miss is at container layer (RAW-store vs COMP framing masks S5.5 token-mode for all n≤51 vectors). Generalization bounded to sample; larger-n boundary hunt correctly scoped to owner, not run.
- Leg (b) pads NOT pinned: SOUND. No lanes/pads/residue observable; rollback indistinguishable in-wall; len[44] unprovisionable from RAW-store. Conditional b1 bytes recorded IFF oracle-suite T5 input == b1 shape (flagged unverifiable in-wall). Correct.
- Leg (c) Test4 re-scope: DIRECTED CORRECTLY. Byte-mode container claims refuted per REQUEST rule; tok reading NOT confirmed either (no HUF bytes). Re-scope toward COMP-framed vectors / larger n / oracle-internal dumps. Correct.
- Consequence: pack3 verdict legs (precedence flip-or-keep, H1/H2/T5 golden, Test4 domain) ALL still owed. Triage R31 predates answers (folded REQUEST as intake, Q9b-running) → answers fold owed at R32. G8 stays pre-emission.

## (4) Promote-block — LEGITIMATE, stage COMPLETE

- ENOENT block: UPHELD as legitimate procedural. DERIVATION.md ENOENT verified 2x (absolute + relative); authoring fresh file from deltas would fabricate record. Audit lane cannot re-verify target (read-forbid) — claim internally consistent, anchor-based Block D by design.
- Stage-complete: VERIFIED against sources. All blocks A1-A6/B1-B6/C1-C7/D1-D5 BLOCKED-with-staged-text; U6Z-ROW numbers match GAPLOG; #46 deltas folded (6-exact+analog census, T2 both-legs C5, T4-split, T5 fork, T6 enc-226, T7 wording, S5.13 watch). Gaps G1-G4 owned correctly.
- FLAG F1 (minor, merger-owned): staged B5 says "R22 may drop mechanism leg only" — R22 (now filed) dropped mechanism + R19. Merger updates B5/G16-note per R22 at apply time.

## (5) New findings + carry-overs

- F1 (minor): PROMOTE-R37 B5 stale vs R22 (above). Fix at merge, one line.
- F2 (minor): Q9 headroom now 36 (24 spent), not 39. Coordinator routes CC-decode extension against 36 remaining if Q9-extension chosen.
- Carry C1: Q9-ANSWERS fold owed at R32 (supersedes "Q9b running"; all-RAW outcome + re-scope routing + G8/T6 consequences).
- Carry C2: CC-oracle probe still homeless (Q9-extension vs R12-oracle-leg); R12 CC expectations BLOCKED until probe exists (T1).
- Carry C3: T2 reconcile owned by R12 (both legs, oracle-first); u6z-(ii) stays flagged.
- Carry C4: T5 full fold owed (#44/#45 + u6y-FLUSH2/3 + pack2 + R21); counts unforked confirmed, fold not assumed. Plus standing: R7/R7R1, T5-replay-EXTENDED, M35-T5 T4-split revision, post-R11 confirmatory, S5.5.
- Gaps noted (non-blocking): Q9 level unspecified in-wall (ran e01, qualified; level-independence shown at n=11 only); Q9 replica/seed own-record (no in-wall copy outside forbidden rounds); len[44]/rollback/tok-modes/T1-T5-canonicals unobservable in-wall.

## Cross-check table

| Item | R31 | R22 | u6z | #46 | Audit |
|---|---|---|---|---|---|
| R19 compatible | closed | leg dropped | FLUSH2 proves | owed→done | UPHELD |
| M37 vacated | closed | vacated | NO-DEFECT | conditional→done | UPHELD |
| u18 explained+kept | P1 kept | narrowed watch | FLUSH1 explains | cap-suspect | UPHELD |
| Counts 0/2/31/10-21 | unforked | net-0 | — | match | UPHELD |
| T4 split | applied | carried | (c) supports | — | UPHELD |
| T2 flag | flagged | carried | (ii) bare | — | UPHELD |
| Q9 NEITHER/mask/rescope | intake (pre-answers) | answers absent | — | filed/request | SOUND, fold owed R32 |
| Promote blocked+staged | — | — | row matches | deltas match | LEGITIMATE, F1 |

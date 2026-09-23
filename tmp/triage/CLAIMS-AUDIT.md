# CLAIMS-AUDIT.md — Stage-6 claims auditor (lane FINAL/closed vs merge-proof + battery)

Date: 2026-09-17 (round4; R1/R2/R3 lines kept, R4 deltas inline).
Auditor wall R4: gaplogs u25/u27/u28/u6v (claims only, no .c) +
DECISIONS.md M28/M29 + COMP-VERIFY-R12/R13 + OPEN-FIXES.md +
REFRESH12-NOTES.md. R3 wall was: gaplogs FINAL/closed + M22-M25 +
FUZZDEC-R8 + COMP-R8/R9 + OPEN-FIXES + REFRESH9.
NOT read (out of allow): u19-u24/u26 gaplogs, M26/M27, COMP-R10/
R11, FUZZDEC rounds, all .c. M26/M27/COMP-R11 facts below come
via OPEN-FIXES/REFRESH12 carried entries + R12/R13 rerun tables.
No commits.

Verdicts: PROVEN = merge-proof (byte-ident cmp + oracle legs) or battery
(R4/R5/R6/COMP-R5/COMP-R6) positive. LANE-ONLY = in-lane evidence only
(self-probe/E1/forged-vector/spec-arg), merge/battery proof missing.
CONTRADICTED = merge or battery negative vs claim. Suffix [resolved] =
later lane work fixed + reproven; [open] = still open. Tag [R2]/[R3]/[R4] =
grade changed or added in round2/round3/round4.

## DEC lane

| # | Claim (gaplog) | Verdict | Proof / gap |
|---|---|---|---|
| 1 | u1 framing walker/sizer/glue | PROVEN | Continuous unit/smoke/COMP green; byte-exact roundtrips M10-M21 |
| 2 | u1 gap choices G1-G16 (accept postures) | LANE-ONLY | Choices unpinned (G5 RAW-1000, G16 bo==fo broad vs u6l narrow) |
| 3a | u2 check-chain operational | PROVEN | Runs every COMP decode; zero corruption all rounds |
| 3b | u2 C8-C12 meanings (inferred) | CONTRADICTED [resolved] | Superseded by u6b D-B4 (M9); u2 text stale |
| 4 | u3b COMP wire fail-closed | PROVEN | Posture held all merges; no DEC_DIFF/CROSS_FAIL ever (R4/R5/R6 incl) |
| 5 | u3b G-u3-1 MTF plain-push | CONTRADICTED [resolved] | Retired by u6i; R3 proves dedup (61/61 + 615/615) |
| 6 | u6b D-B1/B2/B3/B4/B5 | PROVEN | M9/M11 byte-ident; M10 run probes; R3 valid-DIFF 0; COMP-R3 161/165; holds R4-R6 |
| 7 | u6b G-u6b-FETCH2 (empty iff dist==0) | CONTRADICTED [resolved] | Superseded by u6l; M16 Apple-bytes pin positive |
| 8 | u6b Huffman held fail-closed | PROVEN | Correct hold (0 DIFF); u6h landed, M13 8/8 |
| 9 | u6h Huffman + suffix-continued core | PROVEN | M13 8/8 oracle-exact incl suffix-continued; COMP-R3 +2; R3 0 DIFF |
| 10 | u6h META5 / DUP / LANERESET-beyond | LANE-ONLY | Explicitly battery-gated; DUP over-accept still open (E-B6); u6p held DUP flip |
| 11 | u6i MTF dedup fix | PROVEN | M15 byte-ident; V1/V2 forges byte-exact; R3 scorecard 5/5 |
| 12 | u6i new-dist-dup-slot | LANE-ONLY | Explicitly unpinned; gates byte-identity (open) |
| 13 | u6j T-cap merged + no-regress | PROVEN | M15 byte-ident; zero delta on 109,760 R3 pairs; holds R4-R6 |
| 14 | u6j T/R boundary positive (62912/62913, 62880/62881) | LANE-ONLY | No merged-binary boundary-pair probe recorded anywhere (still owed) |
| 15 | u6k EXP guards + cap-prefix | PROVEN | M17 byte-ident + P0: 1536B port==oracle ident; gates 318/0; COMP-R5/R6 EXP byte-identical |
| 16 | u6k expansion-5 GONE (full sweep) | PROVEN [R2, was LANE-ONLY] | R5 DIFF 2698->0 (both-ok +2,698 exact); holds R6 DIFF 0; COMP-R5/R6 EXP capped byte-identical |
| 17a | u6k C21 closes REV non-e00 8/16 | PROVEN [R2, split] | R5: 1,968 M17-new -> both-refused (+1,968 exact); 8 non-e00 stay refused R4->R5->R6 |
| 17b | u6k C21 closes REV full-16 (e00 8) | CONTRADICTED [open] [R2, split] | e00 8 carried R4->R5->R6 plen==raw (C21 never fires; u6n/u6p confirm separate mechanism, P1) |
| 18 | u6l ZA root pin (fo==bo sb0-only) | PROVEN | M16 pin on Apple bytes; COMP-R3 zero refuses n>0; holds COMP-R5/R6 |
| 19a | u6l ZA valid-131 GONE | PROVEN [R2, split] | R4 131->0 (via R5 delta + carried R4); R5 valid 2240/2240 agree; holds R6 |
| 19b | u6l ZA mut-1475 remainder (415 carried) | LANE-ONLY [R3, was 417] | 417->415 R8 (2 slack closes byte-exact both-ok); 415 non-slack (e00 288/e01 49/e05 44/e09 34), P1 4th-mech |
| 20a | u6m decoder eats oracle multi-block | PROVEN | M18 leg3: port-dec-oracle79 byte-exact 62881B; stays PASS M19/COMP-R5/R6 |
| 20b | u6m later-litc root + OptA/OptB pick | PROVEN [R2, was LANE-ONLY] | Root confirmed: M19 merged OptA (later extra=ds-3) + 3-leg POSITIVE + COMP-R5; u6m NO-OP stands |
| 50 | u17 later extra=ds-3 fix + v2-clean | PROVEN [R2, new] | M19 byte-ident 5-edit diff + legs 1+2 rc10->rc0 exact; COMP-R5 confirms; L0cap XFAIL->PASS |
| 51 | u6n C21-regression: NO dec edit, cap-side root | PROVEN [R2, new] | M20 port_cli fix + R5: 8 kept refused, 2698+1968 fixed, added 0; gate precision 8/8 true 0 false |
| 52 | u6p lit-FAIL mechanism (wrap->reject) | PROVEN [R2, new] | M21 merged; COMP-R6 2/2 agree-refuse; holds M23-M25 (m21-wrap 8/0 green, COMP-R8 complements). REV-8 persists non-wrap — mechanism only |
| 53 | u6p match-saturate + ZA-flip prediction | CONTRADICTED [open] [R2, new] | COMP-R6 0/7 agree; u6r fix M23 + 7/7 merge-proof + R7 0-flip (via OPEN-FIXES) + R8 added 0; COMP-R8/R9 no wrap rerun, oracle legs owed |
| 58 | u6r match-FAIL (wrapped\|\|mc+2-overflow) | LANE-ONLY [R3, new] | M23 merged + 7/7 forged merge-proof (P2/P4 refuse restored); no oracle cross-legs (COMP-R8/R9 no rerun). MERGED-not-proven |
| 59 | u6q ZA-slack arm (off>br_len accept) | PROVEN [R3, new] | M24 merged + R8: 2/417 flips refuse->accept byte-exact both-ok; arm live M24 T6 P3. Narrow (~0.5%), remainder 415 non-slack |
| 60 | u6q overlong-5B closes carried REV-8 | CONTRADICTED [open] [R3, new] | R8: 8/8 still REV plen==raw, 0 flips either way (arm live M24 T6 P1 forged, no carried row exercises 5B). Exclusions now cap+wrap+overlong |
| — | u6c/u6d/u6g checkpoint-only; u6o/u6t absent; u6v reads-only | (no claim) | No FINAL/closed claim; not audited [R4: +u6v FLUSH1 intake, zero code] |

## ENC lane

| # | Claim (gaplog) | Verdict | Proof / gap |
|---|---|---|---|
| 21 | u1 G1 bare-only | CONTRADICTED [resolved] | u8 full-only + M14 revert; R-E-B1 SPEC-WINS |
| 22 | u1 G7 LE + enc vectors | PROVEN | All byte-ident results; vectors intact every round |
| 23 | u2 finder (hb/consts/query) | LANE-ONLY | Unwired to merged COMP; u12 dup-consts + u18 3rd const set widen divergence |
| 24 | u3 lazy/budgets/tiers | LANE-ONLY | Helpers mostly unexercised (long_take partly via u15 AABA) |
| 25a | u4 emit-path helpers (modes/token/len/footer) | PROVEN | Byte-ident via u9/u10/u12 paths M10/M11/M16 + u18 reuse COMP-R6 |
| 25b | u4/u5 Huffman PM/canon core | LANE-ONLY | Never fires on merged binary (all COMP is no-H) |
| 26 | u4d G-MAP footer-count-order | CONTRADICTED [resolved] | v2 Q2 fetch-order; byte-ident since M10 |
| 27 | u4d blocked-items held (BOFO/HDRBIT/...) | PROVEN | Correct holds; v2 + u9 later pinned/emitted |
| 28 | u5 "Huffman core CONFORMING, D1-D4 closed" | LANE-ONLY | STALE-CLOSURE RISK: probe-only 18/18, zero end-to-end proof (emit cell still owed) |
| 29 | u7 v2 wiring complete (keep/header/sel) | PROVEN | Exercised byte-ident (runs, N35 pin, gates) |
| 31 | u8 E-B1 full-only | PROVEN | M14 lane==port + CLI probe + 11 unit asserts |
| 32 | u8 E-B3 &3 mask | PROVEN | All COMP tokens ident; C3 re-verified, no regress |
| 33 | u8 E-B4 inline raw-signed | LANE-ONLY | Merged; Apple-proof pending general COMP (C6 caveat) |
| 34 | u8 E-B6 meta-degenerate helper | LANE-ONLY | Uncalled by merged paths; dummy-index open |
| 35 | u8 E-B7 +C3 gate | LANE-ONLY | Latent; no recorded boundary proof |
| 36 | u9 run COMP live | PROVEN | M10: 8 sizes byte-ident, both legs |
| 37 | u9 U9-R1/R2/R3 (run shape) | PROVEN | M10 confirmed (fetch order, footer LE, D=ds) |
| 38 | u10 L0 COMP n<=62880 | PROVEN | M11 9 sizes byte-ident; EXPECTED flip OCCURRED M22 (62880 single-27B -> 79B 3-block o79 IDENT, E2a fix not regress); COMP-R8/R9 E2a+m12proof frozen [R3] |
| 39 | u10 U10-CNT cap 65535 | CONTRADICTED [open] | M12 bisect pre-fix; post-M22 62881..65535 accept 79B, n>65535 (65536/100000) port-RAW vs oracle-COMP by design (COMP-R8 ceiling 34/36). Precedent #1 |
| 40 | u11 token-lit 0x07 | PROVEN | M10 run-shape ident incl 0x07 |
| 41 | u12 SHAPE-P live | PROVEN | M16 ident + COMP-R3 51/51 periodic ident, thresholds, N35; holds COMP-R5/R6 |
| 42 | u12 L0/G4 exclusions legal-RAW | PROVEN | COMP-R3 both legs PASS on excluded cells |
| 43 | u13 no-op revert | PROVEN | M14 lane==port cmp + CLI probe matches u13 reject set |
| 44 | u14 E-B4 helper "CLOSED" | LANE-ONLY | Merged dead-symbol, frozen; Apple-proof pending. Note: gaplog wording stale ("shipped encode is single-RAW" false post-u9; harmless, zero-caller arg holds) |
| 45 | u15 SHAPE-P-LONG emit + oracle-accepts | PROVEN | M18: 45 diffs ALL RAW->COMP zero reverse; AABA100 self-exact + oracle-accepts; pins hold COMP-R5/R6 |
| 46 | u15 byte-identity (1B delta) | LANE-ONLY | U15-G4LONG open (28v29/32v33); COMP-R4/R5/R6 confirm delta persists, oracle-accepts |
| 47 | u16 53B 2-block emission live | PROVEN | M18 53B rc=0; 62881-53B even-split SUPERSEDED by u20 79B M22 (o79 IDENT); o53 53B live at 22027, machinery reused. Holds COMP-R8/R9 |
| 48 | u16 "M12 CLOSED encoder-side", roundtrip flips | CONTRADICTED [resolved] [R2, was open] | Resolved by u17 rework (M19 3-leg POSITIVE + COMP-R5), not u16 bytes as landed. E1 37/37 VOID precedent stands (C7 materialized) |
| 49 | u16 general-62881 27B single COMP | PROVEN [R2, was LANE-ONLY] | COMP-R5: e01/e05/e09 27B self+oracle PASS on merged binary |
| 54 | u18 SHAPE-P-SUF emit + oracle-accepts | PROVEN [R2, new] | M21 T6: 72 COMP self-exact oracle-accepts ident 71/72; COMP-R6 144/144 self+accepts ident 143/144; boundaries lane-exact |
| 55 | u18 byte-identity (p31/e01 delta) | LANE-ONLY [R2, new] | 143/144 ident; p31/e01 take-point style delta (60B vs 61B) + U18-HUF/PMAX/PADHI open |
| 56 | u19 SHAPE-R emission live | PROVEN [R3, was LANE-ONLY] | M22 T5 52/52 (n24 COMP25B EXACT + byte-ident oracle + self + oracle-accepts + p_dec_o); COMP-R8/R9 124 reruns row-ident (42/42 COMP ident) |
| 57a | u20 E2a schedule+o53+B1 | PROVEN [R3, split] | M22 T6 o53 EXACT (22027 53B [16385,5642]) + o79 IDENT 62880/62881/65535 (ds1=32768 B1 pin) + boundaries ident; COMP-R8 29->34 (31 frozen) |
| 57b | u20 U20-TAIL13 absorb tail<13 | CONTRADICTED [resolved] [R3, split] | Falsified (oracle splits 9..12 RAW tiny-tail 41/42/43/44B + 67/68/69/70B); resolved by u22 M24 + COMP-R8 8/8 ident, not u20 bytes |
| 61 | u21 SHAPE-R12 + U21-LIT2 | PROVEN [R3, new] | M25 21/21 (sizes lane-EXACT, self + oracle-accepts + p_dec_o) + LIT2 6/6 accepts+ident; COMP-R9 21/21 legs + LIT2 6/6 + vetoes 6/6 RAW |
| 62 | u21 byte-identity (TOKREPEAT) | PROVEN [R4, was LANE-ONLY] | Closed by u24 tok-REPEAT fix (triage M27), not u21 bytes as landed; R12/R13 TOKREPEAT 40 reruns 21/21 ident + pins + modes, row-identical |
| 63 | u22 E2a slivers TEST2+RAW-tail | PROVEN [R3, new] | M24 9/9 + COMP-R8 29->34 (5 flips at R7-oracle sizes) + sliver-8 8/8 ident/legs/END-exact. Ceiling 34/36 HIT. Lane 7/36 text miscounts 5+2, code exact |
| 64 | u25 E2b 35B terminator design (lit R+2 zeros, len [R-1,C0], bo24) | CONTRADICTED [resolved] [R4, new] | M28 T5: COMP35 lane-layout-EXACT but SELF-refused x3 + ORACLE-REFUSED x3 + NONIDENT x3 (live oracle 32B, not quoted R5 35B pin); R12 OPIN 11/11 32B generalizes run bytes. Resolved by u28 32B, not u25 bytes |
| 65 | u25 9B-gating + tok-0xC0 + veto-removal direction | PROVEN [R4, new] | Gating survives into u28 verbatim; T5b term tok 0xC0 MATCHES u25; veto-removal safe (M28 T5 E2c legs + freeze HELD under merged code; M29 D + R13 VETOEXACT 173/173) |
| 66 | u28 E2b 32B emission + oracle-accepts | PROVEN [R4, new] | M29 T5 145/145 (pin byte-identical hex + self + legs x3 runs); R13 21-cell merge proof exactly 3 flips F5 RAW45->COMP32 ident 21/21 |
| 67 | u28 byte-identity (R-3 + sweeps + bandext) | PROVEN [R4, new] | M29 T5 pin 11/11 port==oracle full-hex x3 + sweep IDENT; R13 sweep ident 5/5 + R2 7/7 ident/legs + bandext 82->42 kept 64/64 ident+legs (stronger than lane self-decode-only probe) |
| 68 | u28 U25-HUF closure (litc>10 terms) | LANE-ONLY [R4, new] | Fail-safe PROVEN (R13 RSWEEP-R9 trailing-12 + 3 ODDFLIP RAW, legs exact); HUF emission open, oracle tighter COMP |
| 69 | u27 SHAPE-R12CD live | LANE-ONLY [R4, new] | Lane-Final (5/5 goldens + 185/185 sweep, 7946/0, black-box lane-decode exact); M29-excluded as non-final at close, no COMP rerun — merge/COMP owes proof. Byte-ident NOT claimed (correct S5.9.a) |
| — | u6/u6b BLOCKED; u23/u24/u26 triage-graded | (no claim) | Merged per triage (M26/M27 + COMP-R11, refrozen R12/R13); R4 audit owed, out of R4 allow [R4] |

(#30 never existed — numbering gap carried from R1.)

## Triage-close audit R4 (OPEN-FIXES.md refresh12 vs M28/M29 + COMP-R12/R13)

Correct closes: M28-refusal (T5 111/9 + T5b pin + revert 3407/
127544 + 810/0, corroborated R12 §1 + POST cmp-identical to R11
binary); u25-35B REFUTED (M28 T5 + R12 OPIN 11/11 generalizes);
COMP-R12 leg (24/24 row-ident, revert 21 0-flip, sweep 5/5);
m22 4-pin FIXED (42/0, R12 unit 810/0 fully green); u28 LANDED
(78/78 real-decode, pin-hex match, E2c preserved — merge proof
then pending, now landed M29); u27 PROGRESSED (hunks1-3 at
refresh time); u6v ABSENT at refresh time (ENOENT, hunt
lane-less); #53/#58 tension STANDS (R12 no wrap rerun — still
stands at R13); u25-35B staleness ban correct (32B both rounds).
STALE (post-refresh12): u28 "merge-pending" -> now MERGED M29 +
COMP-R13 E2b-CLOSED (145/145 + 21-cell proof + bandext 82->42);
u27 "hunk4 owed" -> now Final (hunk4 + 7946/0 + VERDICT, merge
owed); u6v "absent" -> now FLUSH1 reads-only (zero code, hunt
has a lane); m27-e2c-veto F5 3 pins newly stale (R13 807/3,
behavior is the 32B target); COMP-R10 fold still owed (carried);
R12-bundle partly consumed (u28 M29/COMP-R13 done; R6/FUZZDEC-R9/
wrap/M12 still owed).

## Triage-close audit R3 (OPEN-FIXES.md refresh9 vs M22-M25 + R8/COMP-R8/R9)

Correct closes: M25-merge (wholesale 3007 + 8 hunks + 691/0 green,
DECISIONS M25); u21 SHAPE-R12 + LIT2 (M25 21/21 + 6/6 + COMP-R9
21/21 + 6/6); FUZZDEC-R8 + COMP-R8 legs (ran, read directly);
E2a-remainder except U10-CNT (COMP-R8 5/5+3/3 ident, 34/36 ceiling
HIT, 7-vs-8 reconciled); u6q SPLIT-verdict (slack 2/417 PROVEN,
overlong SILENT/falsified, no-op 37/37+246/246); m22-e2a 5-pin
FIXED (691/0 green, 654+37 exact); #53 tension STANDS (COMP-R8/R9
both no wrap rerun, merge-proof only); R7 closures hold R8 (TRUNC/
REV-1024 gone, valid 2240/2240, expansion GONE, C11 holds).
STALE (triage predates post-refresh9 landings): u23 "gaplog absent"
(now Task1+2a+2b+2c, hunk4 landed, compile/freeze owed — needs
wiring-only row, no VERDICT yet); COMP-R9 "owed" (now RAN M25 DUT,
SHAPE-R12 21/21 + LIT2 6/6 CONFIRMED — needs refresh10 bump).
REFINEMENT: U21-TOKREPEAT lead1solo is modes-only (24=24, 0x40 vs
0x48), not 1B-shorter (COMP-R9 §2 vs triage "1B shorter" text).
R2 staleness (u19/u20 rows) fixed by refresh7/8/9.

## Counts

PROVEN 44 / LANE-ONLY 18 / CONTRADICTED 12 (8 resolved, 4 open: #39
u10-CNT + #17b C21-e00-8 + #53 u6p-match + #60 u6q-overlong) /
no-claim 8 (u6c/u6d/u6g checkpoint-only, enc-u6/u6b BLOCKED, u6o/u6t
absent, u23/u24/u26 triage-graded, u6v reads-only).
R3->R4: +4 PROVEN (1 upgrade #62 + 3 new #65/#66/#67),
LANE-ONLY +1 net (1 upgraded out #62, 2 new in #68/#69), +1
CONTRA (#64 resolved), resolved 7->8 (#64).
Zero unverified-claim closures beyond those listed; lane-closed-
but-merge-negative cases: #39 (u10-CNT) + #48 (u16, resolved) + #53
(u6p-match) + #57b (u20-TAIL13, resolved by u22) + #60 (u6q-overlong,
precedent #4: live fail-closed arm, carried-row hypothesis
falsified — mechanism stands, bulk needs 4th theory) + #64 (u25-35B,
resolved by u28; NEW precedent #5: hand-replay is no substitute
for real-decoder verification — 35B lane-exact yet refused both
sides; u27/u28 adopted black-box lane-decode).

## Re-verify list (priority order)

1. 4th-mech-hunt: REV-e00-8 (#17b/#60) + ZA-415 (#19b), non-wrap
   non-cap non-overlong non-slack. u6v FLUSH1 intake (Q1+Q2 rules,
   zero code) — first active hunt lane; code + probes owed.
   FUZZDEC-R9 decides flips. Owner: dec lane (u6v) + fuzzdec lane.
2. Wrap-probe rerun with 79B offsets + oracle cross-legs (closes #53
   forged-vector + #58 beyond M23 7/7 merge-proof; COMP-R12/R13 both
   skipped). Owner: decode/compverify lanes.
3. Fullbattery-R6 post-M29: E1 re-census incl u21/u23/u24/u26/u28 +
   E2b-459 ident count + E2c-120 ident count + E1 growth from F5/g2b
   moves + Adv-s313 M23-close confirm + E2a hold. Highest-volume
   decision. Owner: battery lane.
4. u27 merge + COMP-R14 (SHAPE-R12CD byte-identity; lane-Final
   7946/0, merge owed, no COMP coverage yet). (Decides #69.)
   Owner: enc lane + merge + battery.
5. U25-HUF close (litc>10 terms: RSWEEP-R9 trailing-12 + 3 bandext
   ODDFLIP fail-safe RAW vs oracle tighter COMP; Huffman lane).
   (Decides #68.) Owner: enc lane.
6. FUZZDEC-R9 post-next-dec-merge (4th-mech flips? 0 new rows? same
   pools + frozen pair + pinned oracle). (Re-tests #17b/#60/#19b.)
   Owner: verify lanes.
7. D-B7 positive: T62912/62913 + R62880/62881 accept/reject probe on
   merged binary (#14; owed since R1). Owner: merge/battery.
8. Huffman-emit end-to-end: u5 "CONFORMING" (#28) + u8 E-B6 (#34) +
   enc MTF (#25b-part) + #68-part need a Huffman-emitting COMP cell
   + oracle cross-decode. Owner: enc + battery.
9. M12-62879/80 re-probe vs 79B 3-block frames (CLI rc vs
   byte-exactness; <=80-input window). Owner: enc/fuzz lanes.
10. Latent gates: E-B7 +C3 (#35), E-B4 short-rule ident (#33/#44),
    finder u2-vs-u12-vs-u18 consts (#23) + U23-TOKREPEAT watch +
    u21/u23 rem<9 analogs. Owner: enc lane + battery.
11. Test-lane: m27-e2c-veto F5 3-pin flip to 32B-COMP (R13 807/3
    stale-FAIL; behavior is the 32B target) + n39-shape unit/battery
    pins (M28-T4 blind gate, now pin-able vs 32B). Owner: test lane.
12. Triage refresh13: fold M29 + COMP-R13 + u27-Final + u6v-FLUSH1,
    diff DECISIONS.md M-log first (fix 5 hygiene); COMP-R10 fold
    still owed. Owner: triage.
13. Spec: S4.4 wrap carve-out + C-NEW1 docket (COMP-R6 vectors +
    M5/M6/M7 controls as CR battery). Owner: coordinator/spec-query.
CLOSED from R3 list: TOKREPEAT close (item 6, #62->PROVEN via
R12/R13 21/21); u23 finish+merge+COMP (item 5, triage-graded
M26/COMP-R11 — claims-audit with expanded allow still owed);
fullbattery-R5 ran (item 3, superseded by R6 post-M29); triage
refresh10 staleness (item 11, new staleness item 12).

## Process fix (required; adoption status R4)

1. Triage CLOSE needs merge-proof pointer (MERGE-M# + leg/probe id).
   ADOPTED refresh4. R3 spot-check: refresh9 closes all carry pointers.
2. Split close labels: CLOSED-PROVEN vs CLOSED-MERGED. ADOPTED refresh4.
   u6r/#58 + #53 correctly MERGED-not-proven in refresh9; #69 u27
   correctly LANE-ONLY lane-Final-not-merged in R4 (no CLOSED-PROVEN
   until merge/COMP).
3. Self-probe/E1 (same-reading coherence, C7) closes emission/wiring
   ONLY. ADOPTED refresh4 (u16-VOID + u18-914 precedents cited).
   R2 EXTENSION (forged demos need oracle legs) HOLDS R4: #53/#58
   stay MERGED (COMP-R12/R13 no rerun); R4 PRECEDENT #5 (#64): lane
   hand-replay insufficient for emission claims — real-decoder
   verification mandatory before reflush (u25 35B lane-exact yet
   refused both sides; u27/u28 adopted black-box lane-decode; u28's
   self-decode-only probe still weaker than merge byte-identity).
4. Spec-derived numeric caps need accept+reject boundary-pair probes
   (both sides) as the close gate. ADOPTED refresh4 (u10-CNT precedent).
   #14 D-B7 still owes its pair (item 7 above).
5. Triage refresh must diff DECISIONS.md M-log first. PARTIAL: refresh12
   folded M28 + COMP-R12 promptly, but post-refresh12 M29/COMP-R13 +
   u27-Final + u6v-FLUSH1 are stale again (item 12). Re-run each refresh.

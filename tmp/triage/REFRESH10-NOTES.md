# REFRESH10-NOTES.md — OPEN-FIXES refresh10 (DIVERGENCE-R5 + COMP-R9 + CLAIMS-R3 + u23-advance + u6t-lands)

Date: 2026-09-17. Folds: DIVERGENCE-R5.md (M22 DUT,
ENC_DIFF -1839 net, E2a 234->0 CLOSED, E2b 1->459, E2c NEW
120, Adv-4 s313), COMP-VERIFY-R9.md (M25 DUT, SHAPE-R12
21/21 + LIT2 6/6 + zero drift 14/14), CLAIMS-R3-NOTES.md
(40 PROVEN, #57 split, #58-#63 new), GAPLOG-u23 headers
(Tasks 1/2a/2b/2c/5/4 FLUSHED, 88/88, freeze+VERDICT owed),
GAPLOG-u6t headers (FLUSH1 reads done, zero code),
GAPLOG-u21 re-check (VERDICT stands), DECISIONS.md (ends
M25, no M26+), prior OPEN-FIXES + REFRESH9-NOTES.
u24/u25/u6u gaplogs ABSENT (no-show). No .c read. No commits.

## Source-by-source delta

- DIVERGENCE-R5 (M22 DUT dc32d2bb, NOT M25): FAIL valid
  campaign, 59752/59752 cells, 0 skipped. ENC_DIFF
  20607->18768 (-1839 net): E1 20372->18189 (-2183
  SHAPE-R/SUF conversions; R4 floor s03-n24-runs now
  PASSES via SHAPE-R, new floor s14-n24-runs; e00 floor
  UNCHANGED s01-n43-zeros) + E2a 234->0 CLOSED by u20
  alone (all 579 p<o cells e01/e05/e09; o53/o79-vs-p27
  shapes absent) + E2b 1->459 (+458 SHAPE-R take-point
  packing: port bo=fo=16 vs oracle 24, firstdiff@5, both
  legs 459/459 exact, e.g. s00-n39-runs 27B vs 35B) +
  E2c 0->120 NEW (port COMP where oracle RAW, n=24..37,
  firstdiff@0, both legs exact, below TIER gates,
  M22-T5-predicted G8-class, e.g. s03-n29-runs 27B vs
  35B RAW). Decode full-tier ZERO holds (R4->R5: zero
  DEC/DIFF/CROSS/ROUNDTRIP/NONDET). Adv 0->4 REGRESSION
  (dec-s313-maxlen all sels: mc+2 u32-wrap forge, port
  rc=0 16777216B S2.7-min2 bytes vs oracle rc=10;
  report suspects u6p saturate — M23 u6r FAIL landed
  AFTER M22 DUT, likely closes it; re-probe owed).
  COMP byte-match 32.3%->38.7%. Per-selector ENC: e00
  -234 (exactly E2a), e01/e05/e09 -535 each. DUT=M22:
  u22/u6q/u21 narrowing UNMEASURED (R6 re-census owed).
- COMP-VERIFY-R9 (M25 DUT 64325ad9, frozen bin, ALL
  probes vs freeze; no source read): M25 CONFIRMED.
  SHAPE-R12 21/21 (SELF+ACCEPTS+p_dec_o, END-exact, 0
  crash/nondet; 18/21 size pins — 3 singleton3 misses
  are my layout guess vs deleted transient probe, BOTH
  sides 32B ident, not port); U21-LIT2 independently
  CONFIRMED (6/6 accepts + 6/6 ident, no REFUTED
  record); vetoes 6/6 RAW + extras 6/6 (ident 5/6, only
  E-long lead1 delta); TOKREPEAT refined (§2: 1B-shorter
  lead1/lead1len/lead1esc + SAME-size modes-only
  lead1solo 0x40-vs-0x48). Zero drift: 14/14 rerun
  files row-identical (179+124+175+36+8+283+EXP+M12).
  Unit 691/0 re-confirmed (matches M25 T4 exact).
  Verdict: u21 live+proven on frozen bytes; remainder
  = follow-ups (TOKREPEAT, R12B, U10-CNT, Huffman).
- CLAIMS-R3 (M22-M25 + R8/COMP-R8/COMP-R9): PROVEN
  35->40 (+#56 u19 SHAPE-R, +#57a u20 schedule/o53/B1,
  +#59 u6q-slack, +#61 u21+R12+LIT2, +#63 u22 slivers);
  #57 SPLIT (57a PROVEN + 57b CONTRA[resolved] TAIL13);
  new LANE-ONLY #58 (u6r match-FAIL, oracle legs owed)
  + #62 (TOKREPEAT 9/21 ident); new CONTRA[open] #60
  (u6q-overlong carried-REV falsified, 0 flips). Holds:
  #19b LANE-ONLY (415 non-slack), #38/#47/#52 PROVEN,
  #39/#17b/#53 CONTRA[open], all else unchanged
  (zero-drift/hold). Counts 40/17/11(7res, 4open:
  #39 #17b #53 #60)/7 no-claim. Audit: refresh9's 7
  closes CORRECT + #53 STANDS correct + R7-holds-R8
  correct; 2 STALE (u23 "absent"->wiring, COMP-R9
  "owed"->ran) folded HERE; 1 REFINEMENT (lead1solo
  modes-only) adopted. Re-verify priority adopted
  into §Reruns (item 11 triage-refresh10 = THIS file).
- GAPLOG-u23 headers (SHAPE-R12B, U21-R12B partial
  close): Tasks 1/2a/2b/2c/5/4 FLUSHED — hunk4 ~300-line
  section landed, compile PASS zero-warning (Task 5),
  88/88 flips+vetoes (Task 4: 6 E1-trigger golden
  families e01/e05/e09-ident 27-33B, e00 RAW; vetoes
  trailing/G3/L3/TIER-2/C6/lit-HUF hold; disjointness
  PROVEN u23/u21/u19; C7 caveat stands, non-first lit3
  = merge-decides risk, S4.3 order + M16 p=7 precedent).
  Owed: Task 3 byte-freeze + VERDICT. NOT merged (no
  M26 in DECISIONS). Row upgrades wiring-only to
  merge-pending. (CLAIMS-R3 read u23 at hunk4-only —
  compile+flips postdate R3, folded here.)
- GAPLOG-u6t headers (4th-mech hunt): EXISTS — was
  ABSENT refresh9. FLUSH1 reads done (R8 + dec.c 1515
  lines + S1-S7 + appendices + AMENDLOG + AUDIT + h +
  M1-M25 + u6b/u6k/u6l/u6p/u6q/u6r; v2 accept/reject
  map: ALL MAJORs closed, code enforces every
  MUST-reject, extra-strict arms kept). NO CODE yet.
  Next: e00 hypothesis + ZA-bulk mechanism +
  implement-or-QUERY + probes + compile. Row upgrades
  no-show to reads-only IN PROGRESS.
- GAPLOG-u21 re-check: VERDICT stands (SHAPE-R12 LIVE
  83/83 first-run-green, disjointness, byte-freeze,
  C11 clean). No change.
- u24/u25/u6u gaplogs ABSENT (ENOENT, no-show).
  DECISIONS.md ends at M25 (no M26+ merge).

## Counts

- Closed this refresh10: 6 (fullbattery-R5 leg FOLDED
  incl E2a-CLOSED + E1 -1839; COMP-R9 leg ran
  M25-CONFIRMED; M25 row-level census; u21
  compverify-grade PROVEN; E2a DOUBLE-CLOSED
  battery+corpus; CLAIMS-R3 integrated 40-PROVEN) +
  u23 PROGRESSED (compile+flips done, freeze+VERDICT
  owed) + u6t LANDED reads-only + R8 closures hold R9
  (179/124/175/36/8/283 row-identical, valid-shape
  frozen, C11 holds).
- New this refresh10: E2b-459 take-point row + E2c-120
  superset row + Adv-s313-4 pending-reprobe row +
  TOKREPEAT refinement (modes-only lead1solo) +
  R10-bundle rollover (FUZZDEC-R9 + fullbattery-R6 owed
  post-M25; u23 COMP-R10 queued; wrap-probe + M12
  carried) + u23 merge-pending upgrade + u6t
  reads-only upgrade + #53/#58 tension STANDS.
- Open: 19 (was 17, +E2c +Adv): 3 P1 (REV-e00-8 +
  ZA-mut-415 + Adv-s313-4-pending-reprobe); encoder
  docket 7 (E1 + E2b-459 + E2c-120 + E-B2-general +
  ENC-PARITY + u23 merge-pending + TOKREPEAT; E2a out,
  u21 out); 0 test-pins (ALL green, R9 re-confirmed);
  1 merge-pending (u23, VERDICT owed — counted in
  docket, not double); 1 rerun bundle (R10); models
  lump (+E2b-take/E2c-floor, C11 closed); batch-7.

## Ranking rationale (hunt TOP + Adv-reprobe; encoder re-measured; COMP-R9 done)

Decoder holds TOP, now with two live items: the
4th-mech hunt (REV-8 + ZA-415 persist R8 post-u6q;
exclusions cap+wrap+overlong silent, slack 2/417
closed; u6t LANDED but reads-only, zero code) plus
Adv-s313-4 (R5 adv 0->4 on M22 DUT; M23 u6r likely
closes but re-probe decides — cheapest dec close).
#53/#58 forged-vector stays merge-proof-only (COMP-R9
also no wrap rerun — tension STANDS, now covering #58
too). Encoder second and re-measured bigger: R5 gives
fresh M22 numbers (E1 18189 + E2b 459 + E2c 120, all
decode-clean) but DUT predates u21/u22/u6q, so HEAD
is narrower by unknown; u23 merge-pending (88/88,
freeze+VERDICT owed) is the next narrowing; E-B2
seq/text (Huffman packer + scheduler) stays the
structural remainder. Proof bundle third (COMP-R9
done — cheapest closes now FUZZDEC-R9 4th-mech +
fullbattery-R6 post-M25 census + Adv spot re-probe,
then u23 COMP-R10, wrap-probe rerun, M12 re-probe,
R-R15 cell, R-116 battery). Models fourth (C11
closed; R-015 narrowed; C-NEW1 docketed; +E2b-take
arbitration/E2c-S5.3-floor/TOKREPEAT-refined, -LIT2
done). Perf/docs batch last.

## Reruns owed (verify lanes, not triage; CLAIMS-R3 order adopted)

1. FUZZDEC-R9 post-next-dec-merge (4th-mech flips? zero
   new rows? same pools + frozen pair + pinned oracle).
2. Fullbattery-R6 post-M25 (E1 drop incl u21 + E2b/E2c
   census + Adv-s313 M23-close confirm + E2a ceiling
   hold; R5 DUT=M22 staleness).
3. Adv-s313 spot re-probe on post-M23 binary (cheapest
   Adv close; standalone or folded into R6).
4. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector
   + #58 u6r legs beyond merge-proof).
5. u23 merge (after VERDICT) + COMP-R10 u23 census
   (SHAPE-R12B flips? byte-ident rate? non-first lit3
   leg? 0 other rows move?).
6. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
7. R-R15 discriminating cell (§G-2) + R-116 dual-fault
   battery (NO wrap-adjacent shapes until C-NEW1 ruled).
8. D-B7 positive boundary probe (audit #14) + Huffman-
   emit cell + oracle cross-decode (audit #28) + Q26
   collision cell + F §2 MTF vector + A2 quiet-rig
   rerun + Linux LSan/ASan (all still owed).
9. TOKREPEAT close (#62: all-equal->REPEAT mode arm,
   enc lane; lead1solo modes-only case included).
10. Spec: C-NEW1 docket (COMP-R6 7-probe vectors +
    M5/M6/M7 controls as CR battery) + D-G1..D-G4
    coordinator application to SPECFINAL-v2.

## Staleness traps avoided

- DIVERGENCE-R5 DUT = M22 (dc32d2bb), NOT M25: u22/u6q/
  u21 bytes are UNTESTED on the battery axis. E2a
  0-cell close is a u20-only verdict; u21 SHAPE-R12
  conversions + u22 slivers unmeasured there. E1 18189
  is an M22 ceiling, not HEAD state. No battery claim
  may cite R5 counts as M25 state.
- Adv-4 is pending-reprobe, NEITHER open-on-HEAD NOR
  closed: report suspects u6p saturate; M23 u6r FAIL
  landed after DUT. Likely closed, NOT proven. The
  re-probe (item 3) decides. Do not cite either way.
- COMP-VERIFY-R9 DUT = M25: u21 proven on frozen M25
  bytes. R9 does NOT cover u23 (unmerged) or any dec
  change (none since M24; e00/ZA re-frozen row-ident).
- CLAIMS-R3 u23/COMP-R9 notes SUPERSEDED here: R3 read
  u23 at hunk4-only (now compile+flips done) and
  COMP-R9 as already-ran (now folded into triage —
  R3's "refresh10 bump" need is THIS file).
- E2b count is 459 (R5 M22), NOT 1 (R4 M16): the E2b-1
  row is UPDATED, not closed. Same shape class
  (take-point packing), 458 SHAPE-R siblings added.
- E2c is NEW (120 cells), not a recount: port-COMP-
  where-oracle-RAW superset class, first measured R5.
- TOKREPEAT refined form: 12/21 lead1 = 9 cells
  1B-shorter + 3 lead1solo modes-only (R9 §2). Cite
  the refined split, not "12/21 1B-shorter".
- #53/#58 forged-vector tension STANDS, not resolved:
  COMP-R9 covers 179+E2a+shaper+shapesuf+sliver8+e00za+
  shaper12 only — wrap probes NOT rerun (same as R7
  §5 / R8). Triage credits ONLY the M23 T6 7/7 as
  merge-proof; compverify-grade 7/7 + oracle cross-legs
  still owed (item 4). No upgrade to PROVEN.
- Unit totals: M25 691+0=691 re-confirmed R9 exact
  (same binary state, no hidden swap). First all-green
  gate stands (M25 + R9 double-confirmed).
- Smoke 1232 PASS across M22/M23/M24/M25: valid-shape
  no-op for all four merges on the smoke corpus (not a
  substitute for R10 row-level verdicts).

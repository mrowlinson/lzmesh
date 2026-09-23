# PROMOTE-CHECKLIST.md — gates for portrepo publish

Date: 2026-09-17. All gates RED unless marked. Promote rule: every gate
GREEN, or an explicit coordinator waiver recorded here with the S5.9
non-parity label updated to match. (If the encoder ships non-identical,
S5.9 MUST label it; byte-identity claims need every byte-gate GREEN.)
Ships to portrepo root at publish; until then lives with DERIVATION.md.
Re-graded 2026-09-17 round10 on M28 + M29 + COMP-R13 +
COMP-R12-second-hand + BAT-R5-carried + triage refresh12 +
CLAIMS-R3-held + VERDICT-DRAFT refresh10 + u27-headers
(see DERIVATION.md round10 + REFRESH9-NOTES.md; prior round:
REFRESH8-NOTES.md).
R7/COMP-R8/COMP-R12/u6t/u6u/u25/u28-gaplogs cited second-hand
via triage12/verdict10/M28-text/M29-text (out of lane);
COMP-R13 re-read direct; u27 headers-only (hunks1-3, hunk4
owed); no FUZZDEC-R9 / fullbattery-R6 / PERFMUST-R4 /
COMP-R14 in lane (all owed). Triage11 "M28-absent" + "u25
merge-pending" + verdict10 "M28 owed / R12 owed" notes
SUPERSEDED here (M28 REFUSED u25 111/9 + T5b-32B pin +
revert 810/0 GREEN; u28 M29-merged + R13-proven 21-cell 3
flips + pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 + bandext
40 + keptlegs 64/64 E2b-CLOSED; u27 wiring hunks1-3 hunk4
owed; u6v ABSENT hunt lane-less third round; m22 FIXED, m27
F5 3-pin NEW).

## Build + unit gates

- [x] G1 `make all` zero warnings (-O2 -std=c11 -Wall -Wextra). GREEN per
  MERGE-M29 2026-09-17 (re-greened every round M9-M29 incl
  M28-refused revert; M29 u27 racer excluded per M26 precedent,
  final 3826 lines verbatim). Re-green after any src/ change.
- [ ] G2 `make unit` exit 0 at baseline. RED (stays RED on pins, via
  GREEN intermediate): 807 PASS / 3 FAIL direct over 27 binaries
  per MERGE-M29 (all 3 = m27-e2c-veto F5-E2bE1 n39 pins flipped
  BY DESIGN by the u28 fix; pins assert M27-true 45/RAW or
  35/COMP vs 32B-COMP fix — M29 T5 + COMP-R13 §2 prove oracle
  emits byte-identical 32B COMP on those cells; test-lane-owned,
  outside merge write-allow; `make unit` exits 2 aborting at
  m27-e2c-veto under set -e).
  COMP-R13 re-verifies 807/3 EXACT on frozen M29 (only red = the
  3 by-design pins, 26/27 bins identical). M28 intermediate 810/0
  GREEN (m22 42/0 FIXED + m27-e2c-veto 21/0 + m27-tokrepeat 25/0
  landed mid-round — independent corroboration of restored veto)
  = R12 second-hand EXACT. Test-lane ask: repin F5 to 32/COMP
  (+ M28-T4 n39-shape pins now pin-able against 32B behavior,
  must land before next re-merge). Path: M25 691/0 GREEN ->
  M26 721/3 -> R10 761/3 -> M27 760/4 -> R11 760/4 -> M28
  810/0 GREEN -> R12-second-hand 810/0 -> M29 807/3 (m22 FIXED,
  NEW 3 F5 pins BY DESIGN) -> R13 807/3. Prior GREEN 691/0 at
  M25, 810/0 at M28, 474/0 at M21. XFAIL sets must shrink, never
  grow, without a recorded reason.
- [x] G3 `make selftest` OK. GREEN per MERGE-M29 (green every round).

## Battery gates (publish blockers)

- [x] G4 Smoke clean on every merge: zero CRASH/TIMEOUT/NONDET/DEC_DIFF/
  CROSS_FAIL/ROUNDTRIP_FAIL. GREEN: PASS 1232 cells 0 fail, empty
  buckets, M10/M11/M13-M29 corpus-identical (M28-refused revert +
  M29 re-gated PASS). Corpus-pin follow-up lives under G5/G6
  (smoke corpus lacks periodic non-run flippers — SHAPE-P/SUF
  proven by oracle probes + COMP-R6/R7/R9/R10, not smoke — + 62881
  cells — M12 proven by merge legs + COMP-R6/R7/R9/R10/R11/R13,
  not smoke — + k-run/E2a-split/sliver/R12B/TOKREPEAT/E2c/E2b-term
  cells — SHAPE-R/R12/R12B/E2a/TOKREPEAT/E2c/E2b proven by merge
  legs + COMP-R7/R8/R9/R10/R11/R13, not smoke — + E1/E2b/E2c
  textures — quantified by BAT-R4/R5).
- [ ] G5 FULL battery PASS on TWO Apple builds (host27 + second build
  per two-build rule). RED: TWO battery files exist: BAT-R4 (M16 DUT,
  FAIL ENC 20607 ONLY) + BAT-R5 (M22 DUT dc32d2bb, 59752/59752 cells,
  skipped 0, valid campaign, cache-audited 112/112 + 18768/18768 +
  per-cell sha) verdict FAIL on ENC_DIFF 18768 ONLY (E1 18189 + E2b
  459 + E2c 120 + E2a 0) — decode buckets ALL 0 + adv 4 (s313-maxlen
  REGRESSION pending-reprobe; M22 DUT predates M23 u6r fix). Still
  RED: not PASS, single builds each, R5 DUT triply staler for
  u21/u22/u23/u24/u26/u28 (R12/R12B conversions + slivers +
  TOKREPEAT + E2c veto + E2b-term unmeasured on battery; E2a 0 is a
  u20-only verdict; R5 counts are M22 ceilings not HEAD state;
  baseline must re-freeze per R13: E2b/bandext ident counts moved).
  Fullbattery-R6 post-M29 owed (E1 drop incl u21/u23 + E2b-459
  resolved count + E2c-120 ident count + E1 growth from g2b moves
  (F5 moves now identities) + s313 confirm + E2a ceiling hold).
  No publish without PASS x2.
- [ ] G6 Killer vectors byte-exact (P-H3): S3.13 27B run, min2-ACCEPT,
  fresh-22, E00-flip, D==fo, tail D9/D13, W2Xb, W2b, K28e/f, wrap pair,
  pads F1/F2/F4+F3, C14-vs-C16 prefixes. RED PARTIAL, decode-green++++++:
  COMP-R13 179 ROW-IDENTICAL + 20/24 row-identical 4 improved 0
  regress + E2b 21-cell 3 flips + 32B pin 11/11 x3 + sweep 5/5 +
  R-sweeps 13/14 + E2c 3 + bandext 40 -> kept 64/64 + keptlegs
  64/64 + COMP-R12 second-hand 24/24 row-identical + revert
  21/0-flip + OPIN 11/11 GENERALIZES (M27 CONFIRMED again) +
  COMP-R10 179/40/124/175/36/sliver-8/283/EXP/M12 ALL row-identical
  zero drift 16/16 + SHAPE-R12B 21/21 COMP legs-exact ident 18/21 +
  LIT3 15/15 VERIFIED + LEAD11 6/6 ident + SHAPE-R12 21/21 +
  LIT2 6/6 + e2a 34 ceiling + sliver-8 8/8 + e00/ZA 37/37 +
  246/246 (R8 legs second-hand) + run/Huffman/periodic/LONG/SUF/
  SHAPE-R/R12/R12B/E2a-sched/E2a-sliver/E2b-term probes green +
  R5/R6/R7-second-hand/R8 2240/2240 valid agree + BAT-R4 59752
  decode-0 + adv 180/180 (min2-ACCEPT CLOSED 27B->16MiB +
  fresh-22 CLOSED + S4.6 flips) + BAT-R5 59752 decode-0 (decode
  holds R4->R5; adv-4 s313-maxlen pending-reprobe, u6u
  discriminator second-hand supports M23-close, re-probe decides,
  u6v ABSENT third round);
  M12 split-schedule ident CLOSED (COMP-R7/R8/R9/R10/R11/R12-
  second-hand/R13 + M22 T6, m12proof identical); COMP-R11
  TOKREPEAT 21/21 ident + E-long generalization + E2c 173/173
  VETOEXACT + bandext 82 mapped + 179 ROW-IDENTICAL + 16/18 files
  row-identical; u6r match-FAIL LANDED (M23 T6 7/7) but row-level
  owed (COMP-R7/R8/R9/R10/R11/R12/R13 did NOT rerun wrap —
  tension STANDS #53/#58 third round, credit M23 T6 only; R7 #53
  fuzz leg CLOSED second-hand); u6q P1-mech LANDED (M24 5/5; R8 2
  ZA slack closes PROVEN); u6t FINAL-negative + SQ-u6t-1/2 +
  u6u discriminator second-hand (spec-side, hunt lane-less third
  round, u6v ABSENT); M28/M29 no-dec-merge (R12 second-hand 24/24
  + R13 e00/ZA 283 row-identical, decode frozen);
  PERFMUST-R3 (b) 288/288 now M21-DUT stalest-7. Open:
  pads/wrap-pair/K28/C14-vs-C16 unproven + ZA-415 + REV-e00-8
  (R8-carried P1 lane-less third round, cap+wrap+overlong excluded,
  non-slack, spec answers + FUZZDEC-R9 owed) + Adv-s313 re-probe +
  match-FAIL row-level + C-NEW1 carve-out + new-schedule re-probe +
  n39-shape pins.

## Code-completeness gates (AUDIT ids)

- [x] G7 Decoder COMP path lands: D-B1 (fetch/index/Huffman), D-B2
  (len codec), D-B3 (suffix pass), D-B4 (C8-C12 gates), D-B5
  (first-byte pre-emit). GREEN: all five landed (D-B4/D-B5/D-B2 +
  RAW/REPEAT fetch M9; D-B3 M11; Huffman M13), D-B4+D-B5 rode with D-B1
  as required. Strengthened round6: M23 u6r match-FAIL merged (D-B2
  region, wrapped||mc+2-overflow FAIL arm, T6 7/7 ALL-PASS, 2
  BY-DESIGN pin flips) + u6p lit-FAIL (M21) + u6k EXP/REV (M17),
  u6m NO-OP decoder-correct, u6q reads-only no-show,
  COMP-R7 port-dec-oracle 175/175 + HEAD-vs-freeze 179 ident, R6
  valid-DIFF 0, BAT-R4 decode-0. Strengthened round7: M24 u6q P1-mech
  merged (fetch slack-ACCEPT + overlong FAIL, 2 surgical hunks, 1
  port-newer comment residual, T6 5/5 ALL-PASS + discriminator) +
  R8 2 ZA slack closes PROVEN + COMP-R8 spots second-hand 37/37 +
  246/246 + COMP-R9 e00/ZA 283 row-identical + R8 valid-DIFF 0 +
  m24-u6q-dec 19/0 green. Held round8: M26 no-dec-merge (u6t/u6u
  Final zero-code; u24 enc-side nonfinal excluded) + COMP-R10
  e00/ZA 283 row-identical (decode frozen) + BAT-R5 59752
  decode-0. Held round9: M27 no-dec-merge (u6t/u6u Final zero-code; u25
  reads-only) + COMP-R11 e00/ZA 283 row-identical (decode frozen).
  Held round10: M28/M29 no-dec-merge (u6t/u6u Final zero-code,
  u6v ABSENT ENOENT, u27 enc-side wiring excluded at M29) +
  COMP-R12 second-hand 24/24 + COMP-R13 e00/ZA 283 row-identical
  (decode frozen). MTF correctness is G13's, T-cap
  G15's, cap-path + match-FAIL row-level + P1-mech flips + s313 +
  spec answers G16's — landing only.
- [ ] G8 Encoder COMP path lands: E-B2 (want_comp wiring, budgets,
  scheduler, TIER-1 on R-100 pairs). RED PARTIAL: runs live (u9/u11
  L1/L5/L9 + u10 L0; U7-LIT0 VERIFIED) + SHAPE-P periodic live (u12
  merged M16; COMP-R3 51/51 ident) + SHAPE-P-LONG live (u15 merged
  M18: G4-relaxed long ml>38 where u12==0 via u12_emit; 210-sweep
  45 RAW->COMP zero reverse; COMP-R4/R5/R6 8/8 self-exact + oracle-accepts) + M12 roundtrip CLOSED
  (u17 OptA later extra=ds-3 merged M19: 3-leg POSITIVE, unit L0cap
  XFAIL->PASS, COMP-R5/R6 independent; audit #39/#48 resolved) +
  SHAPE-P-SUF live (u18 merged M21: p9..32 + suffix lanes via
  u12_emit/u18_emit seam; M21 72/72 COMP self+accepts 71/72 ident;
  COMP-R6 144/144 self+accepts 143/144 ident 2 fams, COMP-R7
  row-identical) + SHAPE-R live+PROVEN-ident (u19 merged M22: k-run
  rep-chain k>=2 r>=3 L1/5/9 fires-last; M22 T5 52/52; COMP-R7 42/42
  COMP ident 2 fams 7 patterns 3 sels, lane-pin EXACT; E1 k-run class
  CLOSED; CLM-R2 #56) + E2a-sched live+SPLIT-POSITIVE (u20 merged M22:
  sched [16385,32768,r2] + TEST2/TAIL13; o53 EXACT + o79 IDENT
  62880/62881/65535 U20-B1 CONFIRMED; COMP-R7 29/36 ident; CLM-R2 #57)
  + M12 split-schedule ident CLOSED (79B 3-blk, B1 exact) +
  E2a-remainder CLOSED-MERGED+PROVEN (u22 merged M24: TEST2-only +
  RAW tiny-tail; M24 proof 9/9; COMP-R8 second-hand 29->34 ceiling
  HIT + sliver-8 8/8 incl 3 out-of-corpus + 7-vs-8 reconciled 5+2/5+3;
  COMP-R9/R10 reruns row-identical + BAT-R5 battery 234->0 =
  E2a DOUBLE-CLOSED) + SHAPE-R12 live+PROVEN (u21 merged
  M25: lead-r0-{1,2} + interior singletons L1/5/9, disjoint from u19;
  M25 T5 21/21 sizes lane-EXACT self+oracle-accepts+p_dec_o, ident
  9/21; U21-LIT2 CONFIRMED 6/6 accepts + 6/6 ident M25-T6 + COMP-R9
  independent; COMP-R9 40 cells legs-exact + vetoes 6/6 + extras 6/6;
  U19-R12 PARTIAL-CLOSED) + SHAPE-R12B live+PROVEN (u23 merged M26:
  G==2-gap interior [r2]/[r1,r1] via non-first lit3+extra0 +
  adjacent lead shorts L1/5/9, disjoint u19/u21, 8 surgical edits,
  u24-nonfinal excluded; M26 T5 21/21 sizes lane-EXACT
  self+accepts+p_dec_o, ident 18/21; LIT3 VERIFIED 15/15 accepts
  12/15 ident M26-T5 + COMP-R10 independent; LEAD11 6/6 ident (3
  veto pins oracle-REFUTED); COMP-R10 45 cells legs-exact + vetoes
  7/7 + extras 6/6 + freeze 4/4; U21-R12B adjacent-shorts CLOSED,
  interior/trailing split to U23-R12C/D; g2b reverse S5.9.a) +
  TOKREPEAT-U21 live+PROVEN (u24 merged M27: all-equal->REPEAT
  incl tc==1; M27 T5a 21/21 ident was 9/21, flips 12/12 EXACT,
  frozen 9/9, modes 0x48/0x08; COMP-R11 21/21 ident + pins 21/21
  + modes 12/12 + legs 21/21 + E-long generalization ident 25B
  + zero non-ident COMP cells; #62 -> compverify-closed direct) +
  E2c-veto live+PROVEN (u26 merged M27: r_last<10 fail-safe RAW;
  M27 T5b 18/18 pins at oracle sizes, ident 15/18, F5 x3 E2b->E1
  move; COMP-R11 witnesses 21/21 + sweep 173/173 ident+legs
  VETOEXACT + bandext 82 mapped + knife-edge 9/10 on 2248 cells
  0 violations; G8-superset-8x4 now veto-gated; battery 120-cell
  count owed R6; veto-removal re-proof DONE M29/R13: M29 T5-D E2c
  coherence x3 + R13 sweep 2132 UNTOUCHED VETOEXACT 173/173 + kept
  64/64 + keptlegs 64/64, veto fully live) + E2b-TERM
  CLOSED-MERGED+PROVEN (u25 REFUTED at M28: T5 111/9 n39 COMP35
  SELF+ORACLE-refused + NONIDENT vs oracle 32B, U25-OVH/LENORD
  REFUTED S5.9.a, T5b 32B pin full hex, REVERTED 3407/127544
  M27-green, 35B-ban; u28 merged M29: lit zero-overhang + tok-C0
  + len-R-3, 5 hunks, u27 racer excluded, M29 T5 145/145 pin-ident
  + n39-layout + sweep + E2c + freeze; COMP-R13 21-cell EXACTLY 3
  flips + 32B pin 11/11 x3 full-hex ident all sels + SWEEP 5/5 +
  RSWEEP 6/7 + R2 7/7 term R-3 generalizes + E2c 3 + bandext 40 ->
  kept 64/64 + keptlegs 64/64 + 179 ROW-IDENTICAL + 20/24
  row-identical 4 improved 0 regress; E2b-459 resolved, E2b->E1-moves
  now identities) + u27 SHAPE-R12CD wiring IN-PROGRESS headers-only
  (R12C interior G>=3 + R12D lead L>=3 one mechanism lit esc3 +
  255-chain rest; hunks1-3 landed, hunk4 OWED, compile pending,
  VERDICT owed, unmerged; U27-REM9 native; disjoint feat >=1 wide
  gap; terminator untouched u28-owned).
  Remainder: E1-remainder (large-k Huffman + general/mixed/text +
  U23-R12C/D now u27-wiring + trailing shorts + g2b-reverse + E1
  growth from g2b only) + E2b-HUF (U25-HUF litc>10 RSWEEP-R9 + 3
  ODDFLIP + j==0 blocked-first) + U10-CNT n>65535 (2 cells
  by-design) + seq/text general (scheduler + R-100 fo + R-002 F5
  + Huffman lane/bit packer; COMP-R4..R13 residual ex-new-corpora
  unchanged since R1; BAT-R5 M22 triply stale, baseline must
  re-freeze, fullbattery-R6 re-census owed post-M29) +
  U15-G4LONG 1-2B + p31e01 take-point + U18-PMAX/PADHI +
  U23-TOKREPEAT-watch style deltas + n39-shape pins (test-lane,
  now pin-able 32B).
- [x] G9 Cheap fixes land: E-B3 token mask &3 (1 line), E-B7 C3 gate
  (1 line), E-B5 no-claim note, E-B4 clamp disposition (fix or
  recorded deviation + per-cell gate). GREEN: E-B3 CLOSED
  (re-verified R2/xAP/COMP-R7/R8-second-hand/R9/R10/R11/R12-
  second-hand/R13/PERF-R3/M25-unit 691/0/M26-unit 761/3/M27-unit
  760/4/M28-unit 810/0/M29-unit 807/3, zero regress; C3
  grep-at-merge still advised),
  E-B7 CLOSED (boundary proof owed, audit #35), E-B4 CLOSED (u14 hunk
  intact M16/M18/M21/M22/M24/M25/M26/M27/M28/M29 — M29 u28-region
  only; Apple-proof owed, C6), E-B5 DOC-CLOSED interim (Q36 +
  U15-G4LONG/U18/U19/U23-TOKREPEAT-watch/U25-HUF-j==0/U27-REM9/g2b
  orders carried as minor; TAIL13-sliver CLOSED via u22;
  U21-TOKREPEAT CLOSED via u24; E2b-TERM CLOSED via u28;
  U25-OVH/LENORD REFUTED; E2b->E1-moves now identities OUT).
- [x] G10 API-shape ruling O3/O4 applied (MERGE-M1 conflict: dual
  full+bare vs full-form-only) with port_cli + tests + header moved
  together and unit/smoke re-greened. GREEN per M14: R-E-B1 SPEC-WINS
  ruled full-only (PROVEN), M1 dual-accept reverted, lzmesh.h flipped
  (D5 superseded, O4 resolved), port_cli mask removed (full-int match
  + INT_MAX guard), unit re-pinned + 11 invalid-level asserts (127/0/4),
  smoke PASS. CLI probe: full-form exit 0, bare/wide/neg exit 10.
  Holds through M15-M29 (M20 CLI-cap keeps full-form boundary;
  PERFMUST-R3 full-form selectors confirm.

## Spec-model gates

- [ ] G11 R-002 F5 finder-skip model predicts byte-exact, or encoder
  ships S5.9-labeled non-identical with NO byte-identity claim on
  skip-affected cells. RED (MAJOR, blocks ident encoder; u12/u15/u18/u19/u21/u23 assume F5 none — gap carried + inherited post-merge; u22 split-only + u24 tok-only + u26 veto-only + u28 term-only, no finder assumption; u27 inherits F5-none per plan headers-only).
- [ ] G12 Q26 h1/h2 collision cell run (flip to h2 on mismatch); no
  winner asserted until then. RED (OPEN-guess; u12 per-table slot check + dual-hb exact but
  oracle-unproven, U12-HB gap inherited by u15/u18/u19/u21/u23/u24/u26/u28 post-merge; collision cell
  unrun; U15-G4LONG order Q36 + U18-PMAX/PADHI/HUF + p31e01 + U19-REP1/
  L9S/R12 + U23-TOKREPEAT-watch + U23-R12C/D-u27-wiring (hunks1-3,
  hunk4 owed, headers-only) + U27-REM9-native + u27-disjointness +
  g2b-reverse-take + E2b-HUF (U25-HUF litc>10 + j==0; U25-OVH/LENORD
  REFUTED-CLOSED M28) + E2c-live (floor CLOSED + veto-removal re-proof
  DONE M29/R13, count owed) + rem<9-analogs sub-gaps; U21-R12B-adjacent
  CLOSED via u23, TAIL13-sliver order CLOSED via u22, TOKREPEAT-U21
  CLOSED via u24, G8-superset-8x4 veto-gated via u26, E2b-TERM CLOSED
  via u28, E2b->E1-moves now identities per R13,
  U21-LIT2 CONFIRMED + U23-LIT3 VERIFIED out).
- [x] G13 E-B8 recents dedup-vs-shift spec-query answered; lanes
  reconciled. GREEN: R-E-B8 DEDUP fix LANDED (u6i) +
  MERGED (M15) + PROVEN (R3 61/61 valid->equal + 615/615 mut gone,
  DIFF61 5/5, zero new classes; M15 V1/V2 forges byte-exact,
  re-verified M16-M29; N35 pins hold COMP-R4/R5/R6/R7/R8-second-hand/
  R9/R10/R11/R12-second-hand/R13 verbatim, rep-bearing shapes PASS;
  mtf suite green at M29 (26/27, only F5 pins red). Live bug GONE. Minor carried:
  new-dist == existing slot (gate per-cell).
- [ ] G14 R-130 XBLD5 breadth replays all single-host27 clauses. RED.
- [x] G15 D-B7 T62912 quantity pinned by vector before ceiling enforced.
  GREEN: R-D-B7 T-PIN spec (T=tok_count, sum
  2576+32+round32, T62912→65520 ACCEPT / T62913→65552 REJECT, SIGNED
  b.gt ±16; F-ADJUD §3, draft D2; C-ADJ1 erratum resolved) + u6j
  scratch_ok IMPL merged M15 (general rule Σ(0-if-0-else-round32)+
  2576≤65536, tables-LAST; T-pair + R-pair 62880/62881 math exact;
  small-count no-regress; multiblock >64K preserved; zero observable
  decode change over R3 109760 pairs). Final-binary T/R re-proof rides G5/G6 battery (M12 split-schedule ident
  CLOSED M22/COMP-R7 (holds M24/M25/M26/M27/M28/M29,
  COMP-R9/R10/R11/R12-second-hand/R13 m12proof identical);
  C-NEW2 WATCH: 62880 tension MOOT at 62879/80, new-schedule re-probe
  rides G6). Pal ceiling FORBIDDEN (absent). Positive boundary probe
  still owed (audit #14).

## Fuzz gate

- [ ] G16 Port fuzz clean: bit-flip + truncation + edge sweep over the
  PORT build (not the Apple oracle), zero crash/timeout/hang, rejects
  fail closed (ret 0), no DEC_DIFF vs oracle on accepts. RED (narrow: R5+R6+R7-second-hand+R8 legs done + R10/R11/R13 0-crash + R12-second-hand 0-crash + BAT-R5 decode-0, u6r+u6q LANDED, hunt lane-less third round (u6v ABSENT), u6t-queries + u6u-discriminator second-hand, M28/M29 no-dec-merge, spec answers + s313-reprobe + R9 + row-level + n39-pins owed):
  FUZZDEC-R5 second-hand on M20 (TRUNC 2698->0, REV 1976->8, ZA 417
  set-identical, added 0) + FUZZDEC-R6 on M21 binary: 107520 execs,
  valid-DIFF 0, mut residual ZA-417 + REV-e00-8 set-identical
  R4->R5->R6 (wrap hypothesis FALSIFIED, non-wrap non-cap), 0
  crash/timeout/nondet, repros R6R1==R5R1 R6R2==R5R2 bytes +
  FUZZDEC-R7 second-hand on M23 (425->425 identical set, wrap family
  FULLY excluded M21+M23, #53 fuzz leg 0 flips as predicted) +
  FUZZDEC-R8 on M24 binary: 107520 execs, 425->423 (2 ZA slack closes
  byte-exact both-ok — slack arm PROVEN narrowly 2/417; REV-8
  overlong-FALSIFIED, exclusion chain cap+wrap+overlong ALL silent;
  overlong arm SILENT 0 flips either way), valid-DIFF 0, added 0,
  0 crash/timeout/nondet, repros R8R1==R7R1 R8R2==R7R2 bytes. u6r
  match-FAIL LANDED M23 (T6 7/7 ALL-PASS incl P2/P4 refuse + P2b/P6
  accept-pins; CLM-R3 #53 fix-landed, #58 LANE-ONLY); u6q P1-mech
  LANDED M24 (T6 5/5 + reverted-copy discriminator; SPLIT-verdict
  per R8; CLM-R3 #59 PROVEN + #60 CONTRA[open]); u6t FINAL-negative
  + SQ-u6t-1/2 + u6u discriminator second-hand via verdict10/M28/M29/
  triage12 (zero code; s313 supports M23-close, re-probe decides; hunt
  lane-less third round, u6v ABSENT ENOENT);
  COMP-R7/R8/R9/R10/R11/R12/R13 did NOT rerun wrap (dec-owned; tension
  STANDS #53/#58 third round, credit M23 T6 only) but HEAD-vs-freeze
  179 ident + COMP-R10 zero drift 16/16 + COMP-R11 16/18 row-identical
  + COMP-R12 second-hand 24/24 + COMP-R13 20/24 row-identical certify
  zero valid-shape effect.
  PORT-DEC matrix green (COMP-R13 175/175 + shapesuf row-identical
  + shaper 42/42 + shaper12 21/21 + shaper12b 21/21 + tokrepeat
  21/21 + e2c 173/173 + e2b 21/21 + R2 7/7 + keptlegs 64/64 + e2a
  34 ceiling + LIT2 6/6 + LIT3 15/15 + e00/ZA 283 + BAT-R5 59752
  decode-0). Open: spec answers SQ-u6t-1/2 + Adv-s313 re-probe
  (post-M23, standalone or R6) + COMP wrap-rerun (decode round) +
  FUZZDEC-R9 post-next-dec-merge (spec-answer flips? zero new rows?
  stable seeds, oracle pinned; no dec merge M26/M27/M28/M29, u6v ABSENT)
  + C-NEW1 carve-out docket + A2* quiet-rig rerun + decP
  trailing-garbage triage (spec-strict vs Apple-lenient) +
  new-schedule re-probe. APP-G regression gate
  R4R1/R4R2/R4R3 pinned for cap-path edits. (CR-125..127
  FUZZ 5200/0 + flips/truncs characterize APPLE behavior — required
  reading for the fuzz oracle, not port evidence. Port must reproduce:
  flips → 0-or-silent-corrupt, never crash; truncs → 0 except raw L-1
  exact-cap rule.)

## Perf gates (App B MUSTs)

- [ ] G17 Bench scope settled (O5) + port numbers published for
  PM-D1..D13. RED: PERFMUST-R3 now STALEST-7 by M29 (M21 DUT, 7 merges
  behind, R2 STALE retired round5): (a) 90/288 unchanged 0/288 bytes
  (PB gate proof — u19/u20/u22/u21/u23/u24/u26/u28 effect unmeasured,
  R4 decides),
  (b)/(c) 288/288, xAP 288/288, A1 PASS, A2 PASS 0 skewed, A5 WARN
  62/576 (+13), level-blind 66/72; extra 37 parity 16/37 xAP 35/37
  xPA 37/37 (M12-window cells superseded by u20/u22 schedule —
  sliver splits now byte-identical per COMP-R8 second-hand/R10/R11).
  O5 still open, PM-D1..D13 still STATIC (no gate numbers):
  table-index + batched refill implemented-unmeasured, dual-path copy
  D-B10 held (perf-only), PM-D6 bytewise-fill persists (zeros-dec flat
  worst 0.008->0.021), zeros-enc 0.49 systematic (may grow w/
  u19/u20/u22/u21/u23/u24/u26/u28 shape analysis — lane-owned watch),
  raw dec 15-30% (one 0.297 tail), raw-enc VACUOUS pre-parity.
  PERF-R4 owed post-u19/u20/u6r/u22/u6q/u21/u23/u24/u26/u28.
  Minimum bar
  unchanged: table-index decode, batched refill, dual-path copy (wide
  d≥len; d==1 MAY memset), raw=memcpy, REPEAT=fill, token loop ≤6ns,
  64-bit LSB window.
- [ ] G18 Harness asserts level-inversion normal (MUST NOT assert
  E09≤E05 bytes) + E09/E05 trat sanity vs ENCPERF2 bands. RED:
  A1 PASS x3 (R1+R2+R3 identical 1/55/16 +1B census) supports the
  MUST-NOT; ENCPERF2 bands committed; no harness asserts yet.

## Memory-safety gate

- [ ] G19 Re-audit after COMP lands. Current CLEAN covers shipped
  (RAW/fail-closed) paths; latent COMP paths are unaudited until
  exercised. Auditor re-runs bounds/overflow review on the merged tree.
  RED pending full re-audit (now incl
  u6i/u6j/u14/u12/u6l/u6k/u15/u16/u17/u18/u6p/u19/u20/u6r/u22/u6q/u21/
  u23/u24/u26/u28 + u6m no-op note + u6t/u6u no-code notes + u6v absent
  note + M20 CLI-cap + M23/M24 comment lines + M26 surgical + M27 racer
  revert+reapply + M28 u25-refused + revert + M29 u27-racer selective
  + u27 at merge). Interim:
  R4+R5+R6+R7-second-hand+R8 zero crash/timeout/nondet over
  ~238k+239k+221k+221k+221k execs + BAT-R4/R5 59752 clean each +
  COMP-R10/R11/R13 0 crash/nondet + R12-second-hand 0 crash/nondet +
  M13 merge-side ASan (macOS, no LSan) zero reports; Linux LSan
  re-check for u6h malloc paths still owed.

## Legal + docs gates

- [ ] G20 License decided (O1) + LICENSE + NOTICE + per-file headers
  applied per LICENSE-CHOICE.md. RED (memo only, no decision).
- [ ] G21 Publish docs final review: README (skeleton-status line
  corrected post-merge), BUILD.md, API.md, TESTING.md, PERF.md filled,
  DERIVATION.md promoted to docs/, CLEANROOM-LOG.md current. RED:
  DERIVATION round10 refresh done (still in tmp/), README stale
  ("Zero codec code"), API/TESTING/PERF shells, DOCS re-pin batch grows
  (M28-refusal + T5b-32B-pin + 35B-ban + u25-REFUTED notes, M29 notes,
  COMP-R13 evidence + R12 second-hand filing, R5-battery carried
  triply-stale + baseline-re-freeze note + F5-moves-CLOSED/g2b notes,
  E2b-CLOSED + E2c-re-proof-DONE + u27-wiring + u28-gaps posture,
  hunt lane-less third-round + u6v-absent note, G2 807/3 F5-pins
  banner + m22 re-green + m27-e2c-veto + n39-pins notes,
  CLAIMS-R3-held grades + #62-closed-direct note, M27 notes,
  COMP-R11 evidence, M26 notes, COMP-R10 evidence, R5-battery census
  + E2b/E2c/s313 notes, SHAPE-R12B/LIT3/g2b posture, R12C/D notes,
  u6t-queries + u6u note, #53/#58-tension-STANDS note, M24/M25 notes,
  COMP-R9 evidence + R8 second-hand filing, SHAPE-R12/
  E2a-DOUBLE-CLOSED + ceiling-34/36 posture, u6q SPLIT-verdict +
  spec-answers notes, M22/M23 notes, COMP-R7 evidence, APPENDIX-G
  filing + D-G1..D-G4 coordinator-apply, SHAPE-R/E2a posture,
  match-FAIL-landed + row-level-owed + C-NEW1/C-NEW2 notes,
  L0-schedule-ident notes, CLM-R2/R3 grades, M21 notes,
  R5/R6/R7-second-hand/R8/COMP-R6/PERF-R3/BAT-R4/R5 evidence,
  SHAPE-P-SUF posture, TRUNC/REV-PROVEN banners, min2/fresh-22-closed
  notes, PB guidance, PROVEN-vs-MERGED labels, u6b comments, F4 count
  note, M1-M23 notes), MAILBOX lane-stale, E-B11 editorial (AM2-3
  draft) unratified.

## Waiver log

(None. Waivers go here with clause + reason + coordinator sign-off.)

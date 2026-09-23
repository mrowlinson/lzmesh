# REFRESH4-NOTES.md — derivation refresh round5 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M21 + R5/R6 +
COMP-R6 + PERF-R3 + BAT-R4 + u19 + PARITY-BRIDGE + re-grade gates.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M17-M20/R4 era)
  + REFRESH3-NOTES.md (prior refresh log, 9/21 GREEN)
- tmp/portrepo/DECISIONS.md (M21: enc-u18 SHAPE-P-SUF p9..32 + suffix
  lanes + dec-u6p D-B2 wrap-split; unit 474/0, smoke PASS; 72/72 COMP
  self+oracle-accepts, 71/72 ident p31/e01 take-point; boundaries
  lane-exact; u6o never landed; zero merge edits)
- tmp/fuzzdec/round6/FUZZDEC-R6.md (PASS-WITH-KNOWN-REMAINDER
  null-delta on M21: 107520 mutants + 2240 valid, 425 identical set
  REV8+ZA417, valid-DIFF 0, 0 crash/nondet; wrap hypothesis FALSIFIED
  for REV-8; repros R6R1==R5R1 R6R2==R5R2 bytes)
- tmp/compverify/round6/COMP-VERIFY-R6.md (M21: 179 zero-drift
  130/130 self 175/175 162 ident + shapesuf 175 cells 144/144 COMP
  self+accepts 143/144 ident + wrap 13 lit 2/2 agree-refuse PASS /
  match 0/7 DIVERGE port-accept/oracle-refuse / clamp 3/3 agree;
  match-FAIL owed; S4.4 wrap carve-out owed; 0 nondet/crash)
- tmp/perfmust/round3/PERFMUST-R3.md (post-M21: (a) 90/288 UNCHANGED
  0/288 port bytes + (b)/(c) 288/288 + xAP 288/288 + A1 PASS + A2 PASS
  0 skewed + A5 WARN 62/576 + level-blind 66/72; zeros-enc 0.49
  systematic NEW; zeros-dec flat worst 0.008->0.021; raw dec 15-30%;
  extra 37 parity 16/37 xAP 35/37 xPA 37/37; M12 window 62881..65535
  holds + reject window (62800,62880] + 62880 CLI-vs-inprocess tension)
- tmp/fullbattery/round4/DIVERGENCE-R4.md (M16 DUT: 59752 cells,
  ENC_DIFF 20607 ONLY E1 20372+E2a 234+E2b 1, decode buckets ALL 0,
  adv 180/180, min2-ACCEPT 27B->16MiB exact, fresh-22 byte-ident,
  COMP-match 9825/30432 + all RAW, cache-audited)
- tmp/triage/OPEN-FIXES.md (refresh5: 4 closed TRUNC/REV-1968/M20/R5-leg
  + C11 + 5 new E1/E2a/E2b/u6p/u18; 18 open 0 P0) + PARITY-BRIDGE.md
  (0/288 gate proof + gap map + u19/u20 S5-pinned steering, no new
  rules) + CLAIMS-AUDIT.md (26/18/7, CONTRA-open 2->0 per refresh4
  note; audit file itself predates R4-R6/M19-M21, process labels hold)
- tmp/triage/REFRESH6-NOTES.md ABSENT (no such file; triage6 = OPEN-FIXES
  refresh5 latest)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH4-NOTES.md (verdict refresh4:
  NO-GO/NO-GO, ~82% decoder ~98% encoder ~65%, 9/21 GREEN held; folds
  BAT-R4/R5/M19/M20/triage5; predates M21/R6/COMP-R6/PERF-R3)
- tmp/implenc/GAPLOG-u19.md headers ONLY through Task 5 (SHAPE-R k-run
  rep-chain k>=2 r>=3 L1/5/9 fires-last, TIER measure-then-gate,
  S5.9.a parse labels, hunks 1-4 flushed, compile PASS zero warnings,
  unmerged; u20 owns E2a split region)

Key sequencing notes:
- FUZZDEC-R5 NOT in lane (not opened; cited second-hand via triage
  refresh5 + verdict refresh4 only): M20 DUT, TRUNC 2698->0, REV
  1976->8 e00 carried, ZA 417 set-identical, added 0, 0 crash.
- FUZZDEC-R6 DUT = M21 dec+cli (27f9ed01): enc/u18 immaterial; family
  has no wrap-adjacent mutant (null-delta expected, not a u6p refute).
- COMP-R6 DUT = M21: 179-corpus holds no p9..32 cells, so u18 lift
  lives in additive shapesuf record by design (zero drift on 179 is
  the no-regress proof, not a SUF miss).
- COMP-R6 wrap SPLIT: lit-FAIL oracle-aligned (direction correct) but
  match-SATURATE diverges (pre-fix agreed); fuzzdec R6 cannot see it
  (no wrap mutant in family); match-FAIL must land before R7.
- BAT-R4 DUT = M16 (pre-u6k/cli-cap/u15/u16/u17/u18/u6p): E1/E2 counts
  are stale-high ceilings; fullbattery-R5 re-census owed.
- PERF-R3 DUT = M21 (current): (a) 0/288 byte moves + PB gate proof
  close the "why unchanged" question; 62880 tension flagged for
  enc/fuzz re-probe (CLI rc vs byte-exactness may differ).
- CLAIMS-AUDIT file predates M19-M21/R4-R6 (R4 files absent at audit);
  #39/#48 M12 CONTRA-open 2->0 resolution carried from refresh4 note;
  no new audit run in lane.

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round5 refresh line + M21/R5/R6/COMP-R6/PERF-R3/BAT-R4/PB/u19
  shorthand; base verdicts updated (triage refresh5 closes, M1-M21
  gates, VERDICT refresh4 ~82% predates M21/R6).
- Read notes: divergence leg now maps BAT-R4 (R2/base still absent).
- §A: S2.7 min2-ACCEPT CLOSED (BAT-R4 adv 27B->16MiB) + fresh-22 CLOSED
  (probe.log); S3.1 +COMP-R6 legs; S3.3 ZA 417 R5-holds + R6-null-delta
  + COMP-R6 match-DIVERGE (P2/P4 falsified, match-FAIL owed); S3.12
  +N35 R6 verbatim; S3.13 +SUF probes + PERF-R3 (b) current + BAT-R4
  adv/decode-0 + R5/R6 valid (pads/wrap/K28/C14-C16 open); S4.2 M12
  +COMP-R6 hold + PERF-R3 window 62881..65535 + 62880 tension (G6);
  S4.3 REV-1968 CLOSED-PROVEN, e00-8 chain byte-stable, wrap
  FALSIFIED, lit-FAIL CONFIRMED (R6 class unaffected); S4.4/S4.5
  TRUNC/REV-1024 CLOSED-PROVEN, cause rotates to u6p-match
  OPEN-DIVERGENT 0/7 + S4.4 carve-out (stay PARTIAL); S6.2 +R6 forged-
  vector note; S6.3 +wrap-refuse note (u32-wrap then C21, carve-out owed).
- §B: S5.1 +R5/R6/COMP-R6/PERF-R3 0 nondet; S5.2 ident 162 zero-drift +
  SUF 143/144, (a) 90/288 current 0/288 bytes + PB gate proof, residual
  restated (+E1/E2 + p31e01); S5.3 +SHAPE-P-SUF MERGED+oracle-accepts
  (144/144, p31e01 open) + E1/E2 quantified + u19 lane-side + seq/text
  still MISSING; S5.4 +E2a quantified + u20 owns; S5.5 +PB tok-RAW/HUF
  pin; S5.6 +u18 suffix live + PADHI open; S5.7 +PERF-R3 L0 sweep
  (window holds, 62880 tension, L0-periodic Huffman gap, L0 excluded
  by design); S5.8 F5-none + HB gaps inherit u18/u19 (+p31e01/U19
  codes); S5.9 +PB steering (periodic DONE, one-valid-parse); S6.6
  +U19-L9S; S7.3 +SUF live + PB gap-map remainder; MINORs re-verified
  M21/COMP-R6/R6/PERF-R3 + U18-PADHI/p31e01 watch.
- §C: smoke M21 PASS, unit 474/0 (freeze holds), COMP-R6 numbers, R5
  second-hand + R6 done + BAT-R4 done, R7/fullbattery-R5/COMP-touch/
  PERF-R4 pending, DUT staleness notes.
- §D: PERF-R3 measured current (R2 STALE retired): (a) 90/288 0/288
  bytes + PB proof, (b)/(c) 288/288, A1 x3, A2 0 skewed, A5 62/576,
  extra 37 cells; zeros-enc 0.49 systematic NEW, zeros-dec flat worst
  0.021, raw 15-30%, L0 throughput rows. §E: unchanged.
- §F: mapped +M21/PB rules; OPENs +U18/U19/U20/wrap-carve-out/62880/
  R-026; round4 carried, round5 closed-list (TRUNC/REV-1968/C11/SUF/
  min2/fresh-22/lit-FAIL/R5+R6/BAT-R4/PERF-R3 legs; match open);
  blockers 10 held (composition rotated: match-FAIL TOP, E1/E2
  quantified, P1 non-wrap, R6+ bundle, models, batch); chain holds
  (1 MISSING limb seq/text+E1/E2; S4.4/S4.5 carry match divergence).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 9/21 held, was 9/21):
- GREEN held: G1 (M21 zero-warn), G2 (474/0 M21, freeze holds),
  G3, G4 (smoke PASS 1232/0 M10-M21; corpus lacks SUF flippers +
  62881 cells + E1/E2 textures), G7 (strengthened: u6p merged,
  lit-aligned/match-owed, COMP-R6 175/175 + 144/144, R6 valid 0,
  BAT-R4 decode-0), G9 (E-B3 re-verified R6/COMP-R6/PERF-R3/M21,
  E-B7/E-B4 proofs owed, E-B5 interim + U18/U19), G10 (revert holds
  M15-M21, PERF-R3 full-form), G13 (MTF holds; N35 pins COMP-R6
  verbatim), G15 (D-B7 holds; boundary probe owed #14; 62880 rides G6).
- RED partial: G5 (first battery file EXISTS BAT-R4 FAIL-ENC-only on
  one stale M16 build — still RED, PASS x2 owed, fullbattery-R5 owed),
  G6 (decode-green+++: COMP-R6 zero-drift + 144/144 + R5/R6 valid +
  BAT-R4 59752 decode-0 + adv 180/180 incl min2/fresh-22 CLOSED; pads/
  wrap/K28/C14-C16 + ZA-417 + REV-e00-8 + match-FAIL + 62880 + COMP-touch
  open), G8 (runs + periodic + LONG + SUF live, M12 closed; E1/E2a/E2b
  quantified + seq/text + U15-1B + p31e01 + U18-PMAX/PADHI + G8-split +
  u19/u20 open), G16 (narrow: R5 TRUNC/REV-1968 PROVEN-closed + R6
  null-delta 425 identical; match-FAIL + R7 + reruns owed).
- RED: G11 (R-002; F5-none inherited by u18/u19), G12 (Q26; U12-HB +
  G4LONG-order + U18 + p31e01 + U19 codes unproven), G14 (R-130), G17
  (PERF-R3 CURRENT: (a) 90/288 0/288 bytes + PB proof, (b)/(c) 288/288,
  A1 x3, A2 0 skewed, A5 62/576; O5 open, PM STATIC, zeros-enc 0.49 NEW,
  zeros-dec 0.021, raw 15-30%, R4 owed), G18 (no asserts), G19 (full
  re-audit owed incl u18/u6p; R4+R5+R6 ~698k + BAT-R4 clean interim),
  G20 (memo only), G21 (round5 done in tmp/; README stale, shells, DOCS
  batch grows, E-B11 unratified).
Coverage delta: §A S2.7 min2/fresh-22 unproven->CLOSED, S3.3 ZA-mut
PENDING->P1-nonwrap (match-DIVERGE), S4.2 +M12-window/62880-tension,
S4.3 REV-1968-new->CLOSED + e00-8 P1 (wrap falsified) + lit-FAIL
CONFIRMED, S4.4/S4.5 TRUNC/REV-pending->CLOSED + cause rotates to
match-FAIL/S4.4-carve-out, S6.3 +wrap-refuse note; §B S5.2 (a)-STALE->
current 0/288 + PB proof, S5.3 +SUF (seq/text+E1/E2 MISSING limb),
S5.4 +E2a/u20, S5.5 +tok/HUF pin, S5.6 +suffix-live/PADHI, S5.7
L0-window + 62880 + L0-gaps, S5.8/S5.9 +u18/u19/PB; §C R5+R6+BAT-R4
legs done + COMP-R6 130/130 + 175/175 + 144/144; §D R2-STALE->R3
current (+zeros-enc 2x NEW); §F 10 open held (TRUNC/REV-1024 +
min2/fresh-22 out; match-FAIL + E1/E2-quantified + 62880 in).
Gate set unchanged (21); match-FAIL tracked under G16 (+S4.4/S4.5
PARTIAL + S6.3 note), R6+-bundle under G5/G6/G16/G17, SUF-ident under
G8/G12, 62880 under G6/G15/G16, S4.4-carve-out spec-side (no gate).
No new gates added. No commits. Wall kept (read_file on allowed
lanes only; R5 second-hand via triage5/verdict4, never opened;
GAPLOG-u19 headers only through Task 5; writes to the 3 allowed
files only).
Refresh COMPLETE.

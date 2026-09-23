# F1 wave logs WA–WD (pred=meas per cell; MOK=1 all; walk=True all)

## WA backext (C1; p=48 L0=12 D0=40; suffix-exact dists)
- F1-001 k0: pred EXT-0. meas TAKE start48 ml12 d40. MATCH.
- F1-002 k1: pred EXT-1. meas start47 ml13. MATCH.
- F1-003 k2: meas start46 ml14. MATCH. - F1-004 k3: start45 ml15. MATCH.
- F1-005 k4: start44 ml16. MATCH. - F1-006 k5: start43 ml17. MATCH.
- F1-007 k6: start42 ml18. MATCH. - F1-008 k7: start41 ml19. MATCH.
- F1-009 k8: pred CAP-7 (start41). meas start40 ml20 = EXT-8. MISMATCH — artifact:
  cap byte impossible (src idx -1, buffer edge); natural extension to src0.
  C1 OPEN pending WJ proper-cap k=8,9,10 (anchor deep).
- sizes 148→140 step -1/k. tc=2 (decision+run). run tok rep1 len95 (no terminator:
  covered-exactly → no len2; S5.3.a "if uncovered" confirmed behaviorally).
- C1 status: OPEN (8/9 + artifact).

## WB long-take (C2; M0 L=35..45 D0=130; M1 +1 rep1-dist60 L+6)
- F1-010..014 (35..39): pred LAZY+1. meas start171 ml=L+6 d60 nd=1. 5/5 MATCH.
- F1-015..020 (40..45): pred TAKE. meas start170 ml=L d130 nd=1. 6/6 MATCH.
- flip sharp 39→40. tc 4→5 (TAKE side emits M1-tail remnant rep2 len7 tok).
- side tok @111 d70 len L-1 (scaffold-align match; makes M1 rep1 not rep0 — noted,
  does not move step3 threshold question). M1 coded NEW (nd=1) despite 60∈recents
  → step6-path codes new (see WC-a note).
- C2 status: CLOSED. Threshold "longer than 39" exact.

## WC-a +1 (rep1-dist60 via step6?; L0=20 D0=100; Δ=+2..+6)
- F1-021 Δ2: pred TAKE. meas LAZY+1 ml22 d60 nd=1. MISMATCH (edge < +2).
- F1-022 Δ3: pred TAKE. meas LAZY+1 ml23. MISMATCH.
- F1-023 Δ4: pred LAZY+1. meas LAZY+1 ml24. MATCH.
- F1-024 Δ5, F1-025 Δ6: LAZY+1. MATCH.
- finding: +1 wins at Δ=+2 → +4 does NOT govern this path. Path = step6 (hash@+1,
  new-coded) since challenger is rep1 (side tok @111 d40 evicted 60→slot1; step5 =
  rep0-only misses it). M0 d100 confirmed. Need Δ=-1,0,+1 (WJ) to pin step6 edge;
  cost-model fit predicts Δ=0 LAZY / Δ=-1 TAKE (4x vs bitlen+5: verify).
- C5(+4)/C3(+5)/C4(4x): OPEN.

## WC-b +2 (rep1-dist60; L0=20; Δ=+6..+9)
- F1-026..029: pred TAKE,TAKE,LAZY+2,LAZY+2. meas ALL TAKE (start170 ml20 d100).
  028/029 MISMATCH. +2rep1 never wins to +9 → step7 rep0-only (rep0=side-dist40,
  short@+2) OR edge >+9. WJ +2rep0 clean sweep decides.
- TAKE-side tail tok rep len 8..11 grows w/ Δ (remnant). C6 OPEN.

## WC-c fresh-vs-rep (M0 rep1-dist60; step1 test)
- F1-030 Δ4: pred LAZY+1 (wrong pred — forgot S5.8.1). meas TAKE rep1. = step1 ✓.
- F1-031 Δ3: pred TAKE. meas TAKE rep1. MATCH.
- finding: rep current short-circuits lazy (S5.8 step1 CONFIRMED, 2/2).

## WC-d new-vs-new (M0 d100 vs M1 d130 Δ+4)
- F1-032: pred LAZY+1?. meas TAKE. BUT prelude dirty (dist30 doppelgangers @50/71
  from transitive S0-bytes via M0tail align; S0 lost). VERDICT VOID. Redo WJ clean
  (M0 dist150, global-clean verify).

## WD-a masked (L0=16 D0=100, Lc=24)
- F1-033 none: pred TAKE. meas TAKE d100. MATCH (control: M0 found alone ✓).
- F1-034 +1rep: pred LAZY+1. meas LAZY+1 ml24 d60 nd=1. MATCH (step6 path).
- F1-035 +1fresh: pred LAZY+1. meas TAKE. VOID (dist30 prelude confound, S0 lost).
- F1-036 +2rep: pred LAZY+2. meas TAKE. informative MISMATCH: +2rep1 ignored ✓ H1.
- F1-037 +1&+2rep: pred LAZY+1. meas LAZY+1 ml25. MATCH (+1 beats +2).
- F1-038 +1fresh&+2rep: pred LAZY+1. meas TAKE. VOID (same confound).
- F1-042 note: 034-vs-035 tok-dist compare MOOT (035 void).

## WD-b order (rep vs fresh @+1; messy prelude: 5 pre-tokens)
- F1-039 24v24: pred rep. meas LAZY+1 ml24 d60 nd=1. MATCH-ish (rep won, new-coded).
- F1-040 24v26: pred fresh?. meas LAZY+1 ml24 d60. rep24 BEATS fresh26 → single-probe
  returns rep-dist (recency?) OR order-absolute. NEED clean retest (WJ recency pair).
- F1-041 26v24: pred rep. meas LAZY+1 ml26 d60. MATCH (rep, longer anyway).
- C7 OPEN.

## Tooling validated
- suffix-lane decode exact: WA d40 (suf1), S0 d60 (suf0), WB side d70 (suf1),
  M0 d130 (suf1). No SUFFIX-UNKNOWN; no HUFFMAN-SKIPTOK; LIT stayed RAW.
- MOK=1 (42/42 incl reruns). walk=True all.

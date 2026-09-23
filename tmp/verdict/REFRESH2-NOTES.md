# REFRESH2-NOTES.md — verdict refresh2 checkpoint log

Task: refresh VERDICT-DRAFT.md with FUZZDEC-R3 + PERFMUST-R2 + triage-refresh2
+ DECISIONS M15 + GAPLOG-u12 SHAPE-P + re-grade gates + percent + done-def.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.

## Flush 1 (reads complete — task 1)
- FUZZDEC-R3.md: FAIL narrow. DUT M15 (u6i+u6j+u14) frozen e27a08c4,
  oracle pinned R2 bytes. 107520 mutants + 2240 valid. Valid-DIFF 61->0,
  mut-DIFF 620->5 (-99.2%), expansion-5 PERSIST byte-identical (49B->1.5GB
  stable 3x), asym 131+1475 SET-identical, reverse 16 SET-identical, 0
  crash/timeout/nondet. DIFF61 5/5. MTF fix PROVEN. EXP-CAP P0 blocks.
- PERFMUST-R2.md: post-M15 build (r5 md5s, full-form selectors). (a) enc
  FAIL 90/288 UNCHANGED (random 48 + zeros 42). (b) dec 105/288 -> PASS
  288/288 ALL fams 48/48 (Huffman M13 + MTF M15). Self both 288/288,
  xAP 288/288, A1 PASS identical, A2 PASS* 1 skewed (noise), A5 WARN
  49/576 zeros run-path. §3 gaps persist: zeros-run dec 3-35x (worse
  tail 0.008x), zeros-run enc slower, raw dec 25-40%, raw-enc VACUOUS,
  L0 zeros >=64K still raw (M12 open).
- OPEN-FIXES.md (refresh2): 4 closed (DEC-MTF, E-B4, D-B7-IMPL, M1-REVERT),
  2 new (EXP-CAP P0, REV-LENIENT P1) + DIFF61 tracker. 14 open. Rank-1 now
  E-B2-general. G9/G15 cleared (merge-pending at triage time).
- REFRESH2-NOTES.md (triage): source deltas u6i/u6j/u14 landed, u12 Task1-only
  (no code at triage time), DIFF61 61/61 PROBABLE-strong, R2 FAIL, M14 merged.
  Reruns-owed list: merge u6i+u6j+u14 (DONE M15), COMP-VERIFY R3, FUZZDEC-R3
  (DONE), PERFMUST-(b)+A2 rerun (DONE R2), LSan, 64K-run unit, Q26 cell.
- DIFF61.md: 61/61 MTF-explained, 0 non-MTF, PROBABLE-strong. Census:
  same-length wrong-bytes, oracle==raw, e05 31 / e09 30, raw>=1024,
  sparse/alpha/textlike. R3 predictions (all confirmed R3): 61->equal,
  mut drop-not-zero, expansion-5 + reverse-16 persist, asym ~unchanged.
- DECISIONS.md M15: round-5 merge dec-u6i MTF + dec-u6j D-B7 + enc-u14 E-B4,
  both trees byte-identical zero merge edits, racers re-merged. Gates:
  make all zero warn, unit 127/0/4, selftest OK, smoke PASS 1232/0. MTF
  V1/V2 forges byte-exact on port_cli. Remaining: E-B2-general (u12),
  L0-62881, u6j T/R proof note. u12 Task-1-only at M15 close.
- GAPLOG-u12.md (SHAPE-P claims, headers): SHAPE-P LIVE in lane (NOT merged):
  p-periodic 2..8 non-run single-token new-dist no-H COMP at 1/5/9.
  N35 pin HOLDS (0x7f+0x00). Byte-freeze runs PASS. Task4 85/85 self
  (altAB n>=23 COMP, p7 n>=29 COMP, periodic 0->16 cells/level, seq/text
  still RAW). Compile zero warnings. Byte-identity NOT claimed (S5.9.a).
  Gaps: U12-P0/L1VIS/HB, R-002 assumed none, L9 splits, L1 floor nominal-6.
- PROMOTE-CHECKLIST.md + VERDICT-DRAFT.md + REFRESH-NOTES.md (base: 6/21
  GREEN, ~60%, 10 blockers).

## Flush 2 (header + gate table — task 2)
Rewrote header (R3/R2/triage-refresh2/DIFF61/M15/u12 reads) + OVERALL
(decoder ~92%, EXP-CAP P0 + SHAPE-P-unmerged + L0-cap + models + G5 open,
still NO-GO general). Gate table 6/21 -> 9/21 GREEN:
- NEW GO: G9 (E-B4 u14 merged; E-B5 doc-interim, Q36 minor), G13 (u6i
  merged + R3 PROVEN 61/61 + 615/615; dup-slot minor gated), G15 (u6j
  merged, T/R math exact, zero regress on 109760 pairs).
- G6 partial upgraded (decode-green: (b) 288/288 + R3 valid clean;
  killers + R3 residuals + asym-131 open). G8 partial upgraded
  (SHAPE-P lane-live unmerged; (a) still 90/288). G16 rerun-done/P0-open.
  G17 R2 numbers filed, gaps persist (zeros-dec tail worse). G1-G4/G7/G10
  hold via M15; G5/G11/G12/G14/G18/G19/G20/G21 RED unchanged;
  wall + iOS GO (no new audit runs; re-green on final tree).
§2/§3/§4 stubbed STALE, rewritten next flushes.

## Flush 3 (blockers + percent — task 3)
§2: 10-blocker list rebuilt. CLOSED preamble adds DEC-MTF (M15+R3 PROVEN),
E-B4 (G9), D-B7-IMPL (G15), DIFF61 5/5, PORT-DEC (b) 288/288, R1 dips = noise.
New rank: 1 EXP-CAP P0 (TOP safety), 2 E-B2-general (SHAPE-P unmerged +
seq/text + packer + R-100/R-002), 3 L0-62881 (R2-confirmed), 4 COMP-VERIFY R3
bundle (4-cell + 2-cell + SHAPE-P proof + killers), 5 asym/reverse P1, 6 models
(E-B4 dropped, dup-slot added), 7 G5+R-130, 8 perf (R2 numbers, worse tail
noted), 9 G19+minors, 10 G20/G21+DOCS batch.
§3: ~60% -> ~70% (decoder ~85%->~92%, encoder ~40%->~50%, verification
~35%->~50%, publish ~25%->~30%). Basis rebuilt from R3 (+676 exact,
81542 refused-identical, ~223k clean), PERFMUST-R2 ((b) ALL 48/48, (a)
unchanged), SHAPE-P 85/85 + N35 pin (unmerged), M15 gates. Gate sanity:
11/23 ≈ 48% lower bound -> ~70% weighted. NOT-80% guard kept.

## Flush 4 (done-definition — task 4)
§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1-G4, G7, G9 (NEW), G10, G13 (NEW), G15 (NEW,
final-binary T/R re-proof rides battery). RED PARTIAL: G6 ~65%, G8.
RED: G5/G11/G12/G14/G16 (R3 done, P0+P1 open)/G17 (R2 filed)/G18/G19/G20/
G21. Wall+iOS GO (no new runs). Waiver log empty.

## Flush 5 (this file — DONE)
Refresh2 COMPLETE. No new gates. No commits. Wall kept (read_file on
allowed lanes only; writes to the 2 allowed files only).
Net: 6/21 -> 9/21 GREEN (+G9, +G13, +G15), ~60% -> ~70%.
Triage 14-open reconciled: 4 closed-by-M15 confirmed (DEC-MTF/E-B4/D-B7/
M1-REVERT), DIFF61 + PORT-DEC-R3 predictions CLOSED by R3/R2, SHAPE-P
merge-proof + EXP-CAP + L0-cap + models + G5 + perf + audit + license/docs
carry as the 10 verdict blockers.
Top risks now: EXP-CAP P0 unbounded write (new #1), E-B2-general
(SHAPE-P unmerged + seq/text + packer), L0-62881, COMP-VERIFY R3 bundle,
asym/reverse P1, R-002/R-100 models, G5 two-build, perf numbers, re-audit,
license/docs. Live-misdecode class GONE (R3 valid-DIFF 0).

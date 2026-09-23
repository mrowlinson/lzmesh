# GAPLOG-u15 — encoder next-shape extender (post-SHAPE-P)

Owner: enc-u15. Scope: `lzmesh_enc.c` u15 section + want_comp/seam
dispatch + this log. No other files. No commits.
Sources: SPECFINAL-v2.md, AMENDLOG.md, `portrepo/include/lzmesh.h`,
`portrepo/DECISIONS.md` (M16), `implenc/lzmesh_enc.c`, GAPLOG-u9/u10/
u11/u12/u14, triage OPEN-FIXES.md, PERFMUST-R2.md.
No search. No port src. No evidence.
Prior u15 attempt died pre-flush, NO u15 file — fresh start.
u9/u10/u11/u12/u14 landed work kept byte-frozen.

## Task 1 — reads + v2 rules (IN PROGRESS, flushed early vs storm)

- Target: E-B2-general remainder = seq/text still RAW (u12 closed
  altAB/period7: M16 oracle-identical) + PERFMUST-R2 (a) 90/288
  unchanged (random 48 + zeros 42; 6 zeros L0-cutoff misses; else 0).
  OPEN-FIXES rank-1: needs scheduler + R-100 general fo + R-002 F5 +
  Huffman lane/bit packer. Full scheduler out of scope; u15 target =
  next smallest no-H COMP shape class after SHAPE-P that lifts COMP
  rate without breaking run/periodic paths.
- v2 grammar (S3.9/S3.10/S3.11): token=(lit<<6)|(sel<<3)|len; rep sel
  0..2 (never 3), new-dist len_short 0..31 in bits 4:0 (sel 5/6/7 =
  len-hi, Q17); rep short 0..6 direct / 7 esc; new 0..30 / 31 esc;
  mc->ml=mc+2 (mc0 legal, Q16); lit esc 3; 255->5B (ff+u32LE);
  lit_run=lit-1; total=(first?1:0)+sum lit_run+sum ml==ds (Q5/Q35);
  d=(8<<sb)+low+8*suf-7, suffix pass iff d>=9 (Q7); recents
  {1,1,1,1} MTF-dedup (R-E-B8).
- v2 gates (S5.3): TIER-1 D>fo (D==fo RAW); TIER-2 pre-ff outpos<=n
  keep; no size compare; Q18 first-block litc!=0; Q1 header
  tag+ds+bo+fo, len fo+10, C2/C4/C5/C6; Q2 footer modes+counts,
  count0->RAW (S2.6).
- v2 modes (S5.5): 0->RAW; all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW;
  else HUF candidate + rollback iff bits>=8n.
- v2 parse (S5.7c/S5.8): L0 no finding; L1 rep0-2B + single-hash, no
  lazy, VIS-gated; L5/L9 3rep+3hash + lazy. R-002 F5 stub + R-100
  general fo block byte-identity claims on general cells; u15 follows
  u9/u12 precedent: measure-then-gate + S5.9.a non-parity posture,
  oracle cells at merge decide.
- Byte-freeze rule: u9 (L1/L5/L9 runs) + u10 (L0 runs) + u11 (0x07
  lit) + u12 (SHAPE-P periodic) + u14 (E-B4 signed) paths untouched;
  u15 branch fires only where want_comp currently returns 0.

Next: finish lane reads (u9/u11/u14 gaplogs + enc.c u7-u12 code +
SPEC S5), then shape plan.

## Flush 2026-09-17 cleanroom-re attempt (storm-safe)
- Read: GAPLOG-u15 plan (44 lines, IN PROGRESS) + enc.c 1-299 (u1 scratch/dispatch, u2 finder 6B/4B/3B + VIS + F5 stub, u3 budget start).
- Next: enc.c 300+ (u3 rest, u7-u16 want_comp/seam/COMP shapes), GAPLOG-u9/u11/u14, OPEN-FIXES, PERFMUST-R2, SPEC S5.
- Rule: u15 fires only where want_comp==0; byte-freeze u9/u10/u11/u12/u14/u16.
- Status: CODELESS still, checkpoint ok.

## Flush Task-1b — enc.c map (FLUSHED)
- Read enc.c 1-549 + 550-949 + 1100-1399 + 1400-1916 (u1/u2/u3/u4/want_comp/seam/u7/u9/u10/u12/u16).
- Seam: want_comp 1117 (!is_run -> u12_want; run L0 -> u10/u16; run L1/5/9 -> u9); encode 1238 3-way (L0/run/u12).
- u9 run rep0 tok 0x07; u10 L0 tok 0xC0; u12 SHAPE-P p2-8 new-dist single-tok; u16 L0 multi-block.
- u15 insert: fwd decls + !is_run arm (u12 or u15) + encode else (u12?u12:u15) + append u15 section.
- Next: OPEN-FIXES done? no — read triage + PERFMUST-R2 + u9/u14 gaplogs + SPEC S3/S5, then shape plan.

## Flush Task-1c — triage+spec (FLUSHED)
- OPEN-FIXES R3: E-B2-periodic CLOSED (u12 M16 51/51 ident); E-B2-general OPEN = seq/text (+ legal-RAW G4 AABA100 oracle 33B + L0-periodic 51B).
- PERFMUST-R2 (a) 90/288 unchanged (random48+zeros42; periodic not in matrix); (b) 288/288 PASS.
- REFRESH3: COMP-R3 159/165 (6 non-ident: seq/text, g4neg, p2-n100-e00, run62880/1 style).
- SPEC S3.9/S3.10/S3.11/S5.3/S5.5/S5.6/S5.7/S5.8 + AMENDLOG Q1-Q37 read. Suffix d>=9 via lanes (S3.3/S6.1); no-H lane packer absent in u4.
- u9 run rep0 0x07; u14 E-B4 signed (dead-symbol); u12 SHAPE-P p2-8 new-dist single-tok.
- seq/text need Huffman (u9/u12 precedent, rank-1). Single-tok full-cover = periodic (exhausted 1..8). p9+ needs suffix/Huffman. Multi-tok d<=8 speculative (no oracle shape).
- DECISION: u15 = SHAPE-P-LONG (G4-relaxed SHAPE-P for long matches). See Task-2a.

## Task 2a — u15 shape plan SHAPE-P-LONG (FLUSHED)
- Shape: SAME bytes as SHAPE-P (single-token new-dist no-H, p2-8, bo==fo, footer 1/lc/p/1). NO new emit (reuse u12_emit).
- Gate diff vs u12: SKIP G4 (rep2-live at p/p+1/p+2) iff long-take (ml>38, R-026 observed; u3_long_take). S5.8: backext->long takes immediately, +1 ignored. u12 G4 over-conservative for long.
- u15_want fires ONLY where u12_want==0 (want_comp checks u12 first) AND long AND period AND floors AND slots AND layout AND comp_keep. Short-G4 stays RAW.
- Targets: G4-class periodics (AABA100, oracle 33B) RAW->COMP. seq/text (Huffman) + L0-periodic (Huffman lit) + P9/10 (suffix lanes) stay RAW (open).
- Byte-freeze: u9/u10/u11/u12/u14/u16 funcs untouched; want_comp !is_run arm (u12||u15); encode else unchanged (u12_emit same bytes). S5.9.a posture.
- Gaps: U12-P0/U12-L1VIS/U12-HB/R-002/L9-low-alpha (inherit u12); U15-G4LONG (long short-circuit vs +1rep0 order Q36); L1 floor nominal-6 (Q34).
- Next: CODE hunk-by-hunk (fwd decl, want_comp arm, u15 section), flush per hunk.

## Task 2b — hunk1 fwd decl (FLUSHED)
- Added u15_want fwd decl after u12 decls (enc.c ~1097). No other lines. Compile pending (u15_want undefined until hunk3).

## Task 2c — hunk2 want_comp arm (FLUSHED)
- want_comp !is_run: u12 first (return 1 frozen), else u15_want. u12/run/L0 arms untouched. Compile pending (u15_want undefined until hunk3).

## Task 2d — hunk3 u15 section (FLUSHED)
- Appended u15 SHAPE-P-LONG want (~45 lines) after u16. Reuses u12_period/slots/layout + u3 floors/long + u7_comp_keep; skips G4 iff long. Emit reuses u12_emit (no new emit). Encode else unchanged.
- Next: compile-check, byte-freeze, self-check COMP up.

## Task 5 — compile-check (FLUSHED)
- cc -std=c11 -Wall -Wextra -fsyntax-only PASS + -c PASS, zero warnings. No scratch left.

## Task 3 — byte-freeze check (FLUSHED)
- Throwaway probe via stdin (no .c), binary repo tmp/, deleted after. 33/33 PASS, 0 fails.
- run22/e05 23B EXACT (41 07 0C, bo12 fo12, END). run300 e05 27B tok07. run22/300 e00 tokC0. run21 RAW27. run64 COMP all 4. enc1 7B RAW. seq22 RAW28.
- altAB22 RAW, altAB23 COMP, N35 7f00 pin HOLDS. p7n28 RAW, p7n29 COMP. p3/4/5/6/8 n100 COMP. p2n100e00 L0 RAW.
- VERDICT: u9/u10/u11/u12/u14/u16 paths byte-frozen (code untouched + bytes ident). AABA flip is INTENDED u15 delta (see Task 4), not a break.

## Task 4 — self-check COMP rate up (FLUSHED)
- AABA40 (ml36 short) RAW (u15 long-gate holds). AABA100 e05 COMP 28B (was RAW). AABA400 e05 COMP 32B (was RAW; oracle 33B per triage, 1B delta open U15-G4LONG).
- AABA100 COMP at e01/e05/e09, RAW at e00 (L0 excluded, correct).
- seq100/text100 still RAW (Huffman open, expected).
- COMP-rate delta: G4-class long periodics (p4 AABA, ml>38) 0->COMP at 1/5/9; all prior COMP/RAW cells unchanged; seq/text unchanged (open).
- 33 checks, 0 fails. S5.9.a posture; oracle cells at merge decide ident.

## Remaining gaps + merge notes
- SHAPE-P-LONG LIVE: p-periodic 2..8 long (ml>38) G4-relaxed COMP at 1/5/9 (same bytes as SHAPE-P, reuse u12_emit).
- Still open (not mine): seq/text general COMP (Huffman lane/bit packer + scheduler + R-100 + R-002); L0-62881 (u16 style G8); P9/10 suffix lanes (S3.3/S6.1 packer absent); L0-periodic (Huffman lit); short-G4 (ml<=38, stays RAW by design); R-002 F5 (assumed none); U12-P0/U12-L1VIS/U12-HB/L9-low-alpha (inherited); U15-G4LONG (AABA400 32B vs oracle 33B 1B delta; long short-circuit vs +1rep0 order Q36); L1 floor nominal-6 (Q34).
- Merge: COMP-VERIFY re-run decides byte-identity on AABA cells (expect flips RAW->COMP, ident iff oracle shape matches SHAPE-P layout; 1B delta noted).
- VERDICT: SHAPE-P-LONG emission LIVE + wired + self-proven (33/33). Byte-identity NOT claimed (S5.9.a; gaps above). No commits.

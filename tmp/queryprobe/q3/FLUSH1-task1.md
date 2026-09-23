# Q3 FLUSH1 — task1 intake (oracle-rig lane, read-only outside q3/)

## Read
- P1-ANSWERS (Q1 A1-A6 + Q2 B1/B2/B3): N-rule OPEN (N=1 51B / 2 59B+75B / 7 p100);
  narrow skip-iff-unused UNTESTED+LOW-VALUE; B1/B2/B3 answered.
- REFRESH13: open rows = 3 P1 (REV-e00-8 + ZA-mut-415 + Adv-s313-pending-reprobe);
  Adv-s313-4 cheapest dec close (R5 M22 DUT; M23 u6r likely closes; re-probe decides).
  TRIAGE-R10: NOT FOUND in tmp/triage/ (only CLAIMS/DIFF/OPEN-FIXES/PARITY/REFRESH*).
- DIVERGENCE-R5 Adv: s313-maxlen 27B (tag01 ds16777216 bo16 fo16 lit41 tok07
  len ff ff ff ff ff modes 0x0009 t1/l5/lit1/d0 END); oracle rc=10 refused 0B;
  port rc=0 16777216B all-41 (u6p-suspect, saturate-on-wrap).
- COMP-R14: E2b CLOSED holds M30; R12CD PROVEN; residual = trailing shorts (u28
  terminator), U25-HUF, etc. No explicit handoff-questions file; Q3 batch per brief.
  Bases available: F5-n39 ohex (32B modes 0x0000), LR ohex (30B modes 0x0040).

## Q3 probe plan (each = accept/refuse + bytes)
- QA (N-rule): cheap N-measure (base + 7 heads x {00,01,02,03} = 29 decodes/shape;
  tag-flip accept pattern classifies active/inactive given A1). Mint e00 COMP
  shapes across ds/texture/L0-regime; full 1792-decode sweeps only on discriminators.
- QE (E2b-R1/R2): forge trailing-short rep-chain from F5-n39 + LR oracle bytes;
  matrix trailing-rlast x modes {0x00,0x40,0x80}; oracle verdict + out bytes.
- QC (s313): exact confirm (big cap) + len-chain boundary (u32 FE/FF, extra FE/FF).
- QD (u6p/M23): oracle-side expected-behavior map from QC (+ small-ds analog if cheap).
- QB (skip): 1 script max: 51B-base m1 2->0 noHuff forge; if base refused -> UNTESTED.
- QF (<=30): ZA singleton footer[1]/hdr[3] if reconstructable from res_za_*.

## Wall
- No base search, no port source, no lane .c, no evidence dirs. Only spec (S-term
  grep: no R1/R2 language — lane-side terms; brief defines legs), P1, R13/R14/R5
  reports, own rig dir. All writes under q3/.
- Oracle decodes so far: 0.

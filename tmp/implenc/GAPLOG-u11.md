# GAPLOG-u11 — U7-LIT0 token-lit fixer (run_emit lit 1->0)

Owner: enc-u11. Scope: `lzmesh_enc.c` token-lit region ONLY
(run_emit tok call site + its shape comment) + this log. No other
files. No commits.
Sources read: SPECFINAL-v2.md (S3.9/S3.10/S4.1), AMENDLOG.md (Q5/Q6/
Q18), `portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md` (MERGE-M7),
`implenc/lzmesh_enc.c` (full), GAPLOG-u7/u9, triage OPEN-FIXES.md
(U7-LIT0 item). No search. No port src. No evidence.

## Task 1 — reads + v2 rules (FLUSHED)

- OPEN-FIXES U7-LIT0: run_emit lit=1 vs oracle lit=0 for litc==1.
  run22/e05 23B both, 1-byte diff @off10 port 0x47 vs oracle 0x07.
  oracle-dec-port 0/48 COMP. MERGE-M7 pins: header/bo/fo/lit/len/
  modes/counts/END identical, oracle still exit-10 -> lit field
  must be 0 for litc==1 (first byte from literals[0] pre-token).
- S3.9 (Q17): token=(lit<<6)|(sel<<3)|len; rep path sel=rep.
  lit field 2-bit (&3 per u4_token/u7 ctors after u9 M2 refix).
- S3.10 (Q5/Q6): rep len_short 0..6 direct, 7->escape; run shape
  uses rep0 + esc7 + escape rest=size-10. lit_run=lit-1 identity
  is first-byte-pre-emit accounting, not the emit value.
- S4.1 (Q18 PROVEN): first-block lit0 rejects iff litc==0; first
  token's lit field IRRELEVANT (first-byte rule emits
  literals[0] pre-token). Run shape litc==1 -> literals[0] is
  the first byte; token lit field must be 0 per oracle cell.
- Seam: want_comp gates via lzmesh_u7_comp_keep (TIER-1 D>fo +
  TIER-2 outpos<=n + gates + first-block litc!=0); run_emit is
  the only token-lit call site (u4_token/u7_token_* are generic
  ctors taking caller lit). Fix = call site only.
- Target byte: u4_token(0,0,7) = 0x07 (oracle), was 0x47.

## Task 2 — fix token-lit (FLUSHED)

- Edit 1 (run_emit call site, line 1380): `lzmesh_u4_token(1u,0u,7u)`
  -> `lzmesh_u4_token(0u,0u,7u)` = 0x07. Comment refreshed
  (Q6+Q18, U7-LIT0, MERGE-M7 pin). Only token-emit call site;
  u4_token/u7_token_rep/u7_token_new are generic ctors (caller
  lit), untouched.
- Edit 2 (u9 section shape comment, line 1313): tok[0x47] ->
  tok[0x07]. Doc coherence only, no behavior.
- No other lines touched. Footer/modes/counts/bo/fo/layout
  unchanged per MERGE-M7 (only token byte differed).

## Task 3 — u7/u9 seam coherence verify (FLUSHED)

- Byte proof (throwaway stdin probe, bin in repo tmp/, deleted):
  run22/E05 -> 23B `01 16 00 00 00 0c 00 0c 00 41 07 0c
  49 00 01 00 01 00 01 00 00 00 ff`. @off10 = 0x07 (was
  0x47); every other byte identical to u9's documented shape.
  run300 -> 27B tok 0x07. Matches MERGE-M7 oracle pin exactly.
- Arithmetic: u4_token(0,0,7) = (0<<6)|(0<<3)|7 = 0x07. &3
  masks (u4_token, u7_token_rep/new post-M2) untouched, still
  correct; ctors take caller lit, no default to fix.
- Gate path untouched: want_comp -> run_layout -> comp_keep
  (TIER-1 D>fo, TIER-2 outpos<=n, gates, first-block litc=1
  passes Q18). Footer counts still tok1/lenB/lit1/dist0.
- Decode-side coherence (static, spec-only, no lane contact):
  Q18 first-token lit field irrelevant -> lit=0 accepted;
  replay total = 1 (literals[0] pre-token) + ml(size-1) = ds.
  u4_lit_run(0) wrap is a non-issue: emit path never calls it.
- C7 caveat stands: probe checks emission bytes only, not
  oracle identity. Oracle-dec-port re-verify belongs to merge
  (COMP-VERIFY re-run); port-decode of COMP still fail-closed
  behind decoder fetch (D-B1/B2/B3, dec lane).
- RAW lanes intact per probe: run21 RAW 27B, non-run22 RAW 28B,
  enc1 7B, all tags/shapes unchanged.

## Task 4 — compile (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS exit 0, zero
  warnings. `-c -o /dev/null` PASS exit 0, zero warnings.
  Probe link build also zero warnings. No scratch left (probe
  via stdin, binary removed), no commits.

## Remaining gaps + merge notes

- U7-LIT0 FIXED at emission per MERGE-M7 pin. Merge re-runs
  COMP-VERIFY: expect oracle-dec-port 48/48 COMP accept (was
  0/48 exit-10) and enc byte-ident on run cells.
- Still open (not mine): U9-R2 footer LE / U9-R3 D-def (assumed,
  oracle cells at merge); E-B2-general COMP (L0 shape +
  scheduler + R-100/R-002 + Huffman packer); decoder fetch
  chain D-B1/B2/B3 (port-decode stays fail-closed until dec
  lane lands, unit stays 103/12/5 one-sided per MERGE-M6).
- VERDICT: token-lit fix LIVE + byte-proven. Identity claim
  awaits merge oracle cells.

# R18 FLUSH4 — Task 4 L1-ticket + primes

L1-ROW TICKET (audit-R16 Task 1: u23/M26 e01 skew): DENIED for M34.
Q: does M34 move L1 rows? NO — measured:
- TC1 new emissions PINSEL-uniform: 44/44 sweep + 6/6 goldens (e01==e05==e09).
- Grid PINSEL 18/18, zero mixed-tag in 700+ multi-sel cells (all scripts).
- L1-sensitive priors frozen AT e01: p31n100 e01 60B bo44/fo49 EXACT (M21
  L1 take-point pin); g2b COMP29 x3 (M26 reverse-delta); u23-G2 COMP29 x3;
  u23-adjlead COMP27 x3 (= M26 "now COMP 27B" cell); u21-lead1 COMP25
  (= M27 "lead1 26->25" pin); T-goldens e01 sizes == pins; e01-freeze
  run22/u19n24/u28n39 = 23/25/32 EXACT.
- Port lanes emit selector-independent bytes; the e01 skew is oracle-side
  arbitration (E2b packing, needs Apple-parse cells). Ticket stays
  lane-owned; M34 (u30 additive-last, short-live+trail only) cannot move it
  and measured-footprint confirms zero movement.

PRIMES r0l/r3c/x8vo: re-check BLOCKED (unchanged from R17 S4 + H-PROOFS O-H8).
Zero hits in every in-allow read this round (SPECFINAL-v2 1222L, AMENDLOG,
H-PROOFS incl O-H8, R17, R14, DECISIONS M1-M34, GAPLOG-u30, AUDIT-R16,
P1-ANSWERS, Q3-ANSWERS). No definitions -> cannot confirm/deny absence.
Port-side proxy (reported, NOT substitute): 336 POST-COMP emissions ALL
SELF-exact, 0 crashes, 0 nondet (re-enc identical everywhere), all veto/
R10+/reject/e00 directions hold, 0 refutes. Oracle half of proxy
wall-blocked (no oracle_probe rig). NEED from coordinator: prime shape
definitions (bytes) or claim-set pointer.

Next: task 5 COMPVERIFY-R18.md ledger + verdict.

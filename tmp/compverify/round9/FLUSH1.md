# FLUSH1 — M25 live, R9 COMP-verify open (2026-09-17 ~09:00)

M25 LANDED (DECISIONS.md tail, MERGE-M25 Round-13, enc-u21 SHAPE-R12).
No wait needed. Sibling claims (merge T1–T6, to be independently verified):
- u21 SHAPE-R12 = k-run rep-chain, lead-short r0∈{1,2} + isolated interior
  singletons, at 1/5/9, disjoint from u19. 8-hunk delta, zero merge edits.
- make unit 691/0 (m22-e2a stale pins fixed lane-side; new m24-e2a-tail 18/0,
  m24-u6q-dec 19/0). make selftest OK, smoke PASS (1232 cells e05).
- Merge T5 transient probe (rm after): 7 cells × e01/e05/e09 = 21/21
  RAW→COMP flips at lane-predicted sizes, SELF 21/21, ORACLE-ACCEPTS 21/21,
  p_dec_o 21/21, e00 stays RAW 7/7, u19/run22 frozen 6/6. Byte-ident 9/21
  (lead2 3/3, litsingle[LIT2] 3/3, 3singleton[LIT2] 3/3); 12/21 style deltas
  all lead1-family (oracle tok-REPEAT 0x48 1B shorter vs port tok-RAW 0x40,
  G8-class, U21-TOKREPEAT follow-up).
- T6 U21-LIT2 VERDICT (merge-side): CONFIRMED — oracle accepts all 6 lit2
  emissions byte-exact, byte-identical on all 6. R9 must re-prove on frozen
  binary (self + oracle-accepts + p_dec_o + ident legs).

R8 baseline (COMP-VERIFY-R8.md): 179-corpus row-frozen; E2a 34/36 ceiling
(2 U10-CNT carried); SHAPE-R 124 (42/42 COMP ident); SHAPE-P-SUF 175
(143/144 ident); sliver-8 8/8; e00/ZA 37 valid + 246 mutants all agree.

R9 plan (this lane, build+run only, no source reads):
1. (done) M25 confirm via DECISIONS tail.
2. Rebuild `make all` + `make unit`, freeze port_cli + oracle_probe w/ sha256.
3. NEW shaper12 corpus: merge-T5 7 cells × e01/e05/e09 (lead-short + lit2
   focus) + veto cells (trailing short, interior r2, adjacent shorts,
   TIER-1/2, lit-HUF) + u19-disjoint pins; legs self/o_dec_p/p_dec_o/ident.
4. Full 179 rerun + EXP + M12 + SHAPE-R/SUF/E2a/sliver8/e00za reruns, diff vs R8.
5. COMP-VERIFY-R9.md with R8→R9 delta.

Next: rebuild + freeze (FLUSH2).

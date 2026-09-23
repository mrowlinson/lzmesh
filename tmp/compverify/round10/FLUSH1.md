# FLUSH1 — M26 live, R10 COMP-verify open (2026-09-17)

M26 LANDED (DECISIONS.md tail, MERGE-M26 Round-14, enc-u23 SHAPE-R12B).
No wait needed (brief: build now). Sibling claims (merge T1–T6, to re-prove):
- u23 SHAPE-R12B = k-run rep-chain, >=1 interior G==2 gap ([r2]/[r1,r1])
  via non-first lit3+extra0, lead L<=2 incl adjacent [1,1], last long,
  at 1/5/9, disjoint from u19/u21. 8 surgical edits (no wholesale cp:
  lane holds u24-nonfinal), port enc 3007 -> 3369 lines, dec untouched.
- make unit 721/3 (merge count excl new m26 tests; all 3 = m25-shaper12-veto
  adjacent-shorts pins, flipped BY DESIGN by the u23 fix itself).
- Merge T5 transient probe (rm after): 7 cells (6 lane goldens + veto
  adjacent cell) x e01/e05/e09 = 21/21 RAW(n+6)->COMP at lane-predicted
  sizes 29/27/29/29/30/33/27B EXACT; SELF 21/21, ORACLE-ACCEPTS 21/21,
  p_dec_o 21/21, e00 RAW 7/7, freeze pins hold. Ident 18/21: all IDENT
  except g2b [A9,X2,B9,C9] x3 where oracle emits RAW 35B vs port COMP
  29B (reverse style delta, both directions exact). Non-first lit3 leg
  (u23 risk point) oracle-verified per merge.
- T6 honest note: g2b-shape rows flip both-RAW-agree -> ENC_DIFF
  (both-valid, S5.9.a), need style-delta reading not defect reading.

R10 rebuild: `make all` = nothing to do (M26 binaries current, built
09:24 by merge). port_cli 75768 B sha 5187e592... (new vs R9 75608 B
64325ad9...); oracle_probe 34064 B sha 5bd4fef5... (R3-R9 identical).
Freeze: cp -p both into round10/bin-freeze/, cmp-identical, shasum
re-verified. ALL R10 probes run vs frozen binary.
`make unit`: exit 2, aborts at m25-shaper12-veto (set -e) with exactly
the 3 predicted adjacent-shorts FAILs (outlen=27 tag=01, want 32/00).
Direct per-binary runs past abort: 761 PASS / 3 FAIL over 25 binaries
(merge 721 + new m26-shaper12b 16/0 + m26-shaper12b-veto 24/0 = 761;
only red = the 3 by-design pins). Logs: unit.log (make) + unit-direct.log.
No commits. No `make clean`. No source reads (build+run only).

R9 baseline: 179-corpus row-frozen; SHAPE-R12 40 (21/21 flips, U21-LIT2
6/6 accepts+ident); SHAPE-R 124; SHAPE-P-SUF 175; E2a 34/36 ceiling;
sliver-8 8/8; e00/ZA 37+246 agree.

R10 plan (this lane, build+run only):
1. (done) M26 confirm + rebuild + freeze + unit gate.
2. NEW shaper12b corpus: 6 GAPLOG-u23 goldens + veto-adjacent cell x
   e01/e05/e09 (pins 29/27/29/29/30/33/27) + e00 legs + u23 vetoes
   (trail/G3/lead3/tier2/tier1/lithuf) + extras; legs self/o_dec_p/
   p_dec_o/ident/nondet + hex forensics.
3. Full 179 rerun + EXP + M12 + SHAPE-R/SUF/E2a/sliver8/e00za/SHAPE-R12
   reruns, diff vs R9 (expect: 179 row-identical; R12 veto-adjacent
   V-adj cell flips RAW->COMP by design).
4. COMP-VERIFY-R10.md with R9->R10 delta.

Next: clone R9 probes (1-line PORT pin, diff-verified) + write shaper12b.py (FLUSH2).

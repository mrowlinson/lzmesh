# FLUSH1 — M27 live, R11 COMP-verify open

M27 LANDED (DECISIONS.md tail, Round-15 merge, enc-u24 TOKREPEAT +
enc-u26 E2c-veto). No wait needed (brief: build now). Sibling claims
(merge T1–T6, to re-prove):
- u24 U21-TOKREPEAT: 6 hunks u21 region only; u21 tok lane S5.5
  (all-equal->REPEAT incl tc==1). Merge-T5a transient probe: merge-7 x
  e01/e05/e09 = 21/21 SELF + ORACLE-ACCEPTS + p_dec_o + IDENT (was 9/21
  at M25); flips 12/12 lane-predicted EXACT (lead1 26->25, solo
  modes-only 24, len 27->26, esc 31->30); frozen 9/9 byte-identical to
  pre-merge; e00 RAW n+6 7/7; modes lead1/solo 0x48 + len/esc 0x08.
- u26 E2c veto: 2 hunks (u19_want r_last<10 gate + doc line). Merge-T5b:
  6 witness cells x3 = 18/18 lane pins (F1 n29 RAW35, F2 4x8 RAW38, F3
  n24 RAW30, F4 n33 RAW39, F6 n33 KEPT COMP27, F5 n39 RAW45); legs
  18/18; ident 15/18 — F5 x3 NONIDENT (port RAW45 vs oracle COMP32) =
  lane-predicted E2b->E1 class move (count-neutral, still ENC_DIFF).
- T2 racer timeline: lane moved mid-merge (+u26 unflushed), wholesale cp
  swept E2c early, caught by unit, reverted, re-applied verbatim post-u26-Final.
  Final enc cmp-identical to lane (3407 lines); dec untouched. Zero merge
  logic edits. Test lane re-pinned mid-round (m25-shaper12 15/0 + veto
  18/0 green post-u24/u23 pins — independent corroboration).
- T6: U21-TOKREPEAT CLOSED at merge; E2c veto LIVE at merge. Remaining
  lane-owned: m22-shaper 4-pin flip to RAW-pins (test lane), u25 E2b,
  U23-TOKREPEAT, u21/u23 rem<9 analogs, U23-R12C/D, trailing shorts,
  k>10/lit-HUF + e00-E1, seq/text general, U18-PMAX p33+, R5/R7/R8
  battery-rerun closure.

R11 rebuild: `make all` = nothing to do (M27 binaries current, built
09:40 by merge). port_cli 75768 B sha 1712c060... (new vs R10 5187e592...);
oracle_probe 34064 B sha 5bd4fef5... (R3–R10 identical). Freeze: cp -p
both into round11/bin-freeze/, cmp-identical, shasum re-verified. ALL
R11 probes run vs frozen binary.
`make unit`: exit 2, aborts at m22-shaper (set -e) with exactly the 4
predicted E2c FAILs (4x8 x3 -> RAW38 tag00, 6x6 -> RAW42 tag00; pins want
COMP 28/32). Direct per-binary runs past abort: 760 PASS / 4 FAIL over
25 binaries (XPASS 6, XFAIL 14 — gate-neutral) = merge T4 EXACT.
Logs: unit.log (make) + unit-direct.log (all 25 binaries past abort).
No commits. No `make clean`. No source reads (build+run only).

R10 baseline: 179-corpus row-frozen (COMP=130, ident=166); SHAPE-R12 40
(21/21 flips, ident 9/21, LEAD1 fdiffs [5,13]); SHAPE-R12B 45 (21/21
flips, ident 18/21); SHAPE-R 124 (42/42 COMP ident); SHAPE-P-SUF 175;
E2a 34/36 ceiling; sliver-8 8/8; e00/ZA 37+246 agree.

R11 plan (this lane, build+run only):
1. (done) M27 confirm + rebuild + freeze + unit gate.
2. NEW tokrepeat.py: u24 merge-7 x e01/e05/e09 (pins 25/27/26/24/26/30/32
   + modes 0x48/0x08 pins) + e00 legs + lane vetoes + extras; expect
   21/21 ident (12 flips + 9 frozen).
3. NEW e2c.py: 6 witnesses x3 (F1/F2/F3/F4/F6/F5 pins) + k-run sweep
   n24..37 r_last<10 (expect port RAW == oracle RAW ident) + kept-COMP
   contrast + E2b-move pin; expect F1-F4+F6 ident, F5 E2b->E1 move.
4. Full 179 rerun + EXP + M12 + SHAPE-R/SUF/E2a/sliver8/e00za/SHAPE-R12/
   SHAPE-R12B reruns, diff vs R10 (expect: SHAPE-R12 ident 9/21->21/21
   + size pins move; SHAPE-R E2c flips COMP->RAW; rest row-identical).
5. COMP-VERIFY-R11.md with R10->R11 delta.

Next: write tokrepeat.py + e2c.py (FLUSH2), then reruns (FLUSH3).

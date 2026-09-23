# FLUSH1 — M28 pending, R12 COMP-verify open (wait-for-M28)

Status: M28 NOT LANDED as of 10:02 (DECISIONS.md tail = M27 Round-15;
grep M28/Round-16: zero hits; u25 mentions only M27-context lines
721/785/837-838). mergeround16 sibling still merging u25 E2b-TERM → M28.
Per brief: WAIT for M28 then build. Polling DECISIONS.md tail only
(no .c reads). This flush = task-(1)-open + baseline + plan.

R11 baseline absorbed (COMP-VERIFY-R11.md + SUMMARY/TOKREPEAT/E2C):
- TOKREPEAT merge-7x3: 21/21 ident, pins 21/21, modes 12/12, legs 21/21,
  plast=ff 21/21. E-long flipped ident unprompted; extras 6/6 ident.
- E2c witnesses 21: pins 21/21, flips 18/21 (F6 x3 kept by design),
  legs 21/21, identmatch 21/21; F5 x3 NONIDENT = port RAW45 vs oracle
  COMP32 (lane-predicted E2b→E1 move). Sweep 2132: 316→143, flips
  173/173 ident+legs, VETOEXACT 173/173, kept min-rlast 10. Bandext 116:
  flips 82 (39 ident + 43 F5-class moves), kept 24/24.
- 179-corpus: COMP=130 RAW=45 END=4, self 130/130, o_dec_p=p_dec_o=175,
  ident=166, nondet=0 crash=0. EXP/M12 + all cross-check reruns frozen
  (16/18 files row-identical; 2 movers = TOKREPEAT rows by design).
- Unit: 760 PASS / 4 FAIL (m22-shaper E2c pins, oracle-REFUTED).
- R11 frozen bins: port_cli 1712c060… (75768 B) + oracle_probe 5bd4fef5…
  (R3–R10 identical). R11 PRE binary = round11/bin-freeze for R12
  pre/post flip proof.

u25 E2b-TERM claims (GAPLOG-u25, to re-prove post-M28):
- Root: S5.4 9B gate; SHAPE-R trailing takes rem<9 blocked (Apple skips,
  port took). Fix: skip blocked takes + S5.3.a terminator (rep0 len-2
  0xC0, lit R+2, len [R-1,C0], overhang zeros).
- n39 (32,3,4): COMP27→COMP35 (tag 01, ds39 bo24 fo24, footer 2/3/10/0);
  e00 stays RAW45; e01==e05==e09. E2c n29 preserved RAW35 via HUF veto
  (broad rlast<10 gate REMOVED; term TIER decides). Freeze: rlast>=10
  exact-end verbatim (n24 25B, n30 27B).
- Gaps: U25-OVH zeros + U25-LENORD order byte-ident UNPROVEN (merge
  decides); U25-HUF litc>10 open; oracle-accepts leg needs compverify.
- R12 must decide: does F5/bandext E2b→E1 class (46 cells: F5 x3 + 43
  bandext) flip to oracle-ident COMP? E2c veto pins (F1-F4/6x6 ident
  RAW) must stay frozen.

R12 plan (post-M28):
- (2) rebuild + freeze binaries (no make clean; cmp + shasum; PRE=R11
  frozen, POST=R12 frozen; unit direct past abort).
- (3) E2b corpus: n39-class witnesses x e01/e05/e09 (self + oracle-accepts
  + p_dec_o + ident vs oracle size pin 35B bo24) + R11 F5/bandext
  re-proof (pre/post flip) + sweep re-run for move→ident closure count.
- (4) full 179 COMP corpus + all cross-checks rerun (TOKREPEAT/E2c/
  SHAPE-R/R12/R12B/SUF/E2a/sliver/e00-ZA/EXP/M12) + drift audit.
- (5) COMP-VERIFY-R12.md with R11→R12 delta table.

No commits. No source reads (build+run only). No spec triage yet.
Next flush: M28-landed + rebuild/freeze, or 15-min re-poll note.

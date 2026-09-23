# REFRESH3-NOTES.md — verdict refresh3 checkpoint log

Task: refresh VERDICT-DRAFT.md with M16/M17/M18 + COMP-R3 + triage-refresh3
+ u15 SHAPE-P-LONG + u16 M12-negative + u6m decoder-correct + P0-proven +
re-grade gates + percent + done-def.
Wall: read_file ONLY on allowed lanes (verdict/triage/compverify/fuzzdec/
derivation + DECISIONS + u15/u16/u6m headers-only). No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.

## Flush 1 (reads complete + header — task 1)
- DECISIONS.md M16: enc-u12 SHAPE-P + dec-u6l ZA-fetch merged byte-ident,
  gates green (127/0/4, smoke PASS), oracle-cell proofs altAB35 25B +
  p7-n100 31B byte-identical both legs, root pin fo==bo dist>0 sb0-only,
  one-sided window 115/12/4 seen + closed in-round.
- DECISIONS.md M17: dec-u6k EXP/REV + port_cli caller cap min(walk,env)
  merged; P0 PROOF byte-identical (walk-sized 1,526,727,168B R3 number
  reproduced; DECODE_SIZE=1536 → 1536B rc=0 both sides cmp-clean; first
  512B == raw; ds=511 ident; ds=513 both refuse). Unit 318/0 (new suites).
  u16 M12 multi-block REFUSED on refutation (53B refused both sides, leg3
  pins defect emit-side, merge would be gate-neutral).
- DECISIONS.md M18: u16 + u15 merged per coordinator order (1781→1916→1968,
  re-merged mid-window, zero merge edits). M12 refusal grounds REPRODUCED
  on merged binary (NOT resolved): leg1 self-refused + leg2 oracle-refused
  + leg3 port-dec-oracle79 exact + leg4 62880 exact. u15: 210-sweep 45
  diffs ALL RAW->COMP zero reverse; AABA100 e05 28B self-exact +
  oracle-accepts (oracle 29B, 1B style delta G8-class). Gates 318/0,
  smoke PASS.
- OPEN-FIXES.md (refresh3): 10 closed (DEC-MTF/D-B7-IMPL/E-B4 merged,
  SHAPE-P-periodic, EXP-decoder lane, REV-C21 lane, ZA merged, DIFF61 5/5,
  R2-2cell, PORT-DEC), 1 new (EXP-CALLER) + R4 rollover, 14 open.
- REFRESH3-NOTES.md (triage): u6k/u6l FINAL, COMP-R3 M16, staleness traps
  (R3 DUT M15 pre-u6k/u6l; R2 DUT M15 pre-SHAPE-P/u6l; COMP-R3 DUT M16
  pre-u6k).
- DIFF61.md: carried (61/61 MTF, 5/5 confirmed R3).
- COMP-VERIFY-R3.md (M16-final): port COMP 64→117, self 116/117 (sole miss
  M12 fail-closed both sides), enc ident 159/165 (6 explained),
  oracle-dec-port 160/165, port-dec-oracle 161/165 (4x n=0 artifact only),
  SHAPE-P 51/51 ident, N35 pins, 0 NONDET.
- FUZZDEC-R3.md: carried (FAIL-narrow, DUT M15 pre-u6k/u6l; R4 owed).
- GAPLOG-u15 headers: SHAPE-P-LONG live (G4-relaxed long ml>38, reuse
  u12_emit, 33/33 self, AABA100 28B, AABA400 32B vs oracle 33B U15-G4LONG).
- GAPLOG-u16 headers: M12 multi-block emission (53B 2-block, E1-coherent
  self-probe, C7 caveat — refuted by merge binaries both sides).
- GAPLOG-u6m headers: M18 diagnosis 7/7 — ENCODER BYTES MALFORMED
  (later-litc off-by-one → C18 reject), DECODER CORRECT (zero bytes
  touched), split EXONERATED (P3/P5), OptA/OptB scoped for enc lane.
- PROMOTE-CHECKLIST.md round3: 9/21 GREEN base.
- Header + OVERALL rewritten (decoder ~96%, encoder ~60%, NO-GO general).

## Flush 2 (gate table — task 2)
Gate count 9/21 → 9/21 GREEN (no gate fully closes: G16 needs R4 sweep,
G8 needs seq/text+M12, G6 needs killers) — but partials strengthened:
- G1-G4/G7/G9/G10/G13/G15 hold via M18 (G2 now 318/0; G4 corpus gaps noted:
  periodic flippers + 62881 cells).
- G6 partial upgraded (decode-green+: COMP-R3 161/165, SHAPE-P 51/51, N35
  pins, u15 oracle-accepts; killers + post-M18 touch + M12 + R4-count open).
- G8 partial upgraded (SHAPE-P merged+proven + SHAPE-P-LONG merged +
  M12-negative scoped; seq/text 0% + 1B delta + models remain).
- G16 fix-proven/R4-owed (P0 merged+proven byte-identical; R4 sweep decides
  expansion-5/REV-16/ZA-count).
- G5/G11/G12/G14/G17/G18/G19/G20/G21 RED unchanged; wall + iOS GO.
§2/§3/§4 stubbed STALE, rewritten next flushes.

## Flush 3 (blockers + percent — task 3)
§2: 9-blocker list rebuilt (P0 closed → R4-bundle now #1). CLOSED preamble
adds SHAPE-P-periodic proven, ZA merged, P0 merged+proven, REV-C21 merged,
SHAPE-P-LONG merged, M12 split exonerated + root pinned, R2-2cell, PORT-DEC.
New rank: 1 R4 bundle (sweep + PERFMUST-R3 + COMP touch), 2 seq/text general
(+ U15-G4LONG), 3 M12 rework (OptA/OptB), 4 killers, 5 models, 6 G5+R-130,
7 perf (+R3 owed), 8 G19+minors (u12/u6l/u6k/u15/u16), 9 G20/G21+DOCS batch.
§3: ~70% → ~76% (decoder ~92%→~96%, encoder ~50%→~60%, verification
~50%→~60%, publish ~30%→~32%). Basis rebuilt: P0 proof numbers, COMP-R3
161/165 + 51/51, u15 45-flips, u6m 7/7, unit 318/0. Gate sanity 11/23 ≈ 48%
lower bound → ~76% weighted. NOT-80% guard kept (seq/text, M12 rework, R4,
G5, license all ~0%).

## Flush 4 (done-definition — task 4)
§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1-G4 (M18 318/0 baselines), G7, G9, G10, G13, G15. RED
PARTIAL: G6 ~75% (was ~65%), G8. RED: G5/G11/G12(+U15-G4LONG)/G14/G16 (fix
proven, R4 owed)/G17 (+R3 owed)/G18/G19 (lanes added)/G20/G21. Wall+iOS GO
(no new runs). Waiver log empty.

## Flush 5 (this file — DONE)
Refresh3 COMPLETE. No new gates. No commits. Wall kept (read_file on
allowed lanes only, gaplogs headers-only; writes to the 2 allowed files).
Net: 9/21 GREEN held (+strengthened partials), ~70% → ~76%.
Triage 14-open reconciled: 10 closed-by-M16/M17/M18/COMP-R3/u6m confirmed
(P0 now merged+proven, not just lane-landed — triage predates M17), EXP-CALLER
closed by M17 caller fix + P0 proof, R4-bundle + seq/text + M12-rework +
models + killers + G5 + perf + audit + license/docs carry as the 9 verdict
blockers.
Top risks now: R4 sweep (decides EXP-5/REV-16/ZA), seq/text general 0%,
M12 rework (OptA/OptB), killers, models, G5 two-build, perf numbers,
re-audit, license/docs. Live-misdecode class GONE (R3 valid-DIFF 0);
unbounded-write class PROVEN fixed (M17 clamp proof).

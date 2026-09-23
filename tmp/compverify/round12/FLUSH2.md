# FLUSH2 — M28 LANDED = u25 REFUSAL, tree reverted, R12 rebuilt+green

M28 (DECISIONS.md:846-928, Round-16): u25 E2b SHAPE-R-TERM REFUSED on
compverify refutation (M17 precedent), tree REVERTED to M27-green.
- T1: u25 Final read (GAPLOG-u25 09:55, 4 hunks: fwd decls, want
  term-branch, emit term-branch, ~372-line layout+emit; u26 broad veto
  REMOVED). No dec merge.
- T5 REFUTATION (transient probe, 111 pass / 9 fail): merged binary n39
  x3 emits COMP35 lane-layout-EXACT BUT SELF-refused x3 +
  ORACLE-REFUSED x3 + NONIDENT x3 (oracle emits 32B COMP, not u25's
  quoted R5 "35B pin"). Sweep n=19/27 both-RAW agree; n=39/107/307
  terminator-COMP refused both sides, oracle uniformly 3B tighter.
  E2c legs + freeze HELD under merged code (veto-removal safe; only
  terminator BYTES malformed). U25-OVH + U25-LENORD both REFUTED at
  merge (S5.9.a). Port decodes oracle's 32B exact → defect enc-side.
- T5b ORACLE-32B PIN (n39 e05): tag 01 ds39 bo21 fo21, lit R=8 ZERO
  overhang, tok 07 C0, len ONE extra 0x04, modes 0, tokc2 lenc2 litc8
  distc0 + END; full hex pinned. Hypothesis: 3 len emitted / 2
  consumed + 2 zero overhang break C18/counts.
- T6 REVERT re-gate: unit exit 0 (810/0, 27 binaries, test lane landed
  m27-e2c-veto 21/0 mid-round), selftest OK, smoke PASS, revert-check
  21/21 (n39 RAW45 + legs, F1 RAW35, F6 COMP27, all x3).

R12 rebuild (this lane, build+run only, no source read, no make clean):
- `make all` = nothing to do (M28 binaries current, built 10:05).
- port_cli 75768 B sha 1712c060… == R11-frozen sha EXACT + cmp-identical
  (POST==R11-FROZEN-BY-CMP); oracle_probe 5bd4fef5… (R3–R11 identical).
- Freeze: cp -p both → round12/bin-freeze/, cmp-identical, shasum
  re-verified. ALL R12 probes run vs frozen binary.
- `make unit`: exit 0, 810 PASS / 0 FAIL over 27 binaries (XFAIL 14,
  XPASS 6, gate-neutral) = M28 T6 EXACT. Per-binary delta vs R11:
  m22-shaper 38/4→42/0 (test lane repinned to RAW pins), +m27-e2c-veto
  21/0 +m27-tokrepeat 25/0, all other 23 binaries identical counts.
  Log: unit.log. No commits.

R12 PIVOT (brief said "E2b-TERM flip proof"; M28 refused the flip):
E2b-TERM flip is DEAD this round — R12 proves instead:
- (3a) REVERT proof: current tree == M27 behavior (n39→RAW45 x3 + legs,
  F1→RAW35, F6 COMP27 kept, PRE-vs-POST zero flips on E2c/R11 corpora).
- (3b) ORACLE-32B corroboration: live oracle n39 = 32B COMP matching
  M28-T5b pin (tag/ds/bo/fo/lit/tok/len/footer/hex) + self + legs both
  sides; u25 "35B oracle pin" refuted on live oracle. (Merged 35B
  bytes untestable — reverted, zero files kept; refutation legs rest
  on merge-T5 record, corroborated via oracle pin + revert behavior.)
- (4) full 179 COMP corpus + ALL cross-check reruns (expect row-identical
  to R11: POST binary == R11 binary by cmp).
- (5) COMP-VERIFY-R12.md with R11→R12 delta.

Next flush: E2b corpus (revert + oracle-32B) results.

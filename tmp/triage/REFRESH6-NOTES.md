# REFRESH6-NOTES.md — OPEN-FIXES refresh6 (M21 + FUZZDEC-R6 + COMP-R6 + PERFMUST-R3 + u19)

Date: 2026-09-17. Folds: DECISIONS M21, FUZZDEC-R6.md
(PASS-WITH-KNOWN-REMAINDER null-delta), COMP-VERIFY-R6.md
(SHAPE-P-SUF POSITIVE + wrap SPLIT), PERFMUST-R3.md (parity
unchanged + enc-zeros 2x), DIVERGENCE-R4.md (M16 DUT, still
stale), GAPLOG-u18 (VERDICT lane-complete, merged) + GAPLOG-u19
(SHAPE-R hunks 1-4, in-progress) headers; GAPLOG-u20 absent. No
.c read. No commits.

## Source-by-source delta

- M21 (enc-u18 + dec-u6p): both files wholesale cmp-identical to
  lanes, zero merge edits (enc 2353 lines, 9 hunks u18-only; dec
  1506 lines, 12 hunks D-B2-only). u6o never landed (racer-O
  no-show). Gates: build zero-warning (rebuilt after EACH merge),
  unit 474/0 (10 baseline binaries M20-identical, byte-freeze
  holds; 4 m19-* binaries 17/16/9/55 green), selftest OK, smoke
  PASS (1232 cells, 0 fail). T6 SHAPE-P-SUF proof 72 COMP
  self-exact oracle-accepts ident 71/72 (p31/e01 take-point style
  delta); boundaries p9n35 RAW / p9n36 COMP exactly lane-predicted
  (ds36 bo21 fo26, 37B = fo+11); p32n59 RAW this family (G4
  rep2-live fail-closed by design, input-dependent).
- FUZZDEC-R6: PASS-WITH-KNOWN-REMAINDER (null-delta). 107,520
  mutants + 2,240 valid checks (109,760 pairs), ~221k execs, 0
  crash / timeout / nondet / valid-row findings. Findings 425 ->
  425 identical set (added 0 removed 0; both-ok 27,785 +
  both-refused 81,550 exact standstill). e00 REV-8 NOT closed (8
  carried, wrap hypothesis FALSIFIED — non-wrap, non-cap
  mechanism); ZA-417 NOT closed (set-identical R4->R5->R6,
  untouched by wrap fix); TRUNC stays GONE, expansion stays GONE,
  valid-DIFF stays 0. Repros R6R1/R6R2 == R5R1/R5R2 bytes
  (seed-stability proof). Verdict: safe to promote on the
  decoder-differential axis; remainder is lane-owned P1 (REV
  wrap-hypothesis now excluded). Note: campaign cannot confirm
  wrap-split behaviorally (no wrap-adjacent mutant moves);
  targeted forged vectors needed for that axis (COMP-R6 provides
  them — see below).
- COMP-VERIFY-R6: M21 encode half CONFIRMED, decode half SPLIT.
  SHAPE-P-SUF 144/144 COMP across two families (was 0/72-class),
  self 144/144, oracle-accepts 144/144, ident 143/144 (single
  NONIDENT = known p31/e01 take-point style delta, merge T6
  reproduced EXACTLY); boundaries + len-esc + harmonic guard all
  hold; 0 crashes/nondet/misses in 175 cells. Wrap-mutant spots:
  lit leg PASS (L1/L2 e00 L0 both-refuse, u6p lit-FAIL CONFIRMED
  oracle-aligned); match leg DIVERGES (7 probes, all escape kinds
  + both overflow points: port ACCEPTS byte-exact, oracle REFUSES
  — pre-fix port refused and AGREED; lane P2/P4 "flip to
  both-ok-equal" prediction FALSIFIED). Clamp controls M5/M6
  both-accept + M7 both-refuse: S4.4 term-clamp live BOTH sides
  absent overflow; Apple = u32-wrap then C21 refuse = pre-fix
  port. Recommendation: match FAILs on (wrapped ||
  mc+2-overflow) like lit, before next fuzzdec (expect 0
  wrap-class ZA flips; multi-token DEC_DIFF risk until fixed).
  Full 179-corpus four files byte-identical to R5 (zero drift;
  M12/U15/N35/EXP pins hold). Spec note: S4.4 needs wrap
  carve-out (evidence covers overhang 1..3+ only).
- PERFMUST-R3: parity UNCHANGED on M21 DUT. (a) FAIL 90/288
  (by-fam identical; port bytes 0/288 changed — u12/u15/u17/u18
  fire on no matrix input); (b)/(c)/determ/xAP PASS unchanged;
  A1 identical census; A2 PASS 0 skewed (noise, quiet-rig rerun
  still recommended); A5 WARN 49 -> 62/576 (+13 enc-side).
  Headline: port zeros-run ENC ~2x slower systematically (join
  med 0.49 over 42 identical-27B cells; Apple med 0.98 = not rig
  noise; worst op-cell 0.11) — suspect u12/u15/u18 want_comp
  shape analysis on run inputs; lane-owned perf follow-up, bytes
  unchanged. Same signature: runs-1K enc s38 sub-0.5 class
  (0.21-0.28x). Zeros-run DEC flat (join 1.05; tail IMPROVED
  0.008 -> 0.021); raw DEC 15-30% framing overhead; raw ENC
  VACUOUS pre-parity. Extra probe 37 cells: u18 parity 14/15
  (only P31/L1 delta) xAP=xPA=15/15 (independently confirms
  COMP-R6); u15 1B deltas + u12 pins reproduced exactly; M12
  closure holds across 62881..65535 (xAP=xPA=1), ≥65536 still
  RAW (G8 remains); M12-62879/80 TENSION (in-process byte-exact
  says Apple REJECTS port 27B at 62879+62880 vs M12 CLI "62880
  accept both sides" — CLI rc vs byte-exactness may differ;
  re-probe owed, window ≤80 inputs).
- DIVERGENCE-R4: no new fullbattery round — counts still M16-DUT
  stale (E1 20,372 + E2a 234 + E2b 1), now staler (post-M16 u15/
  u17 + M21 u18 narrow unmeasured; u18 proven narrowing still
  needs re-census). Fullbattery-R5 owed on post-M21 binary.
- u18 (VERDICT lane-complete, merged M21): 914/914 + 38/38 freeze
  (see refresh5); COMP-R6 + PERFMUST-R3 both confirm live.
- u19 (enc SHAPE-R, IN-PROGRESS): k-run rep-chain k>=2 r_i>=3
  L1/5/9; hunks 1-4 flushed (decls, want arm u12->u15->u18->u19,
  seam route, ~200-line section); compile/freeze/COMP-rate owed.
  Targets E1 rep-chain subclass (n24 two-run = R4 E1 smallest
  length class). Fires only where want==0 (u19 last). e00-E1
  needs Huffman lit (out of no-H scope).
- u20 (E2a sibling): gaplog ABSENT (no-show so far, u6o pattern).
  General E2a still needs fullbattery-R5 post-M21.

## Counts

- Closed this refresh6: 6 (M21-merge MERGED, u18 SHAPE-P-SUF
  PROVEN, u6p lit-FAIL leg PROVEN, FUZZDEC-R6 leg ran, COMP-R6
  leg ran, PERFMUST-R3 leg ran) + R5 TRUNC/REV closures hold R6
  (C11 stays CLOSED).
- New this refresh6: 3 rows (u6p-match-FAIL correction P1, S4.4
  wrap carve-out spec-side, u19 SHAPE-R in-progress) + P1-mech-hunt
  re-scope (wrap excluded) + 2 folded notes (PERF-enc-2x into PERF
  row, M12-tension into M12 row) + u20-absent (into E2a row).
- Open: 18 (unchanged count, changed composition): 3 P1 (REV-e00-8
  + ZA-mut-417 + match-FAIL correction); encoder docket 6 (E1 +
  E2a + E2b + E-B2-general + ENC-PARITY + u19); 0 merge-pending
  (both merged); 1 rerun bundle (fullbattery-R5 + FUZZDEC-R7);
  models lump (+ S4.4 carve-out, + p31 take-point); batch-7.

## Ranking rationale (P1-mech TOP over encoder volume)

Decoder retakes TOP because M21 introduced a fresh REV divergence
(match-saturate converts agree-refuse into port-accept/oracle-refuse
on wrap vectors + multi-token DEC_DIFF risk) that must be reversed
before it bakes — small fail-closed edit blocking the next fuzzdec —
and because R6 null-delta EXCLUDES wrap for both remainder classes,
sharply re-scoping the last-decode-axis hunt (non-wrap, non-cap).
Encoder docket second: largest measured volume (20,607 cells) but all
decode-clean both sides (pure emission/ident, zero decode impact),
narrowing already in flight (u18 proven, u19 in-progress) with
re-census owed. Proof bundle third (decides 6+ items incl E1/E2a
re-census + R7). Models fourth (+ S4.4 carve-out, + p31 take-point).
Perf/docs batch last (NEW enc-2x overhead item inside).

## Reruns owed (verify lanes, not triage)

1. Land u6p-match-FAIL (FAIL on wrapped || mc+2-overflow) + re-green
   unit/smoke (region-only, fail-closed direction).
2. Fullbattery-R5 post-M21 (E1/E2a re-census; expect drop from
   20,607; decides u15/u17/u18 narrowing + E2a-current).
3. FUZZDEC-R7 post-match-FAIL (0 wrap-class flips? zero new rows?
   same pools + frozen pair + pinned oracle).
4. M12-62879/80 re-probe (CLI rc vs byte-exactness; enc/fuzz lanes).
5. D-B7 positive boundary probe (audit #14, still owed).
6. Huffman-emit end-to-end cell + oracle cross-decode (audit #28).
7. A2 quiet-rig rerun + Linux LSan/ASan (still owed).
8. Q26 collision cell + F §2 MTF confirmatory vector (owed).

## Staleness traps avoided

- DIVERGENCE-R4 DUT = M16 build: E1/E2a counts are ceilings, not
  HEAD state. Post-M16 u15/u17 + M21 u18 narrow them; u19 pending.
- R6 null-delta does NOT mean u6p is behaviorally void: fuzz family
  holds no wrap-adjacent mutant (COMP-R6 forged vectors confirm lit
  leg live + match leg diverging). Different axes, no contradiction.
- u6p lane P1-P6 probes are forged-vector mechanism demos, not row
  replays — R6R1/R6R2 byte-stability is the row-level verdict.
- (a) 90/288 now M21-DUT; still says nothing about u12/u15/u17/u18
  (0/288 byte-change — shapes fire outside the matrix).
- R6R1/R6R2 == R5R1/R5R2 bytes is seed-stability proof, not new
  vectors. R6 added 0 rows in every bucket (removed 0 too).
- M12 "62880 accept" (CLI) vs R3 "62879+62880 reject" (in-process
  byte-exact) is a method tension, not a roundtrip reopen — window
  ≤80 inputs either way; re-probe decides.
- A5 WARN +13 (49->62/576) is all enc-side on identical bytes —
  shape-analysis overhead signature, not an emission change.

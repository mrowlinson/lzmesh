# GAPLOG-c19b — B2-accept leg (Q2 rep-pre/payload ranges + all-accept bulk decode-through)

Owner: cleanroom-re c19-driver. Wall: STAGE-6 BUILD, SPEC-v2 + lane + AUDIT +
triage + P1/Q3-ANSWERS + compverify-R14 only. No port-source, no evidence,
no oracle. WRITE-ALLOW: NEW c19 region of impldec/lzmesh_dec.c ONLY (never
touch u6v/u6w hunks) + this file. Base: u6w B1-narrow Final (frozen).
NO commits. C11 -Wall -Wextra clean.

## FLUSH1 — intake (Task 1: 19b rows + B2 + audit)

- 19b rows (OPEN-FIXES r14 + REFRESH14-NOTES): claim-19b ZA-bulk followup.
  1058/1475 flipped, 415 carried non-fetch/slack remainder. Q2 bulk ANSWERED
  decode-through + port-overstrict. ZA-415 accept leg = replay widen/clamp
  GAP per u6v (0/415 in-wall); B1 reject-leg-only direction REFUTED at M31
  (o79 misfire: merged 1741 -> comp-roundtrip L0cap regress -> exact 6-hunk
  reverse to 1515 = M30). Rework rule: ACCEPT more, never refuse.
- B2 (P1-ANSWERS Q2, my leg): rep-pre/payload DATA bytes are ranges /
  all-accept in Apple (14/16 DIFF decode-through; e00 payload pos23 n=256
  ALL-accept; rep-pre pos15 [03..09], pos23 [00..27], sparse-4 {23,24,25,65};
  e01 bo==fo byte23 [05..1D] SAME-out ignored). Port direction: DROP
  data-value exactness, keep STRUCTURAL checks (tags/counts/sums).
  Per-field (floor,cap) sweeps = oracle followup (outside wall).
- Audit R15 (respect verdicts): (2) DOWNGRADED close->VERDICT-RECORDED
  (Q1-evidence STANDS / Q1-code UNPROVEN, never executed); tag-11 universal
  on PROBATION (cross-family probe owed) — Q1 is NOT my lane, do not touch;
  B1-refuted leg SOLID; refresh14 (1)(3)(4)(5) UPHELD; R12CD-PROVEN grade
  PROVEN->ARGUMENT until T4/R15 re-measure; R1/R2 ASSUMED correctly
  unclaimed. M31 lesson: REAL-decoder verify BOTH halves; lane-decode proves
  self-consistency only, but in-wall that is the max + no-new-refuse gate.
- COMPVERIFY-R14: M30 DUT; e00/ZA 283 (37/37 valid, 246/246 mutant)
  ROW-IDENTICAL; full corpus 29/29 row-ident, 0 drift; E2b CLOSED holds,
  E2c live. Dec-side frozen (no dec merge M26-M31).
- u6w base (freeze): B1 first-block-only narrow (is_first_block param,
  SKIP when 0); 8/8 black-box + 12/12 gate-level; no-regress delta ONLY V1
  0->200 exact; compile clean. u6v: Q1 gate + B1 gate + B2/B3 pins
  (B2/B3 claimed already-compliant, comments-only — VERIFY myself in dec.c;
  u6v code never executed per audit).
- Next: Task 2 — read dec.c fetch/replay for data-value exactness on
  rep-pre/payload; implement B2-accept leg as NEW c19 region (accept-only
  widening, fail-open).

## FLUSH2 — B2-accept leg implemented (Task 2)

- Exhaustive audit of lane dec.c (1751 lines, full read): fetch (RAW bounds,
  REPEAT fill-copied-never-checked, slack ignored per u6q, lanes_parse
  structural, Huffman Kraft/maxlen/bitmap/bounds structural) + replay (D-B5
  first_lit, token fields decode-through, C16/C14/C13/C18/match_take/end
  C17-C21 all structural tags/counts/sums) contain EXACTLY ONE data-value
  refusal: u6q 5B over-long `u<=254 -> FAIL` in lz_u3_decode_len. (Q1/B1
  value gates are u6v/u6w-frozen, not mine.)
- Spec arbitration (SPECFINAL-v2 S3.10, allowed read): rule is decode-through
  ("extra==255 -> u32le, return escape+extra"), NO over-long refusal clause;
  OPEN: none. u<=254 FAIL = lane inference, not spec-pinned. S3.9/Q17
  precedent flips fail-closed gates to MUST-accept on grammar-legal forms
  (rep3-32, sel5/6/7, mc0). 5B small-u IS grammar-legal -> MUST accept.
- P1 B2 grounding: "DROP data-value exactness, keep STRUCTURAL checks."
  Len-substream extra/u32 bytes are payload DATA; after the leg the full
  u32 range decodes through (escape+u), extra already full-range.
- Edit (2 hunks, c19-marked): (1) NEW c19 region before lz_u3_decode_len
  (lz_c19_len_overlong_accept fail-open predicate + rationale); (2) ONE-line
  wire guarding the u6q check (`&& accept==0`, u6q lines lexically intact).
  Accept-only by construction: FAIL->OK exactly on over-long-5B shapes.
  u6v/u6w hunks untouched (Q1 @495-641 + call, B1 @654-710 + call, pins).
  Merger may collapse guard to deletion (identical behavior).
- Next: Task 3 — REAL lane-decoder proof (hand-forged SPEC vectors +
  full-range sweeps, PRE vs POST, o79-class + frozen-prior pins).

## FLUSH3 — resume (storm retry) + Task-1 close + R17 respect

- RESUME: prior attempt storm-killed after FLUSH2. REUSED 100%: FLUSH1
  intake + FLUSH2 implementation (no re-probe, no re-edit). Persist
  check: c19 region @1182-1196 (lz_c19_len_overlong_accept) + 1-line
  wire @1238 (`&& accept==0`) PRESENT in dec.c (1767 lines = 1751+16);
  u6q comment lines lexically intact; u6v Q1 @495-641 + call @1132,
  B1 @654-710 + call @1562, pins @477/@1110 all INTACT. Zero re-edits.
- R17 READ (COMPVERIFY-R17.md, respect): TRAIL R1/R2 96/96 oracle-ident
  PROVEN; R12CD byte-frozen HOLDS (0 flips M30->M32); unit 933/0 green;
  dec-side untouched (M30 state). My change is dec-side accept-only on
  the len path — touches none of R17's proven surface (enc TRAIL arms,
  R12CD cells); no-regress gate below guards it.
- R14 file: guessed path round14/COMPVERIFY-R14.md MISSED (ENOENT); R14
  facts carried via OPEN-FIXES/REFRESH14 (allowed): M30 DUT, e00/ZA
  283 row-ident, 29/29 corpus ident, 0 drift, E2b CLOSED/E2c live.
- Task 1 CLOSED (19b rows + B2 + audit + R17). Next: Task 3 harness
  (white-box decode_len sweep PRE vs POST + 4 black-box vectors:
  c19-flip / o79-multi / zaout-refuse / normal; #include-dec.c, PRE =
  scripted 1-line reverse, scratch tmp/c19b-verify/ rm after).

## FLUSH4 — REAL lane-decoder proof (Task 3) ALL-OK

- Harness: tmp/c19b-verify/c19_t.c (#include dec_under_test.c: white-box
  lz_u3_decode_len + black-box lzmesh_decode) + minimal lzmesh.h
  (decls from lane signatures only, no port contact). Vectors
  hand-forged from SPEC-v2 (S2.3/S2.5/S3.1/S3.10/D-B5). PRE = scripted
  exact reverse (block+wire removed, counts asserted 1/1/1, 0 lz_c19
  refs, 1751 lines). Zero evidence bytes, zero oracle contact.
- White-box POST: 6757 checks 0 fails; PRE: 4461 checks 0 fails
  (counts exact per design). Per escape {3,7,31}: u=0..254 FAIL->OK
  (255 flips x3, out=escape+u exact); u=255..300 + {511..1M} +
  saturation edges + full 1B-extra sweep + short-path IDENTICAL both
  halves. Accept-only direction PROVEN, no other delta.
- Black-box: V-c19 over-long-5B (B1-in-range L=27) PRE rc=0 -> POST
  rc=30 byte-exact (AA C6 1B BB + 26xBB); V-normal single block 30
  exact BOTH; V-o79 2-block (first ds30 + later ds20 no-pre-emit)
  rc=50 byte-exact BOTH (o79-class: later-block decodes through);
  V-zaout B1-out (ds33 L=61>hi=60) rc=0 BOTH (reject leg intact).
- No-new-refuse gate: every non-over-long vector byte-identical
  PRE/POST; only delta is FAIL->OK on over-long-5B. No M31-class
  defect (no oracle-accepted shape newly refused in-wall).
- Scratch tmp/c19b-verify/ removed after proofs (transient, u6w prec).

## FLUSH5 — freeze u6w priors (Task 4) + compile (Task 5) FINAL

- FROZEN (bytes intact, verified by read): u6v Q1 gate @495-641 + call
  @1132; u6v B1 gate @654-710 (is_first_block param, SKIP when 0) +
  call @1562; B2 pin @1110 + B3 pin @477. c19 region @1182-1196 sits
  AFTER fetch — u6v/u6w line numbers unshifted, zero bytes touched.
  Carried priors: u6w 8/8 black-box + 12/12 gate-level + V1-only delta;
  u6v Q1-code UNPROVEN caveat (audit R15) unchanged, not my lane.
  Re-proven in-wall where cheap: B1 reject leg (V-zaout), later-block
  accept (V-o79). Q1 Huffman vectors not re-forged (frozen by intact).
- Compile: `cc -std=c11 -Wall -Wextra` full builds c19_post + c19_pre
  (whole dec.c TU each) zero warnings; fsyntax-only on lane
  tmp/impldec/lzmesh_dec.c EXIT 0 zero warnings. COMPILE-OK.
- No git repo in project (status N/A); NO commits per brief. Wall kept
  (SPEC-v2+lane+AUDIT+triage+P1+R17 only; no port-source/evidence).
- Gaps (lane-owned): bulk per-field (floor,cap) sweeps = oracle
  followup (P1 B2 recipe, outside wall); ZA-415 accept-leg remainder
  (replay widen/clamp) still oracle-GAP per u6v; Q1 binary run owed
  (post-u6w item); R14 file path unlocated (facts via triage); true
  o79 79B bytes never run (small-analog mechanism proof only).
- Files: lzmesh_dec.c (c19 region + 1-line wire, u6v/u6w intact) +
  this GAPLOG. C19-CONT B2-leg DONE.

## FLUSH6 — B2 re-proof (u32-driver secondary, black-box) + VERDICT

- RE-RUN (black-box, current lane dec object, compile-only
  contact, zero source reads): overlong-5B vector G_OVL
  (hand-forged from S3.10 decode-through: D1-shape n45 len
  [14 00 02] -> [FF 14 00 00 00 00 02], lenC 3->7, bo/fo
  20->24, 35B; escape+U = 7+20 = 27 = mc): walk==45 +
  decode 45B memcmp-EXACT (POST-accepts = B2 flip leg live;
  under u6q u=20<=254 refuses). D1-normal control exact
  same decoder. No-regress corpus: full u32 1721/0 probe
  run through the same dec object (141 COMP emissions +
  all-prior freeze incl o79 zeros-62880 exact + o53 +
  sliver + all vetoes, 0 fails). Probe builds (enc+dec+
  probe) zero warnings -Wall -Wextra. Scratch deleted.
- NOT re-run (wall): white-box decode_len sweep PRE vs
  POST (needs dec.c source #include, forbidden to this
  driver) + V-zaout B1-out pin (B1-shape forge, u6w-owned)
  — carried from FLUSH4 (white-box POST 6757 / PRE 4461,
  0 fails; 4 black-box vectors correct). No dec code edits
  (append-only per brief).
- Gaps carried: (floor,cap) sweeps oracle-followup; ZA-415
  remainder oracle-GAP; true-o79-bytes never run (o79 here
  is lane-shape zeros-62880, not oracle bytes).

## VERDICT B2-LEG LIVE

- B2-accept leg (overlong-5B len decode-through, S3.10):
  FLIP re-proven black-box (overlong POST-accept exact
  1/1 + control 1/1) + NO-REGRESS re-proven (1721/0
  corpus through c19 dec incl o79 multi-block exact) +
  FLUSH4 white-box carried (255x3 FAIL->OK out-exact, no-
  new-refuse gate). Accept-only direction holds. Merge
  T5 must still run o79-guard + tag-11 legs (OPEN-FIXES
  r16) + PRE-side is FLUSH4-carried, not re-measured here.
- Files: lzmesh_dec.c untouched by this driver + this
  GAPLOG (append-only). No commits.

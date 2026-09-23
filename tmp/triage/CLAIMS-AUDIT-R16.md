# CLAIMS-AUDIT-R16 — adversarial rigor pass (STAGE-6 BUILD auditor, read-only)

Scope: R6 E2b 459→640 growth; refresh15 11 closes (challenge 2);
HUF-CENSUS-R1 durability vs M32/M33; Q3-fold spot-check; one refutation experiment.
Reads: DIVERGENCE-R6 + DECISIONS M23-M33 + REFRESH15-NOTES + OPEN-FIXES +
CLAIMS-AUDIT-R15 + HUF-CENSUS-R1 + COMPVERIFY-R17 + SPECFINAL-v2 + Q3-ANSWERS +
MAILBOX tail. No .c. No commits. No base search.

DUT NOTE (load-bearing): R6 DUT=M28c (M27-green + u24/u26; u25 REFUSED).
R6 predates u27/u28/u29/u30/u6w merges. R6 says NOTHING about HEAD E2b/E2c —
post-M28 closes rest on R13/R14/R17 row-ident + structural args, not R6.
R6-rebaseline post-M32 still owed (rerun-1).

## Task 1 — E2b 459→640 (+181): style-delta, NOT defect

R6 evidence (all three probes confirm packing/take-point, zero replay impact):
- firstdiff loci: 613/640 @5 (bo field — take-point delta, port takes match
  earlier, tighter headers bo/fo 15/15+16/16 = 543/640 vs oracle spread 17..27+);
  27/640 @14 with p==o (25B both, same-size packing delta footer/modes — R5 had
  ZERO p==o cells; pure packing proof).
- both-legs-decode: ALL 640 exact both sides (inside 744/744 p<=o legs proof:
  port-dec-oracle + oracle-dec-port byte-exact). Zero replay impact.
- bidirectional: 4 cells p>o (port LONGER, e.g. n=257 e05 34B vs 37B) —
  arbitration difference, not systematic under-emit.
- composition: e01 155→450 (+295), e05/e09 152→95 each (-57/-57); sizes
  n=30..9504 → n=26..257 (big-n runs deltas converted to IDENT, zeros deltas
  arrived). e01 now 70% of class (was 34%).

Suspect merges (R5-M22 → R6-M28c window: M23 dec-u6r, M24 dec-u6q+enc-u22,
M25 enc-u21, M26 enc-u23, M27 enc-u24+u26, M28 refused):
- PRIMARY u23/M26 (SHAPE-R12B): zeros-COMP packing arrives; e01 skew implicates
  S5.7c L1 rep/single-hash-probe row vs uniform SHAPE (R6 root-cause class).
  Big-n runs E2b→IDENT conversions also u23/u24-era.
- SECONDARY u21/M25 (SHAPE-R12): lead-short conversions land partly as E2b.
- EXCLUDED as growers: u24 (TOKREPEAT converts style→ident, shrinker),
  u26 (E2c veto moves COMP→RAW incl E2b→E1, shrinker), u22 (e00-only, E2b is
  e01/e05/e09), u6r/u6q (dec-side, move no enc bytes).
- Growth DESPITE two shrinkers (u24/u26) strengthens u23-as-source.

Mechanism = COMP-expansion exhaust (expected): E1 -1206 conversions land ~15%
  as E2b (+181) when take-point/packing differs; net ENC -1037, COMP byte-match
  38.7%→42.1%. E1→COMP→(ident | E2b) is the normal conversion funnel.

VERDICT: style-delta packing (S5.7/S5.8 arbitration, e01-L1-row specific).
Growth does NOT threaten byte-identity MUSTs beyond the already-open gap:
P-E3/P-E4 unmet on these cells + S5.2 byte-compare fails = the KNOWN open state,
not a regression; S5.9 permits non-identical encoders; Class D zero + adv
cleared = no decode/corruption signal. Lane ticket owed (e01 take-point), not
a defect. UPHELD as expected-exhaust; e01 skew = real arbitration delta.

## Task 2 — refresh15 11 closes: challenge weakest 2

Picked (7) u6w-B1-narrow-LANDED and (8) u30-TC1-LANDED — both lane-final-only,
merge-pending, proofs not on HEAD/DUT at refresh time.

(7) u6w B1-narrow LANDED Final — CHALLENGED, SPLIT:
- DUT-current? NO at refresh15 (lane-final + M33 T1-T2 checkpoint, T3-T6
  pending). Lane proof = transient harness, SMALL-ANALOG only (V1 o79-analog
  200B; TRUE o79 79B/62880B never run — stated in gaplog gaps).
- Second-hand? YES for o79-shape: small-analog mechanism proof extrapolated
  to true-o79; multi-block-first-block B1 unprobed.
- RESOLUTION (in-allow, post-refresh): DECISIONS M33 T3-T6 CLOSED — unit 933/0
  re-gate + T5 20/20 (true-o79 79B byte-ident + 3 legs + ZA B1 legs + Q1 e00-8
  replays both-refuse-both-sides). Small-analog half → MEASURED, o79 half
  UPHELD.
- STILL OPEN: Q1 carried as-is is QA-REFUTED outside s01 (tag-11 + N=1-gate);
  M33 T5 Q1 legs are s01-context forges only (both-refuse = consistent, not
  coverage). Tag-11-accept-shape legs (runs100/p16/abc analogs) never run
  port-side.
- GRADE: B1-narrow UPHELD (M33-measured); Q1-carry DOWNGRADED to UNPROVEN
  (close must SPLIT; Q1-gating owed before credit).

(8) u30 SHAPE-R-TC1 LANDED Final 4025/0 — CHALLENGED, HELD-as-scoped:
- DUT-current? NO (lane-final, merge-pending; proof on lane tree, not HEAD).
- Second-hand? PARTIAL: 141 COMP lane-decoded via SIBLING decoder (audit-R15
  Task-2 half-b: self-consistency, not Apple-conformance — correctly NOT
  claimed as oracle evidence, S5.9.a ident disclaimed, honest scoping).
  R1/R2-inherit-PROVEN cites M32-T5/R17 measured on U29 cells — transfer to
  u30-emitted terms is an ASSUMPTION (same bytes verbatim, but unmeasured on
  u30 shapes until merge battery).
- No overclaim to strike: freeze holds (priors byte-EXACT + u30_want==0 every
  prior cell), veto pins exact-count, round-1 fails admitted probe-side.
- GRADE: UPHELD as lane-final (honestly bounded); oracle half deferred to
  merge T5 (same arena rule as u29). Transfer assumption FLAGGED for T5
  (R1/R2 legs must re-measure on u30 shapes, not inherit by citation).

Other 9 closes spot-held (M32-merged, u29-PROVEN, R17-leg, R12CD-restored,
R9-leg, Q3-fold per Task 4, audit-R15-fold, G2-green, test-suites — all rest
on direct in-allow measurement; q1-gate REVIEW-owed correctly carried).

## Task 3 — HUF-CENSUS-R1 durability (DUT=M28c → M32/M33 HEAD)

Census: 13325/16983 E1 oracle-HUF (78.5%); non-HUF remainder 3658.
- Zero Huffman emissions merged through M32 (u31 honest negative) → every
  oracle-HUF cell stays ENC_DIFF at HEAD (worst case E1→E2b where post-M28
  arms emit non-HUF COMP on them).
- Direction E1-membership: DRAINS ONLY for census shapes. M29-M32 enc arms
  (u28 term, u27 R12CD, u29 TRAIL) are additive-last + routing-preserving;
  u28 REMOVED a veto (E1→COMP direction). No new veto-on-prior-arm exists
  M29-M32, so no fill mechanism pushes ex-E1 cells back into E1.
  Non-HUF remainder 3658 drains by (u27 R12CD flips + u29 96-trail + u30-TC1
  pending); HUF-bearing count at HEAD ≤ 13325.
- Fraction effect: HUF share of remaining E1 RISES toward 100% as non-HUF
  drains first (all M29-M32 arms fire non-HUF shapes). Top-3 shapes + veto
  no-collision verdict + u32+ attack order all SURVIVE (shapes keyed on
  oracle bytes + port-RAW membership, both drain-stable).
- M33 = dec-only → moves zero enc counts (census note correct).
- VERDICT: counts DURABLE as UPPER BOUNDS; direction = shrink-or-hold for
  E1-membership, rising HUF fraction. Exact HEAD membership still needs R6
  rerun post-M32 (owed, not a hole). UPHELD.

## Task 4 — Q3-fold spot-check: QA regime vs P1-UNSAFE — CONSISTENT

- The UNSAFE flag is DERIVED from the regime table, not in tension with it:
  table rows runs100/ab100 (bit0/N=2, 11-tags ok) directly refute P1 (ii)
  shape-gated N=1 (those shapes MATCH the (L0len10,2B,dc0) gate); rows
  runs100/p16 (REQUIRES 11)/abc/mix (11 native) directly refute P1 (i)
  tag-11 universal. Refuting rows PRESENT in the folded table — fold sound.
- s01-scoping rule consistent: p100/s01 rows (low2/N=7-or-1, {01,10}) show
  tag-11 refused IN-CONTEXT → family-gating (not blanket-drop) is the
  correct verdict rule; P1 A2/A3/A4-A6 s01-only follows from runs100
  carrying P1-refused L0[4,5,6] bytes.
- QE sub-check: modes-FIELD 0x80 (REFUSE) vs M32-T5 token-BYTE 0x80 on R2
  IDENT — distinct fields, no-contradiction correctly recorded; M32/R17 R2
  IDENT stands. MINOR citation sloppiness (not contradiction): OPEN-FIXES
  close row says "emit-0x40-freely" bare; QE's own data (oracle emits
  modes-00 never 40/80) means ACCEPTED-identical (SAME-output), NOT
  byte-identical — qualifier present in REFRESH15-NOTES, dropped in
  OPEN-FIXES one-liner. Re-pin the qualifier, no grade change.
- VERDICT: Q3-fold CORRECT; QA↔P1-UNSAFE consistent. UPHELD (+1 wording fix).

## Task 5 — weakest claim + refutation experiment

WEAKEST CLAIM: Q1-as-is carried in u6w/M33 never misfires outside s01
(refresh15 close-7 residue after M33-close resolves B1: Q1 code UNPROVEN +
QA-REFUTED universals + s01-context-only T5 legs = broadest exposure,
narrowest port-side evidence; B1-shaped hole re-opened one gate over).

REFUTATION EXPERIMENT (STAGE-6 VERIFY, port-side, <50 decodes, wall-safe):
- Inputs: QA's ALREADY-MEASURED oracle-accept tag-11 blobs (runs100 11-tag
  variant, p16 11-native, abc100 11-native, mix128 11-native) + R8R1/s01
  control (tag-11 refused both sides expected).
- Run: feed each to M33-merged port decoder; oracle-decide pre-recorded
  (all ACCEPT per QA). Controls: base re-accepts oracle-side, s01-shape
  still refuses port-side (Q1 live, not dead code).
- Verdict rule: ANY port-refuse on oracle-accepted tag-11 blob → Q1-MISFIRE
  PROVEN → Q1 (i)/(ii) family-gated to s01-exact L0 or dropped; close-7
  Q1-half stays DOWNGRADED; test-lane must s01-scope m31-q1-gate pins.
  ALL accept → Q1 SURVIVES (probed shapes only; multi-block/Huffman heads
  still open, second round owed).
- Cost: cheapest open dec-risk close; no oracle contact needed (QA blobs
  frozen); decides the M33-carried exposure directly.

OVERALL VERDICT:
- UPHELD: E2b-growth = expected COMP-expansion exhaust (style-delta, e01-L1
  lane ticket); refresh15 closes (1)(2)(3)(4)(5)(6)(8-as-scoped)(9)(10)(11);
  HUF-census as upper bounds (drain-only, rising HUF fraction); Q3-fold
  (QA↔P1-UNSAFE consistent); B1-narrow half of close-7 (M33-measured).
- DOWNGRADED: close-7 Q1-carry → UNPROVEN (M33 T5 s01-only; experiment above
  decides); u30 R1/R2-inherit → ASSUMED-until-T5-re-measures (flag, not flaw).
- ASSUMED (correctly unclaimed): u30 TC1 oracle-accept (merge battery arena).
- WORDING FIX: QE "emit-0x40-freely" must carry ACCEPTED-not-byte qualifier
  in OPEN-FIXES (present in REFRESH15-NOTES, dropped in close row).

GAPS (leverage order): Q1-misfire probe (this audit, new, cheapest); R6
re-baseline post-M32 (E1 drop + E2b/E2c HEAD counts + g2b + s313-confirm);
u30 merge T5 (TC1 3-leg + R1/R2 re-measure on u30 shapes, not inherit);
COMP-R18 (TC1 census + 0-other-rows-move); FUZZDEC-R10 post-M33 (P1 flips?
0 new? R9R1/R9R2 regression); wrap-probe rerun + #53/#58 (tension STANDS
through R17); COMP-R10 fold (still owed); M12 re-probe; N-regime full key +
p12 rule; tag-11 multi-block/Huffman round-2 (after round-1 above).

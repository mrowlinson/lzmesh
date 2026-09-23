# CLAIMS-AUDIT-R15 — adversarial rigor pass (STAGE-6 BUILD auditor, read-only)

Scope: E2b/E2c closed-set vs u29; u29 7/7+219/219; refresh14 7 closes;
R12CD durability vs u29-merged port; one refutation experiment.
Reads: tmp/specfinal, tmp/triage, tmp/compverify, tmp/fullbattery,
tmp/fuzzdec(cited via mailbox), tmp/queryprobe, tmp/implenc+tmp/impldec
GAPLOGs (text only), tmp/portrepo DECISIONS.md, MAILBOX.md, FINDINGS.md(tail refs).
No .c. No commits. M32 T3-T6 PENDING at audit time (storm checkpoint).

## Task 1 — E2b-459 + E2c-120 closed-set vs u29 (R5 + M32)

R5 ground (DIVERGENCE-R5.md, M22 DUT, 18768 = 18189+0+459+120, decode-0):
- E2b (459): ENC_DIFF both-COMP packing delta (port tighter headers,
  take-point delta, firstdiff@5 bo). Both-sides decode exact.
- E2c (120): ENC_DIFF port-COMP-where-Apple-RAW (superset below TIER
  gates, firstdiff@0). Both-sides decode exact.
- E2b RESOLVED via u28 (M29 145/145 + R13 3-leg + R14 row-ident hold);
  E2c veto live + veto-removal flips ident (R14 E2C.txt: 173/173
  flip-ident, VETOEXACT 173/173, keptident 143/143).

Does u29 SHAPE-R-TRAIL change E2b/E2c counts? NO — structural:
- E2b cells are already port-COMP via prior SHAPE-R arms. u29 want-arm
  is LAST (u12..u27->u29) + seam else-route: only all-prior-0 inputs
  reach u29_emit. E2b cells unreachable by construction.
- Terminator region (u25/u28 SHAPE-R-TERM) untouched, zero edits;
  u29 disjointness probed both directions (priors==0 on all 408 sweep
  cells; u29_want==0 on EVERY prior golden incl u28n39/u27A1/B).
- E2c: port-COMP shapes likewise fire prior arms first (unreachable);
  and u29 enforces comp_keep TIER-1+2+Q18 + trivial HUF->0, so it
  cannot mint new below-gate COMP on shapes it does reach. Only
  residual: E1->new-E2c reclassification IF comp_keep mismatches Apple
  gates on trailing-short shapes — shared u19-call-shape gate, already
  trusted elsewhere; measurable at R6 (owed, not a hole in the claim).

R1/R2 legs proven-accept or assumed? ASSUMED (both; R1 stronger gap).
- No Q3 covers terminator acceptance: spec Q3 = dec-u2/u3b lane layout
  in [bo,fo)->S3.3 (decoder layout, irrelevant); P1 has Q1+Q2 only;
  zero queryprobe terminator-acceptance probes (0x40 hits are Q1-A2
  L0[4] sweep values, unrelated).
- RSW2 "R2 (32,R) 7/7 ident" = r2-R3..R9 (R=3..9, u28 range) — NOT R==2.
  R13 RSWEEP likewise R3..R9 (R9 = U25-HUF fail-safe). No R==1/R==2
  oracle cell anywhere in R13/R14 data.
- U21-LIT2 (CONFIRMED R9) is a DIFFERENT construction (non-first lit2
  singleton absorb, GAPLOG-u21 L47-50) — supports the S5.9.a
  label-and-let-merge-decide POSTURE, not u29's separate 0x40/0x80
  terminator tokens. No transfer.
- R2 (0x80): formula+class AGREE (S5.3.a "2:80") — weak assumption.
  R1 (0x40): formula vs "lit+40" class wording AMBIGUOUS — double
  labeled U29-R1ABS + U29-CLASS, merge-decides. Correctly NOT claimed.
- Oracle-accepts for all 240 u29 emissions is DERIVED (canonical COMP +
  S1.4 shared decoder + lane-decode exact), never oracle-measured.
  Decides at M32 T5 / COMP-R15 (both owed).

TASK-1 VERDICT: closed-set-untouched UPHELD (structural + lane-proven);
R1/R2 accept ASSUMED (explicitly labeled, correctly unclaimed).

## Task 2 — u29 7/7 pins + 219/219 sweep (lane-decoded black-box)

Claim (GAPLOG-u29 VERDICT): 7/7 golden pins (T1-T5,T0,T9, hand-derived
full-golden memcmp x e01/e05/e09) + 219/219 sweep flips (408 cells:
219 flip / 51 TIER-veto / 138 shape-veto) lane-decoded exact
(ret==n + memcmp) via sibling dec-lane object, compile-only contact,
ZERO source reads; 5439/0 lane checks; C11 -Wall -Wextra clean;
byte-identity NOT claimed (S5.9.a). Probe scratch deleted after.

Adequate per M31 lesson? SPLIT — adequate as lane-final, inadequate
as oracle evidence (and correctly not offered as such):
- M31 lesson half (a) REAL-decoder verify (not code reasoning): MET.
  u29 linked a real decoder object black-box (M28 lesson), 240 COMP
  emissions decoded exact. Exceeds u6v (code-level-only e00-8 map,
  never ran on binary). Plus spec-pinned independent legs: framing,
  C4-C6, TIER-1+2, footer, bo-identity, walk==n, determinism, cap
  (need-1)->0 + cap(need)->need, V-TIER1 relation pin ([A12,X1],
  u27-probe-bug lesson applied), T0 lenC==0 count0-RAW pin.
- M31 lesson half (b) BOTH SIDES incl oracle-cross: NOT MET at lane
  (by wall design — lane cannot touch oracle; merge decides). The
  sibling decoder shares the port-family spec reading (S1.4 replay,
  S4.4 truncation, S5.3.a formula). Lane-decode-exact therefore
  proves SELF-CONSISTENCY, not Apple-conformance. B1-misfire shape:
  model passes own checks, oracle disagrees. u29's R1/R2 + overhang
  truncation + litc accounting are exactly the shared-model joints.
- Scoping is honest: DERIVED oracle-accepts labeled as derived;
  U29-R1ABS/U29-CLASS merge-decides; ident explicitly disclaimed.
  Round-1 3 fails admitted as probe-side golden bug (0x12-vs-0x0c),
  zero code touched. No overclaim to strike.
- GAP: M32 T3-T6 PENDING = u29-merged tree currently UNGATED. Any
  claim citing post-u29 port behavior (unit green, smoke, T5 legs)
  is premature until T4/T5 run. The designed oracle check (M32 T5
  3-leg: self + port-dec-oracle + oracle-dec-port) is the load-
  bearing wall and it is not yet built.

What would refute it (ordered by severity):
1. M32 T5: oracle-dec-port rc=10 on R==1 emission -> refutes DERIVED
   accepts for R1; U29-R1ABS resolves to absorb/veto. (Expected-
   possible; labeled.)
2. Same on R==2 0x80 -> refutes R2; worse (formula+class agreed).
3. Oracle decodes u29 bytes to DIFFERENT bytes (S4.4 truncation /
   overhang model wrong) -> refutes framing model; worst case
   (silent wrong-output, not fail-safe refusal).
4. M32 T4 unit regression (M31-T4 shape, e.g. comp-roundtrip) ->
   refutes byte-freeze/disjointness; wholesale-cp risk.
5. COMP-R15: any non-TRAIL row moves -> refutes routing-last
   disjointness (u29==0-on-priors was lane-proven, port must hold).
6. Missed flips (Apple COMP where u29 vetoes) -> completeness only,
   fail-safe direction; refutes nothing about correctness.

TASK-2 VERDICT: UPHELD as scoped (lane-final gate, honestly bounded);
oracle half explicitly deferred — M32 T5 is the refutation arena.

## Task 3 — refresh14 7 closes (challenge the SPLIT-verdict Q1-stand)

The 7 (REFRESH14-NOTES Counts): (1) M31 CLOSED-REFUSED u6v-dec;
(2) u6v SPLIT-VERDICT B1-refuted/Q1-unrefuted/B2-B3-stand; (3) COMP-R14
R12CD-CONFIRMED; (4) u27 compverify-grade PROVEN; (5) m26-3pin +
m21-wrap CLOSED-FIXED; (6) gate GREEN 869/0; (7) u29 PROGRESSED wiring.

Challenge on (2): is code-level-only Q1 strong enough to STAND? NO —
as a CODE claim it is unproven; as an EVIDENCE verdict it stands.
Split it the way the notes half-do but the "closes" framing overstates:
- Q1 gate (A1 exactly-N + tag-11 refuse + A2-A6) NEVER EXECUTED (M31
  T6: e00/ZA binary proof NOT RUN, blocked by refusal). The 8/8 map
  is author-traced through untested code. Code-level maps cannot
  catch implementation bugs — cf. u29's own round-1 golden bug
  (0x12-vs-0x0c), caught only BY RUNNING. "Unrefuted" here means
  "no counterexample observed" where nothing ran — vacuous-true.
- Same-author shape-gating risk after B1: B1 PROVES the author's
  single-block-evidence -> gate judgment misfired once (arm matched
  oracle-accepted multi-block later-block layouts). Q1 comes from
  the same author, same P1 single-block e00 evidence bound. Two
  ungated breadths: (i) tag-11 refuse is shape-UNGATED ("all
  heads", P1 SAFE (i) — "TRUE Apple MUST" from e00-family
  ~40 sweeps); any oracle-accepted shape with tag-11 heads
  (multi-block L0, Huffman, other families) misfires exactly like
  B1. (ii) T-trigger scans lane-head bytes incl later-block heads;
  first-block scoping (the u6w fix for B1) was NOT applied to Q1 —
  u6w FLUSH1 "keeps Q1 as-is". Multi-block exposure unexamined.
- What genuinely STANDS: P1-ANSWERS Q1 evidence (oracle-grade, ~15k
  decodes, 8/8 rows explained, (ii)+(iii) close 8/8). That is
  refusal-proof: B1's refutation touches none of it (Q1 skips
  no-Huffman o79 shapes; disjoint triggers).
- B2/B3 "stand": fair but vacuous (zero behavior delta = zero new
  evidence; nothing changed, nothing to refute). Non-claim, fine.
- B1-refuted leg: SOLID (transient probe, oracle rc=0 BYTE-EXACT vs
  port rc=10, controls pass, exact 6-hunk reverse). Note: proof is
  DECISIONS-text-only (probe rm after, zero files kept) — acceptable
  per M17/M28 precedent; o79-leg guard (rerun owed) re-checks it.

Other closes graded:
- (1) CLOSED-REFUSED: UPHELD (1741->1515, 0 u6v refs, gates match;
  byte-identity-to-pre-merge honestly noted unprovable w/o VCS).
- (3) R12CD-CONFIRMED: UPHELD (15/15 pins PHEX, 185/185 flips
  accepted, 987/987 frozen, 29/29 row-ident, 0 crash/nondet;
  independent of M30 merge proof).
- (4) u27 compverify-grade: UPHELD (follows from (3); #69 PROVEN-ready).
- (5) m26/m21 pins FIXED: UPHELD test-side (repin validity rests on
  M30 T5 oracle-identical COMP30 proof; zero code risk).
- (6) 869/0 GREEN: UPHELD at M31-close; TEMPORALLY STALE now (M32
  wholesale unmeasured, DUT moved). Caveat, not flaw.
- (7) u29 PROGRESSED: UNDERSTATED-stale in good direction (u29 since
  reached Final + M32-T2 merged). Refresh14's "held non-final /
  never cite TRAIL as live" trap lines need re-pin: code merged,
  gates pending.

TASK-3 VERDICT: (1)(3)(4)(5) UPHELD; (6) UPHELD-with-staleness;
(7) UPHELD-but-stale-understated; (2) DOWNGRADED close->VERDICT-
RECORDED: Q1-EVIDENCE STANDS (oracle-grade), Q1-CODE UNPROVEN
(never executed + B1-shaped multi-block/tag-11 exposure + u6w
keeps-Q1-as-is carries the challenge forward).

## Task 4 — R12CD-PROVEN durability vs u29-merged port

Question: R14 ran DUT=M30 (pre-u29). M32 merged u29 enc wholesale
(T2 cmp-identical 4649 lines, zero merge edits; T3-T6 PENDING).
Does R12CD-PROVEN still describe HEAD?

Decode-side unaffected: CONFIRMED structurally. M32 was ENC-ONLY:
port-vs-lane dec diff EXACTLY the 6 M31-known u6v hunks + 1 M23
comment; 0 u6v refs in port; dec file (1515 lines) literally
untouched. All decode legs (self, cross, e00/ZA frozen rows)
are file-identical -> behavior-identical. No measurement needed
for old bytes; new surface (decoding u29's own emissions) below.

Enc-side (R12CD cells) durability: ARGUMENT-GRADE, measurement owed.
- Routing-last: R12CD shapes (u27 last-long) fire the u27 arm before
  u29 is ever evaluated (C short-circuit preserved, prior arms
  verbatim); u29==0 on u27 goldens lane-proven (A1n33 27B 0x08 +
  Bn35 30B memcmp x3 + legs). R14 pins/flips/frozen should
  re-measure identically.
- Merge hygiene: pre-diff EXACTLY 8 u29 hunk headers, u27/u28 bytes
  intact both sides, lanes stable at merge (enc 10:58:21). Wholesale
  cp risk confined to T3/T4 detection (pending).
- C-level interaction surface: appended section + fwd decls + arm
  reorder-terminal + seam route. Behavior change for prior-firing
  inputs requires impure arms or UB (order preserved; u29 evaluated
  only when priors false). T3 zero-warning + T4 unit catch it —
  PENDING, tree ungated.
- Unit-gate coverage gap: u27 Task-3 pins were "now pin-able" (R14
  residual), not confirmed landed; R12CD durability in `make unit`
  rests on m26-shaper12b 24/0 + roundtrip breadth, not direct u27
  pins. COMP-R15 re-census (0-other-rows-move) is the designed
  durability proof — owed.

New-surface bonus (accept-direction implication): u29's 240 emissions
were lane-decoded by the sibling decoder that INCLUDES the refuted
u6v gates (lane = port dec + 6 refuse-only hunks; B1 as-landed adds
refusal only, R8R2-widen GAP unimplemented; Q1 adds refusal only;
B2/B3 zero delta). Lane-dec-accept ⟹ port-dec-accept (port refuses
a subset). So u29 self-decode on port is implied fail-safe — UNLESS
a u6v gate WIDENS acceptance anywhere (none per u6v FLUSH2-4).
M32 T5 still must measure it (implication is not a run).

TASK-4 VERDICT: durability reasoning UPHELD (enc additive-last + dec
untouched + u27-intact + stricter-decoder implication); grade drops
PROVEN->ARGUMENT until M32 T4 re-gates and COMP-R15 re-censuses.
R14-as-history is immutable; R14-as-description-of-HEAD is pending.

## Task 5 — weakest claim + refutation experiment + verdict

WEAKEST CLAIM: P1 SAFE (i) tag-11 universal refuse ("tag-11 NEVER
accepted anywhere", "still a TRUE Apple MUST") as consumed by u6v-Q1
(shape-UNGATED, all heads) and carried into u6w (keeps Q1 as-is).
- Why weakest: broadest scope (every head, every shape family) from
  the narrowest evidence (e00 R8R1-family ~40 head-sweeps, hist[3]=0).
  B1 died on exactly this shape (single-block evidence -> gate with
  wider exposure). Q1 never executed, so the universal never even met
  a multi-block L0 head, a Huffman head, or a periodic head. u6w
  narrows B1 to first-block but leaves Q1 untouched — the B1-shaped
  hole re-opens one gate over. A single oracle-accepted tag-11 head
  anywhere outside e00 refutes it and forces Q1 family-gating.
- Runner-up (NOT picked): u29 R1 DERIVED-accepts — weaker as fact,
  but already labeled merge-decides with its arena (M32 T5) built.
  Tag-11 has no arena and rides inside a "stand".

REFUTATION EXPERIMENT (STAGE-6 VERIFY, oracle-harness only, wall-safe):
- Pass 0 (zero-cost): scan captured oracle COMP hex (R13/R14 ohex rows,
  queryprobe bases, bandext kept-COMP) for lane-head bytes low2==3.
  Any hit on an oracle-ACCEPTED stream = instant refutation, stop.
- Pass 1 (forge, <100 decodes): 3+ oracle-accepted COMP bases from
  OUTSIDE e00-single-block (multi-block L0 e00 o79-shape; Huffman run
  e09; periodic e05): single-byte transplant one lane-head low2->11
  (P1 transplant precedent), 4 high-bit variants x first/mid/last
  head; oracle dec each. Controls: base re-accepts, revert re-
  accepts, tag-00/01/10 same-head accept-set (res_q1_active style).
- Verdict rule: ANY tag-11 accept -> UNIVERSAL REFUTED -> Q1 rule (i)
  family-gated to 09-led e00 (or dropped); Q1-stand downgraded again;
  u6w must gate Q1 before merge. ALL refuse -> universal SURVIVES
  (probed families only, not proven). Cost: cheapest dec-risk close
  after Adv-s313; no port contact.

OVERALL VERDICT:
- UPHELD: E2b/E2c-untouched-by-u29 (structural); u29 7/7+219/219 as
  lane-final (honestly scoped); refresh14 closes (1)(3)(4)(5);
  R12CD-durability reasoning; B1-refuted leg; P1 Q1/Q2 evidence.
- DOWNGRADED: refresh14 (2) close->VERDICT-RECORDED (Q1-evidence
  STANDS / Q1-code UNPROVEN); (6) temporally stale (M32 unmeasured);
  (7) stale-understated (u29 Final+merged); R12CD-PROVEN grade
  PROVEN->ARGUMENT until T4/R15 re-measure; tag-11 universal to
  PROBATION (experiment above decides).
- ASSUMED (correctly unclaimed): R1/R2 oracle-accept (no Q3 covers
  it — spec Q3 is decoder lane layout; P1 has Q1/Q2 only).

GAPS (owed, in leverage order): M32 T3-T6 (ungated tree — everything
post-u29 rides it); tag-11 cross-family probe (this audit, new);
M32 T5 R1/R2 oracle legs; COMP-R15 (TRAIL census + 0-other-rows-move
+ R12CD re-census); R6 re-baseline (E1 drop + E2b/E2c counts + g2b);
u27 Task-3 pins land-confirm; Q1 binary run (post-u6w); FUZZDEC-R9;
Adv-s313 re-probe; wrap-probe + #53/#58; COMP-R10 fold; M12 re-probe;
N-rule OPEN (p100 N=7); S3.3.d narrow forge (low value).

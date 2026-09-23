# DEF2-CERT-R1 — DEF-2 apply-lane acceptance cert (VERDICT-R37 flip)

Date: 2026-09-18. Lane: spec-apply-R1. Reads: VERDICT-R37.md full
+ SPECFINAL-v3.md full + U34-Q26-LOG.md full + MAILBOX.md tail
(REFRESH111..114 rows; file ends L5118; no DEF-2-new info beyond
R37's R113-row intake). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. No commits.

## 1. Decision applied

DEF-2 FLIPPED per VERDICT-R37 §3: SELECT row (a) [few-token emit
gate tc<=2, B-TAB (7,6)->32 (7,7)->96 (9,4/5/6)->8 (9,7)->72,
locus-free] + REJECT row (b) [distc==0-alone universal] +
LOCUS-RULE [pure function of (lastL,k)+gate] + BAND-PROBABLE
[3..7+nff, tension-flagged] + (10,k)-UNTESTED-FAIL-CLOSED.
U3/GATE-OPEN -> RESOLVED; R-058 -> CLOSED. Definition-gate flip,
never a G-flip (11/21 count unchanged).

## 2. Flip bar (quoted from v3 — R37 §1, R36-blocker-1 CLOSED)

S5.6 L589-604 (v3): "Rule: S5.6.b pads-zero is REFUTED. RULE-PAD1:
for k=8L-C>0, pad bit 0 ... MUST be 1 iff lane suffix-assigned
((distc>=8) OR (lane<distc)), else 0 ... RULE-PADHI (L00 path):
remaining pad bits follow B-TAB(lastL,k): (7,6)->32 (7,7)->96
(9,4/5/6)->8 (9,7)->72 (10,4/5)->8 (10,6/7)->40 ... OPEN (MINOR
U3/GATE): B-hi gate = L00-path XOR distc=0 unresolved (non-L00
distc=0 unobserved anywhere). Implementer: gate on L00 path; run
the U3 discriminator (non-L00 distc=0 hunt) before claiming
generality."
R-058 L1087 (v3): "R-058 [MINOR/M]: non-L00 distc=0 discriminator
(pads gate)."
Bar (R37 verdict-grade paraphrase): U3/GATE flips iff (i) U3
discriminator RUN with pads==B-TAB-vs-0 comparison reached; (ii)
row-(a) SELECT rides >=500-scale zero-miss emit-path evidence;
(iii) row-(b) universal REFUTED; (iv) every open edge
dispositioned INSIDE certified scope (SELECT vs PROBABLE vs
UNTESTED-fail-closed). All four MET per R37 §3 bar-check.

## 3. Q23->Q27 chain provenance (via R37 §2 DIRECT grades)

- Q23: row-(a)-SELECTABLE (8/8 tc1 B-exact) + row-(b)-REFUTED-
  universal (11/12 non-emit) + comparison-REACHED (1B/4zero/7small)
  + 67 refutation shapes + f37-lone-emit-owed. FILED-CONFIRMED.
- Q24: row-(a)-CONFIRMED (30/30 listed + 178/178 unlisted zero,
  26 cells) + row-(b) 6/6 new non-emit (combined 17/18) +
  first-(9,4)->8 + draft-row-text (tc==1 guard SUPERSEDED by Q25
  tc<=2; numbers stand). FILED-CONFIRMED.
- Q25: GATE-REFINEMENT tc<=2 (681/681 clean) + LOCUS-PINNED (692
  lanes flat + 3 pairs) + lastL9-ROW-COMPLETE + f37-EXPLAINED-tc2
  + band-sub-rule 13/13 small-n + final-row-text (Q25-S6 patch
  basis, second-hand via R37 record — Q25 log NOT in allow).
  FILED-CONFIRMED.
- Q26 (DIRECT in-wall): VERIFIED 750/750 tc<=2 clean (524 listed +
  5476 unlisted) + E1/E2/E3-PASS + pool-rule-786/786 + band-
  extension-tc5/7-TENSION-vs-Q25 + patch-text (Q26-S4, DIRECT
  patch basis used for S5.6 wording) + (10,k)-0/1537.
  FILED-CONFIRMED.
- Q27: HOLDS 483/483 emit (3864 lane trials 0 violations) +
  E-ODD/E-BND/E-SAT-PASS + tension-STANDS + lastL10-0/2050 +
  tok-RAW-f235 (Q26-gap-3 CLOSED). FILED-CONFIRMED.
POOLED (R37-computed): emit-path tc<=2 = 1948 cells, 1724 listed
B-exact, 13804+ unlisted zero, 0 MISSES.

## 4. Applied edit (SPECFINAL-v4)

Patch basis: Q26-S4 patch text DIRECT + Q25-S6 final-row-text via
R37 record (flagged second-hand above; wording converges with
Q26-S4 + R37 §3 flip scope).
- S5.6: RULE-PAD1 verbatim; RULE-PADHI(L00-path) + OPEN U3/GATE
  replaced with flipped row: SELECT-(a)-tc<=2 + REJECT-(b) +
  locus-rule + band-PROBABLE-tension-flagged + (10,k)-UNTESTED-
  fail-closed (listed (10,.) values SPEC-UNTOUCHED per R37) +
  CLOSED-was-U3/GATE marker + hunter-chain evidence line.
- R-058: CLOSED marker (VERDICT-R37; U3/GATE RESOLVED, S5.6).
- Appendix E header: 106-open/3-closed -> 105-open/4-closed +
  R-058 closed-note. Header: v3 -> v4 + DEF-2 changelog line.
- Untouched per R37: decoder-ignores-pads + encoder-must-emit;
  P-E4 (RULE-PAD1 + RULE-PADHI exact) still names correctly.

## 5. Diff-scope verification

diff v3 vs v4 hunks: (1) header title/version/changelog (5
lines); (2) S5.6 body RULE-PADHI->CLOSED block; (3) Appendix E
header + closed-note; (4) R-058 line. Zero other lines differ
(verified by diff; all other clauses byte-verbatim v3).

## 6. Owed (carried, never pre-claimed)

- Band-tc-split recheck (Q25's 24+ tc distribution) — blocks ONLY
  band-text broadening past tc<=2, never the flip.
- (10,k)-hunt-or-accept (UNTESTED stands until hunter leg lands).
- Q25-S6 / Q23 / Q24 / Q25 / Q27 bodies: second-hand via R37
  record except Q26 (DIRECT); grades ride R37, restated here for
  provenance only.
- DEFS-cert-half riders outside DEF-2 (Q20-apply, Q19-apply,
  HUFTABLE-proofs per mailbox gaps) NOT in this packet.

ACCEPTANCE: spec-edit + DEFS-cert (this file) COMPLETE apply-lane
side. DEF-2-FLIPPED claimable as SPEC-v4; band/(10,k) stay
PROBABLE/UNTESTED as marked. No commits.

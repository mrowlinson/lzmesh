# DEF2-CERT-R2 — DEF-2 extension provenance (R38 + Q28 chain)

Date: 2026-09-18. Lane: spec-apply-R2. Certifies SPECFINAL-v5
S5.6 extension ONLY (v4 -> v5 delta). No other clause touched.

## 1. Provenance chain

R37-basis (carried, never re-graded): VERDICT-R37 flipped DEF-2
on the spec-quoted bar + Q23-Q27-DIRECT-chain: SELECT row-(a)
[tc<=2, B-TAB (7/9,k), locus-free] + REJECT row-(b)-universal +
LOCUS-RULE, with two carve-outs: (10,k)-UNTESTED-fail-closed +
band-PROBABLE-tension-flagged (Q25-vs-Q26 dispute, tc-split
recheck owed). 11/21 HOLD. V4 applied exactly this.

Q28 legs (rule-text source: U34-Q28-LOG): Gap-1 (10,k)-CLOSED-
exact — 556/556 fresh emit-path (tc<=2) lastL=10 lanes, 0
violations: (10,4)->8 x68, (10,5)->8 x73, (10,6)->40 x77,
(10,7)->40 x57, (10,0/1/2/3)->0 x281 (k=0 vacuous); singleton
P-sets; locus flat all-8-lanes every key + 4 same-cell same-key
pairs; x3 vectors/key (showcase28.txt); band-path cross-confirm.
Gap-2 band-CLOSED-pool-rule — 289/289 fresh band cells, 0
exceptions: nff<=1 -> clean 48/48 (tc3/4 36/36, tc5/6 crux-12),
nff>=2 -> smear 241/241; crux-12 across 7 textures (7 with zero
(10,k) lanes = candidate-independent) contradict Q25's 24+
tc>=5+nff<=1 smears 12-0; tc-split alternate REFUTED. Row-(a)
HOLDS (481 cells x8 = 3848 lanes, 0 viol); row-(b) HOLDS
(tc>=8 162/162 smear). Residual flagged: tc7+nff1 0 lanes
combined Q25-Q28 (interpolation covers, never a gate).

R38 grade (decision source: VERDICT-R38): R37-FLIP STANDS +
EXTENDED. (10,k)->SELECT PROMOTED (R37-bar met: 556 > 500
scale, per-key 57-77 + singleton sets + x3 vectors, locus flat
+ 4 pairs, 4th-decoder independence + 12/12 Q27 repro,
band-path cross-confirm, exact-match to SPEC-UNTOUCHED
candidates); fail-closed clause DISCHARGED. Band-pool-rule
ADOPTED (tc<=2-or-(3..7-and-nff<=1)) + TENSION-RESOLVED
(Q26 side) + PROBABLE-HELD (NOT SELECT: 289 < 500-scale bar +
tc7+nff1 unfilled; promotion needs 500-scale band pool +
tc7+nff1 fill, low priority). R37-pin-15 tc-split-recheck
STRUCK-MOOTED; (10,k)-hunt STRUCK-CLOSED. 11/21 UNCHANGED
(definition-gate extension, never a G-flip). ~98% HOLDS.

Mailbox tail (L5100-L5133): R114..R118 rows intact per R38
record + R119 appended (P70/P71-CLOSED + R85-intake + A138
2nd-round carry); file ends L5133. Zero emission legs; no
conflict with R38.

## 2. What v5 changed (certified scope)

S5.6 ONLY + version header (v4 -> v5 identity):
(a) B-TAB gains (10,4/5)->8 (10,6/7)->40, SELECT; (10,k)
fail-closed/UNTESTED/SPEC-UNTOUCHED markers DISCHARGED;
(b) band paragraph: pool rule ADOPTED, TENSION flag LIFTED
(resolved Q26-side), tc-split recheck struck, PROBABLE marker
RETAINED (never SELECT), tc7+nff1 + 289<500 gaps recorded;
(c) evidence line: Q28 joins hunter chain, pooled counts
updated (emit 2429, (10,k) 556/556, band 289/289, locus 16
pairs, lastL10 x3+/key); CLOSED paragraph notes extension.
(d) header: version v5 + DEF-2-EXTENSION changelog.

Markers discharged: (10,k)-UNTESTED, (10,k)-fail-closed,
SPEC-UNTOUCHED-(10,k), TENSION-FLAGGED, tc-split-recheck-owed.
Markers retained: band-PROBABLE (never SELECT), tc7+nff1-flag,
289<500-SELECT-gap, 11/21, ~98%.

## 3. Second-flip verification (in-file)

Brief asked: band PROBABLE->rule, verify second flip in-file.
VERDICT-R38 §2 (L85-96) verified DIRECT: the flip is
tension-flag LIFTED + pool-rule ADOPTED, with status
explicitly "stays PROBABLE (NOT SELECT)". V5 implements
exactly that: rule text adopted, PROBABLE marker kept. No
band SELECT promotion claimed anywhere in v5.

## 4. Diff scope attestation

v4-vs-v5 diff = header block (L1-6) + S5.6 block ONLY (RULE-
PAD1 marker, B-TAB rows, band paragraph, (10,k) paragraph,
evidence line, CLOSED paragraph). Every other clause byte-
identical v4. Verified by unified diff (see apply-lane
report). No commits per wall.

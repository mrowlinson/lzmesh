# SPEC-AUDIT-R2 — v4→v5 R38-extension apply audit

Date: 2026-09-18. Lane: spec-audit-R2. Reads: SPECFINAL-v4, SPECFINAL-v5,
VERDICT-R38, DEF2-CERT-R2 (full) + MAILBOX.md tail (L5100–5136, file ends
L5136). No base search, no main LZMESH, no evidence, no .c. No commits.

Verdict: FAULT (2 MINOR, whitespace/attestation only; zero normative drift).
Normative checks (1)–(3) all PASS; scope check fails strict byte-identity
on one blank line.

## 1. Diff v4→v5 scope — FAULT (F1, whitespace-only)

Line arithmetic closes: v4 = 1257 lines, v5 = 1277 lines (+20).
S5.6 block grows +19 (v4 L590–631 = 42 lines; v5 L591–651 = 61 lines).
Remainder +1 = F1. No other insertions/deletions; full visual pass over
S1–S5.5, S5.7–S7, App A–E, §G shows zero same-count substitutions.

In-scope deltas (all inside header + S5.6):
- Header L1–7: v4→v5 identity + DEF-2-EXTENSION changelog. Expected.
- S5.6 RULE-PAD1 marker: + "; EXTENDED per VERDICT-R38".
- S5.6 row (a): B-TAB gains (10,4/5)->8 (10,6/7)->40, SELECT-promoted;
  fail-closed DISCHARGED. Gate tc<=2/distc==0/lit-HUF-single-HUF kept.
- S5.6 row (b): verbatim unchanged. Locus rule: verbatim unchanged.
- S5.6 band: pool rule ADOPTED (289/289), TENSION-RESOLVED Q26-side,
  tc-split REFUTED, recheck STRUCK-MOOTED, PROBABLE RETAINED, gaps
  (289<500, tc7+nff1) recorded. Implementer gate tc<=2 kept.
- S5.6 (10,k): UNTESTED/fail-closed → SELECT row-(a) extension with
  counts; decoder/encoder pad duties unchanged.
- S5.6 evidence line: Q28 joins chain; pools 1948→2429 cells,
  locus pairs 12→16, lastL10 x3+/key added. CLOSED paragraph notes
  extension, R37-FLIP STANDS, 11/21 unchanged.

F1 [MINOR]: blank line inserted before "### S4.8" (v4 L499–500 adjacent;
v5 L499 + blank L500 + header L501). Outside S5.6+header. Zero normative
effect (formatting normalization; v4 missing blank looks like typo).
Strict scope rule (any other delta = FAULT) still trips.

## 2. v5 S5.6 vs R38 extension — PASS (cell-for-cell on normative cells)

Checked against VERDICT-R38 §1/§2 (L27–102):
- (10,4)->8 x68, (10,5)->8 x73, (10,6)->40 x77, (10,7)->40 x57,
  (10,0/1/2/3)->0 x281 (k=0 vacuous): EXACT match.
- Singleton P-sets; locus flat all-8-lanes every key + 4 same-cell
  same-key pairs: match. 556/556 fresh emit-path 0 violations: match.
- Band: 289/289 0 exceptions; nff<=1 clean 48/48 incl tc5/6 crux-12;
  nff>=2 smear 241/241: match. Pool rule "tc<=2-or-(3..7-and-nff<=1)":
  verbatim. Q25 24+ contradicted 12-0; tc-split REFUTED: match.
- Tension LIFTED/RESOLVED Q26-side; status stays PROBABLE NOT SELECT;
  EXACT-GAP = 289<500-scale + tc7+nff1 unfilled; recheck STRUCK-MOOTED;
  (10,k)-hunt closed; NO UNTESTED remainder emit path: all match.
- Row-(a) HOLDS 481 cells / row-(b) HOLDS tc>=8 smear; "no
  listed-emission clean above tc6; no clean above tc4 except the 12
  band-rule cleans": match. Pooled 2429 = 1948+481: arithmetic holds.
- R37-FLIP STANDS; 11/21 UNCHANGED; definition-gate not G-gate: match.

Observations (INFO, not faults — verdict supporting detail v5 omits,
none normative): band-smear concretions (10,7)->100/65/64, (10,6)->42,
(10,4)->3/4; tc3/4 36/36 + 120/120 and tc5-7 121/121 splits; "+Q26's 3
-> 15"; pooled splits 2281/17095+, Q27-11 fit, row-(b) +162 count.
Spec text carries every normative cell; omissions are evidence detail.

## 3. Cert provenance vs R38+Q28 — PASS with F2

DEF2-CERT-R2 §1 chain verified DIRECT against R38 in-wall:
- R37-basis carried (never re-graded): matches R38 L18/§5 record.
- Q28 legs (§1): all counts verbatim vs R38 §1 (556 split, 289 split,
  crux-12/7-textures/candidate-independent, 481x8=3848, 162/162,
  tc7+nff1 0 lanes). PASS.
- R38 grade (§1): bar-met six points, DISCHARGED, ADOPTED+RESOLVED+
  PROBABLE-HELD, STRUCK-MOOTED/STRUCK-CLOSED, 11/21, ~98%: match. PASS.
- Mailbox tail (§1): cert says R114–R118 intact + R119 appended, ends
  L5133. True at write time (R119 = L5132–5133 verified). Current tail
  adds R120 (L5135–5136, A138-CLOSED + P72 + R86 + A139-unsat, zero
  emission legs, no conflict). Timing only, not a fault.
- Cert §2 scope list (a)–(d) + discharged/retained markers: all
  confirmed present/absent in v5 S5.6 as claimed. Second-flip check
  (§3): v5 keeps PROBABLE marker, no band-SELECT claim anywhere. PASS.

F2 [MINOR]: cert §4 attests "diff = header + S5.6 ONLY, every other
clause byte-identical". F1 blank line makes "ONLY/byte-identical"
strictly false. Attestation gap only; cert's normative scope list is
exact. Fix: amend §4 to except the S4.8 blank-line normalization.

## 4. Fault list

- F1 [MINOR, v5]: out-of-scope whitespace delta — blank line inserted
  before S4.8 header. Zero normative effect.
- F2 [MINOR, cert]: §4 diff attestation overclaims byte-identity; omits
  F1. Zero normative effect.

No MAJOR faults. No normative drift. No missing R38 extension content.
No band-SELECT promotion. No un-discharged stale marker found in v5 S5.6
(grep-by-eye: UNTESTED/SPEC-UNTOUCHED/TENSION-FLAGGED/recheck-owed all
gone from (10,k)/band normative text; TENSION-RESOLVED + STRUCK-MOOTED
present).

## 5. Gaps / follow-up

- Decide: revert F1 blank (restore byte-identity) or accept + amend
  cert §4. Either closes both faults; recommend accept+amend (v4 blank
  looks like typo, v5 matches file convention).
- INFO omissions (§2) need no action unless apply lane wants verdict
  supporting numbers folded into evidence line.

# SPEC-VERIFY-R10 — v12 carry + drift-reconcile (V158/R6-FULL/Q75/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Spec lane
RESTART (dark since R9). Inputs read 7/7: SPECFINAL-v12.md
FULL (L1-1363, 3 windows) + SPEC-VERIFY-R9.md full (69L) +
DEF2-CERT-R9.md full (96L) + VERDICT-R158.md full (177L) +
ENC-BATT-R6.md full (165L, STATUS-COMPLETE) +
U34-Q75-LOG.md full (755L) + MAILBOX.md tail L5270-5310
(ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1); v10+v11
SUPERSEDED merge-inputs-only. VERIFY-R9 checks (§2: 1363L,
header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + grades (§3) + gaps (§4) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5: diff 3+8=11 two zones, merge
choices, dual-converge, mailbox+R165 timing) STANDS; cert
file itself STAYS R9 until a merge round — deltas recorded
in §4 only, never applied here.

## §2 Drift reconcile since R9 (each delta ADOPTED-or-OWED)

D1. V158 HOLD 11/21 0-flips — ADOPTED-record, ZERO spec
impact. Cite: V158 §5 (publish NO-GO stands, DEF-2-leg
flips 0, band-SELECT-CONFIRMED carries). Verdict-never-spec;
no clause touched.
D2. ENC-R6-INTERIM chain (V158 §1, interim-7th) — SUPERSEDED
by R6-FULL direct read. Cite: R6 L7-8 STATUS-COMPLETE (R6b
47,740 cells, 4,036 ENC_DIFF) vs V158 L33-35 §6-PENDING.
R5-FULL no longer latest-FULL; R6b IS latest-FULL.
Procedural supersede only; interim-carry never a flip.
D3. FIX-F v3 A4 limit rule — OWED spec-candidate, NOT in v12
text. Cite: R6 §2 (2-ladder {L-1,L} L=min(w23(used),umax) +
tree DOWN iff dD<=0 OR (n2>=1 AND dD<=2) + qm M-ladder/nz
rules; corpus 156 FIXED / 8 REGRESSED; ceiling/floor
89/89). v12 S3.7 covers decoder-side lengths only
("package-merge encoder-side only"); fitted encoder limit
rule has no spec clause. Residues R6-A4b/c/d/e OPEN (R6
§5/§7). Queued for next SPEC-APPLY/merge ruling (incl
scope question: do fitted encoder rules enter spec?).
D4. FIX-G phantom-zero degenerate meta — OWED spec-candidate,
R5-A5 CLOSED. Cite: R6 §2 (singleton mfreq padded 0 ->
mlens{0:1,k:1}; cyc08/cyc01 oracle-IDENTICAL) + §4 ledger
(R5-A5 OPEN -> CLOSED this round). v12 S3.8 has no
degenerate-meta emission rule (decoder takes transmitted
lengths; encoder-must-emit side unrecorded). Cleanest
single amend candidate for next merge round.
D5. R6 battery numbers — ADOPTED-record (91.55%, e00 215 =
small 110 + multi 105; e01/e05/e09 unchanged; R6a v1
superseded 125/88). Cite: R6 §1/§6. Execution-never-spec;
no clause touched.
D6. R3-A1 P0-hunt + R4-A3-L1 + R2 L3-L9 — still OPEN, no
delta. Cite: R6 §4 (spec lane / untouched). Carried.
D7. Q75 FULL 1+40 clean sweep — ADOPTED-record, ZERO spec
clauses implicated. Cite: Q75 verdict letter L728-755 (1
ADOPTED + 40 CONFIRM, 0 OPEN/NULL) + V158 §2
(hunter-never-DEF-2-leg). Headline law-moves (gap-34
FAILED -> pitch 35 NEW, HUNT19 CLOSED 8747; RATIO band
SPLIT reset sub-band floor .108 vs main [.115,.386];
DELTA100=7 x2; 100 STALLS x2; SAW 24th+25th off-5 25/25;
MARGGATE 37 instances drought-broken; KILL 8 combos/10 pos
x4+ ^FF-univ 11/11; DCDC 8th-11th CLOSED; MIXED 0/24) are
probe-lane oracle-behavior laws, not S1-S7 implementer
clauses. Nothing owed to spec text.
D8. Q76-ABSENT-1ST (V158 §2) — ADOPTED-record; fold-gate
unmet, Q75 REMAINS latest hunter. No spec impact.
D9. R258-FULL leg + R257-SUPERSEDED (V158 §3) — ADOPTED
leg-context-only; triage-substance never graded here, no
spec impact.
D10. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row
delta vs V158. Cite: file ends L5310 = V158 §4 L5310
(+0); R165/R166/R167 triage-verify splits 3+0, no
spec-query answers, no 34-content. ZERO spec impact.

## §3 R10 verify ledger

v12 text UNCHANGED since R9 (full-body read converges:
1363L, S3.7 L300-324 superset, S5.6 pool L660-708, S5.7
battery+scratch L745-783, App-E R-032 L1200, §G-1..G-4 +
C-NEW1/C-NEW2 tail L1359-1363 — all intact). No clause
contradicted by any drift item (D1/D5/D6/D7/D8/D9/D10
record-only; D3/D4 candidates additive-only, decoder
clauses unaffected). v12 REMAINS canonical. Gaps carried
from R9 §4 (Q28 §8 .need gates; V8-internal tension; App-E
sequence gaps; R63-pin-95 re-grade; formal-grade +
full-body-verify now PART-SATISFIED by this full read) +
new: D3-scope question + D4-amend draft both ride next
merge round.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Latest-FULL: R5 -> R6b (D2).
CD2. R5-A5 (degenerate meta): OPEN -> CLOSED by FIX-G (D4).
CD3. R4-A4 (Huffman limit rule): OPEN-unfitted -> RULE
FITTED + LANDED with residues R6-A4b/c/d/e (D3).
CD4. Hunter-latest: Q75-FULL 1+40 (Q76 absent-1st) (D7/D8).
CD5. Mailbox EOF: R165 (R9) -> R167 L5310, triage-only (D10).
CD6. Verdict posture: 11/21 HOLD 0-flips via V158 (D1).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R10-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).

# DEF2-CERT-R9 — SPECFINAL-v12 dual-merge certification (SPEC-MERGE-R1)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 5/5:
SPECFINAL-v10.md (head L1-100 + S3.7 L280-334 + S5.7.e
L755-774 + App-E/§G L1163-1354) + SPECFINAL-v11.md (head
L1-100 + S3.7 L280-304 + S5.7.e L744-763 + App-E/§G
L1160-1343) + SPEC-VERIFY-R7.md full (63L) +
SPEC-VERIFY-R8.md full (59L) + MAILBOX.md tail L5270-5301
(ends REFRESH164). Writes 2/2: SPECFINAL-v12.md + this file.
No commits.

## §1 Verdict: v12 CERTIFIED canonical

v12 = v10 body verbatim + merged header + S3.7 superset fold
(§3). Sole v9-successor; v10 + v11 both SUPERSEDED (§4).
V2 FROZEN bible untouched; v2 line-cites stay valid via
V2-V3-MAP.md.

## §2 v10-vs-v11 diff (first-hand, complete)

wc -l: v10 1354L / v11 1343L (delta exactly 11L). Diffs confined
to TWO zones, both verified first-hand:

(a) Header: v10 L1-21 (21L) vs v11 L1-18 (18L) = +3L.
Substance identical (v9-chain, S5.6 pool, S5.7.a battery77, F1
carry, R38 extension, scope pointers); only identity lines +
scope-pointer tail differ.

(b) S3.7: v10 L292-315 (24L) vs v11 L289-304 (16L) = +8L.
Both C1-retracted, both carry C2 lane-tag + C3 count notes.
v10 fuller (no-basis + no-34-either-side + Q28 0/14 +
coordinator-decompile absence + behaviorally-34-free statement
+ Q28 §8 .need-gate pointer). v11 unique substance: one
detail — "34" = 3+31 notation (3..11 capped ≤10), not a
rescue.

(c) Everything else VERBATIM-IDENTICAL: S1 head (L1-100 both,
modulo header offset), S3.6/S3.8-S3.10 surroundings, S5.7.e
scratch block (v10 L768-774 = v11 L757-763 byte-shape:
E00 323468 / E01 1372044 / E05 1388428 / E09 8728460 +
0x4000-iff-bare>1 + [SPEC-APPLY-R6]), App-E roster incl R-032
(v10 L1191 = v11 L1180, labels unshifted both), §G-1..G-4 full
text, C-NEW1/C-NEW2 non-normative tail (both present both).

3 + 8 = 11. Delta fully accounted; no third zone.

## §3 Merge choices (SUPERSET, recorded)

(1) Carrier: v10 (1354L, appendix intact per VERIFY-R7 §2;
fork-REFUTED, no truncation). Body otherwise verbatim.
(2) S3.7: v10 fuller text KEPT; v11's sole unique detail folded
in — "34" notation gloss extended to "3+31 notation, 3..11
capped <=10, never a value, not a rescue" (+1L rewrap). No
v11 wording dropped: bracket content (no-34-either-side,
.not-rescue, Q28 §8 gates, C2, C3) all present in v12 S3.7.
(3) Header: new v12 identity + dual chain (v10 R7-leg + v11
R8-leg with fork-refuted note) + v12 scope pointer to this
§3 (+8L vs v10 header: +6 version-chain, +2 scope).
(4) Appendix/notes: all kept from both (identical anyway —
App-E, §G-1..G-4, C-NEW1 OPEN + C-NEW2 WATCH tail).

v12 line count: 1354 + 8 (header) + 1 (S3.7) = 1363L,
wc-CONFIRMED; diff-vs-v10 shows exactly the 3 intended hunks,
zero other drift.

## §4 Dual-converge record (v10/v11 both superseded)

VERIFY-R7 (v10 PASS + V10-FORK refuted as timing-artifact:
R64's L1245-truncated read was mid-write partial) +
VERIFY-R8 (v11 PASS; §2 dual standing recorded v10 =
V10-RECORDED-DIVERGENT second-hand via CERT-R8 §2 ← R64 §2,
v11 SOLE successor, v10 never-to-be-cited) RECONCILED:
R8's §2 standing was written with VERIFY-R7 ABSENT (3
attempts) and is hereby SUPERSEDED on the v10 leg only —
v10 body leg CLOSED by R7 first-hand (1354L complete, §G
present, CERT-R7 §2/§4/§6 claims confirmed). R8's v11 PASS
(§1/§3) STANDS unaffected. Converged posture: both inputs
PASS, both C1-retracted, substance-convergent, carriers both
intact; v12 supersedes BOTH. Cite v12 henceforth; v10/v11
citable as merge inputs only, never as current spec.

## §5 Mailbox + gaps

Mailbox EOF ~L5301 (REFRESH164; +3L vs R8's L5298-end read):
triage-verifies, splits 3+0 throughout, #109/#110/#111 staging
intact, no spec-query answers, no new 34-content, zero v12
impact.
Gaps carried (none opened here): Q28 §8 .need gates still owed
on any weight-model claim; V8-internal tension ("573-entry meta
ctx" vs 64..575); App-E R-028/R-029/R-076/R-083 sequence gaps
(not omissions); R63-pin-95 battery-text re-grade (next spec
revision per R8 §3); formal-grade + full-body-verify ride next
audit. Next-verdict grades ride lanes (A178/P116/R129 records
per mailbox tail).
SPEC-MERGE-R1-CLOSED. DEF2-CERT-R9-CLOSED.

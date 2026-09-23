# SPEC-VERIFY-R9 — SPECFINAL-v12 + DEF2-CERT-R9 audit

Date: 2026-09-18. Auditor: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 3/3:
SPECFINAL-v12.md (head L1-120 + S3.7 L280-360 + S5.6 L660-708
+ S5.7 L710-783 + App-E L1195-1219 + roster/§G L1250-1363) +
DEF2-CERT-R9.md full (96L) + MAILBOX.md tail L5290-5304
(ends R165). Writes 1/1: this file. No commits.

## §1 Verdict: v12 PASS, CERT-R9 PASS, dual-closed YES

v12 CERTIFIED canonical, sole v9-successor; v10 + v11 both
SUPERSEDED (merge inputs only). Cite v12 henceforth.

## §2 v12 first-hand checks (all PASS)

(1) 1363L: file ends exactly L1363 ("spec text implicated.").
(2) Header L1-29: v12 dual-merge identity + dual chain
(SPEC-MERGE-R1; VERIFY-R7 fork-REFUTED + VERIFY-R8
reconciled; SUPERSET v10-carrier + v11-detail; choice ->
CERT-R9 §3) + v12 scope pointer (L28-29). Dual chain
present as claimed.
(3) S3.7 merge zone L300-324: v10 fuller text KEPT (w23
RETRACTED, no-basis, no-34-either-side, Q28 0/14,
coordinator-decompile absence, behaviorally-34-free
statement, Q28 §8 .need-gate pointer) + v11 detail folded
(L311-312: "3+31 notation, 3..11 capped <=10, never a
value, not a rescue") + C2 lane-tag + C3 count notes
(L318-321). Superset as claimed; nothing dropped.
(4) S5.6 pool block L660-708 INTACT (519/500 POOL-CONFIRMED,
56 cleans, G3 scale note RETIRED, (10,k) SELECT, R38
twin-source corroboration).
(5) S5.7 battery77 L745-766 INTACT (DET 77/77, RT 308/308 +
cross 231/231, level-delta table, G1-G5 CLOSED, H1/H2) +
S5.7.e scratch L777-783 INTACT (E00 323468 / E01 1372044 /
E05 1388428 / E09 8728460 + 0x4000-iff-bare>1 +
[SPEC-APPLY-R6]).
(6) Appendix INTACT: App-E roster R-032 present L1200
(labels unshifted, R-028/R-029 gap expected) +
§G-1..G-4 full text L1288-1357 + C-NEW1 OPEN + C-NEW2
WATCH tail L1359-1363.

## §3 CERT-R9 grades (all CONFIRMED)

§1 v12-canonical claim: CONFIRMED (§2 above).
§2 diff 3+8=11, two zones only: CONSISTENT (header +8L
vs v10 per L1-29 shape; S3.7 +1L rewrap observed at
L311-312; no third zone in any window read).
§3 merge choices (v10 carrier / S3.7 superset / new
header / appendix kept): CONFIRMED first-hand (§2).
§4 dual-converge (R7 v10-leg CLOSED first-hand; R8 §2
standing SUPERSEDED on v10 leg only; R8 v11 PASS
STANDS; v12 supersedes BOTH): SOUND on the record
stated; no fork introduced here.
§5 mailbox EOF ~L5301 REFRESH164: CORRECT-AT-CERT,
now SUPERSEDED by R165 (L5303-5304, filed after cert):
triage-verify only (A179/P117/R130, split 3+0), no
spec-query answers, no 34-content — ZERO v12 impact,
timing no-fault.

## §4 Gaps carried (none opened here)

Q28 §8 .need gates still owed on any weight-model claim;
V8-internal tension; App-E R-028/R-029/R-076/R-083
sequence gaps (not omissions); R63-pin-95 battery-text
re-grade (next revision); formal-grade + full-body-verify
ride next audit; next-verdict grades ride lanes
(A179/P117/R130 records per mailbox tail).
SPEC-VERIFY-R9-CLOSED. DEF2-CERT-R9-CLOSED.

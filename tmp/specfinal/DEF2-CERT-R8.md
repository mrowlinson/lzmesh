# DEF2-CERT-R8 — SPECFINAL-v11 scope cert + V10-FORK repair record

Date: 2026-09-18. Lane: spec (SPEC-APPLY-R8). Wall: spec-lane.
Reads: SPECFINAL-v9.md full (1338L) + U34-REEXAM-R1.md full +
VERDICT-R64.md full + MAILBOX.md tail (ends L5295, REFRESH162;
no spec conflict). FORBID honored: v10 never read or copied
(forked); no base search; no main LZMESH; no evidence; no .c.
Writes: SPECFINAL-v11.md + this file. No commits.

## §1 v11 certification

v11 = v9 + C1-RETRACT ONLY (SPEC-APPLY-R8 per U34-REEXAM-R1).
Diff v9→v11 confined to 3 zones, verified by direct diff:
(a) title + version chain (v11=v9+C1-RETRACT; V10-FORK repair
noted; v9/v8/v7/v6 chain compressed, content carried);
(b) +1 scope line (v9→CERT-R6 §3, v11→this cert §3);
(c) S3.7: single formula line replaced by 5-line C1-RETRACT
bracket (w23 34-formula RETRACTED; no-34 either side; 34-free
reading noted-not-rescue; Q28 §8 .need gates owed; C2 lane-tag;
C3 histogram count). All other S3.7 lines verbatim.

Parity gates (all PASS): total 1343L = 1338+5 (within ±5);
Appendix-G §G-2/§G-3/§G-4 present at tail (L1291-1337) +
C-NEW1/C-NEW2 note intact, ends L1343; S5.7.e scratch block
intact (L757-763: E00 323468 / E01 1372044 / E05 1388428 /
E09 8728460 + 0x4000-iff-bare>1 rule + [SPEC-APPLY-R6]).

Content changes since v9: C1-RETRACT ONLY. No other clause
touched; no behavior added, removed, or reworded elsewhere.

## §2 V10-FORK cause record

Per VERDICT-R64 §2 (sole basis; v10 body never in-wall here):
v10 = 1245L ending at R-092, Appendix-G ABSENT, no SEC-PROOF/
history/roadmap; delta -93L vs v9's 1338L refutes v10's
"body-otherwise-verbatim" chain claim on structure. R64 ruling:
V10-RECORDED-DIVERGENT; successor claim REFUSED; reconciliation
owed (R64 pin-130).
Cause recorded HERE: truncated base — v10 was built on a
~1245L truncation of the v9 body (tail ~93L incl. Appendix-G
missing), not on full v9. v10's C1-RETRACT and S5.7.e text
converge with R1/R6 records (R64 §2b/§2c) but the carrier is
divergent, so v10 MUST NEVER be cited as v9-successor, as
verbatim, or as fork-resolved. Repair: v11 re-based DIRECT on
v9 (this round), fork bypassed, not merged. Pin-130 SATISFIED
as to tail-source (truncation); v10-body-vs-CERT-R7-§3 leg
remains with audit lane if still wanted.

## §3 Scope (v11)

v11 scope = v9 scope + C1-RETRACT. Carries: R63-pin-95
(v9-battery-text-SCOPE still owed next spec revision — R6
zones covered scratch, not battery text; R8 likewise did not
re-grade battery text). v11 adds no new scope beyond the
retract. G-gates untouched (spec-lane record ONLY). Mailbox
tail converges (REFRESH161/162 append-only, no fork).
CERT-R8-SOUND-ON-CHECKABLE (zones + diff + parity + mailbox;
formal-grade + full-body-verify ride next-audit).
DEF2-CERT-R8-CLOSED.

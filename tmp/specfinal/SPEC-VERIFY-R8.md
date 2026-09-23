# SPEC-VERIFY-R8 — SPECFINAL-v11 audit verdict

Date: 2026-09-18. Lane: spec (audit). Wall: spec-lane.
Reads: SPECFINAL-v11.md (head L1-100 + S3.7 L280-304 + S5.7.e L740-763
+ tail L1290-1343) + DEF2-CERT-R8.md full + MAILBOX.md head L1-30 +
tail L5275-5298 (ends REFRESH163) + SPEC-VERIFY-R7.md (ABSENT, 3
attempts: initial + 2 retries per brief). FORBID honored: no base
search; no main LZMESH; no evidence; no .c; v10 body never read.
Writes: this file ONLY. No commits.

## §1 v11 verification (first-hand)

(a) Head/chain (L1-18): v11 = v9 + S3.7 C1-RETRACT per
SPEC-APPLY-R8/U34-REEXAM-R1; V10-FORK repair explicit (v10 1245L
truncated, Appendix-G dropped, NOT v9-successor; v11 re-based on
v9); v9/v8/v7/v6 chain carried; v11 scope → DEF2-CERT-R8 §3. PASS.
(b) S3.7 (L289-304): 5-line C1-RETRACT bracket PRESENT (L292-296:
w23 34-formula RETRACTED; no-34 either side; 34-free notation
3+31 noted-not-rescue; Q28 §8 .need gates owed; C2 lane-tag;
C3 histogram count). Surrounding rule lines intact. PASS.
(c) S5.7.e (L757-763): scratch block INTACT — E00 323468 / E01
1372044 / E05 1388428 / E09 8728460 + hex forms + 0x4000-iff-
bare>1 rule + [SPEC-APPLY-R6]. PASS.
(d) Tail (L1291-1343): Appendix-G §G-2 (cap-stop) + §G-3
(ds-only cap512) + §G-4 (dual-fault) PRESENT + C-NEW1/C-NEW2
note intact; file ends L1343. 1343L = 1338+5 within ±5. PASS.
(e) CERT-R8 sound: §1 zones (a/b/c) match observed head/S3.7/
scope-line; parity gates (1343L, appendix, S5.7.e) confirmed
first-hand HERE; §2 V10-FORK record attributes VERDICT-R64 §2
as sole basis, v10-unread claim credible; §3 scope carries
R63-pin-95 (battery-text re-grade still owed) + mail-check
converges (REFRESH161/162 append-only; HERE extends to 163,
same posture). CERT-R8-SOUND-CONFIRMED.
(f) Mailbox: tail REFRESH161/162/163, append-only triage rows,
no spec conflict, no fork signal. PASS.

## §2 v10-vs-v11 dual standing

VERIFY-R7 ABSENT (3 attempts) → no v10-fork adjudication
in-wall. Dual recorded second-hand via CERT-R8 §2 (← R64 §2):
v10 = V10-RECORDED-DIVERGENT (1245L, tail R-092, Appendix-G
absent; successor claim REFUSED). Substance: v10's C1-RETRACT
+ S5.7.e text CONVERGE with R1/R6 records; carrier DIVERGES
(truncated base). v11 bypasses fork (re-based direct on v9),
carries both substance + full carrier. Standing: v11 SOLE
v9-successor; v10 MUST NEVER be cited as successor/verbatim/
fork-resolved. Pin-130 tail-source leg SATISFIED (CERT-R8);
v10-body-vs-CERT-R7-§3 leg still with audit lane if wanted.
If VERIFY-R7 lands later: adjudicate v10-body leg ONLY; v11
standing already closed HERE.

## §3 Verdict

SPECFINAL-v11: PASS. C1-retract present, S5.7.e intact,
appendix present, 1343L, CERT-R8 sound, mailbox clean.
Gaps carried: R63-pin-95 (battery-text re-grade next spec
revision); VERIFY-R7-absent (v10-body-vs-CERT-R7-§3 leg open);
formal-grade + full-body-verify ride next audit (CERT-R8).
SPEC-VERIFY-R8-CLOSED.

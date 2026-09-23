# SPEC-VERIFY-R7 — v10 audit (V10-FORK adjudication + C1-RETRACT verify)

Date: 2026-09-18. Auditor: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 4/4:
SPECFINAL-v10.md head L1-100 + S3.7 zone L280-334 + App-E
L1185-1214 + tail L1245-1354 (EOF confirmed, no more-lines
marker) + DEF2-CERT-R7.md full (80L) + U34-REEXAM-R1.md full
(41L) + MAILBOX.md tail L5260-5298 (EOF L5298). Writes 1/1:
this file. No commits.

## §1 Verdict: PASS

v10 = v9 + header identity + S3.7 C1-RETRACT, appendix intact.
Retract matches REEXAM C1/C2/C3 exactly; CERT-R7 §2/§4/§6
claims all confirm first-hand.

## §2 V10-FORK adjudication: TIMING-ARTIFACT, fork REFUTED

File NOW 1354L complete: roster runs past L1245 (R-092..R-130,
L1245-1277), §G present L1279-1348 (G-1/G-2/G-3/G-4 all four),
non-normative pointer tail L1350-1354, EOF at L1354. R64's
L1245-truncated read was a mid-write partial (writer's
1354L claim CONFIRMED). No fork. CERT-R7 §6 slip-(1)
line-count check (1353-vs-1354) independently corroborates a
write still settling during R64's window.

## §3 C1-RETRACT verify vs REEXAM + CERT-R7 (all CONFIRM)

(a) Retracted text GONE: v10 S3.7 L292-315 carries no
`w23=min(34-clz(nSym),maxlen)` formula; retraction record
present (L297-304: no-basis + no-34-either-side + Q28
0/14 + coordinator-decompile absence) + behaviorally-34-free
statement (L302-304) + Q28 §8 .need-gate pointer (L303-304).
Matches REEXAM C1 disposition RETRACT + note verbatim in
substance. (b) C2/C3 notes present L309-312 (lane-tag +
histogram-count). (c) Surrounding S3.7 verbatim in shape:
maxlen 10/5 + no-15 (L293-294), quantum-cap + rebuild kept
(L295-296), canonical/rbit + Kraft-exact + 2^maxlen +
=10-ACCEPT-iff (L305-309), Evidence + OPEN lines intact
(L313-315). (d) Header: title v10 (L1), v10-chain (L3-6),
v10 scope pointer to CERT-R7 §3 (L21) — all present.
(e) CERT-R7 §6 slip-(1) restore CONFIRMED: R-032 "E01
r0.0-L07 footer..." present L1191, labels unshifted,
R-034 at L1193 exactly as cert claims. (f) §G-2 AMENDLOG
tail intact (L1315 "G-2"); §G-1..G-4 text continuous
L1287-1348, no truncation.

## §4 Mailbox tail: zero spec impact

EOF L5298 (was L5283 at CERT-R7 read; +15L = R159/R160/
R161/R162/R163 audit rows). Tail = REFRESH159-163
triage-verifies, splits 3+0 throughout, #109/#110/#111
staging intact, queue-5 untouched, no-fork converging.
No spec-query answers, no new 34-content, no v10 impact.

## §5 Gaps / owed (carried, none opened here)

Q28 §8 .need gates still owed on any weight-model claim
(narrowed lift-test a/b/c probe-lane owned). V8-internal
tension ("573-entry meta ctx" vs 64..575) carried.
App-E R-028/R-029/R-076/R-083 sequence gaps (not omissions)
untouched. Next-verdict grades ride lanes (A176/P114/R127
records per mailbox tail).

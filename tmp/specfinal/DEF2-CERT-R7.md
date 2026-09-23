# DEF2-CERT-R7 — SPEC-APPLY-R7 certification (v9→v10, S3.7 C1-RETRACT)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 3/3:
SPECFINAL-v9.md full (1338L) + U34-REEXAM-R1.md full (41L) +
MAILBOX.md tail L5264-5283 (file ends L5283; mailbox probes via
limit-1 offset reads, nothing mid-file cited). Writes 2/2:
SPECFINAL-v10.md + this file. No commits.

## §1 Verdict: CERTIFY
v10 = v9 + header identity update + S3.7 C1-RETRACT; body
otherwise verbatim. v10 total 1354L = 1338 + 4 (header) + 12
(S3.7 block 12L→24L). S3.7 zone v10 L292-315. Header v10 L1-21
(title v10; Version-line v10-chain; v10 scope pointer here §3).

## §2 S3.7 diff record (only normative change)
RETRACTED (v9 L291): `package-merge with quantum limit
w23=min(34-clz(nSym),maxlen)` (U34-REEXAM-R1 C1: only literal
34 in the Huffman zones; no basis; Q28 end-to-end 0/14
CONSTRUCT; coordinator decompile shows no 34-valued construct
in decode path — no scalar/table/context/bound).
REPLACEMENT (v10 S3.7): package-merge with quantum capped at
maxlen + overflow-doubles-quantum-and-rebuilds (kept) +
retraction record (no-34-either-side) + behaviorally-34-free
statement (retracted formula range capped <= maxlen; "34"
notation, never a value; formula as a whole still owes Q28 §8
.need gates) + C2/C3 notes (C2 "u34" = Huffman-lift probe-lane
tag, zero 34-valued content; C3 "10:34" = histogram count, not
a value). Surrounding S3.7 (maxlen 10/5, no-15, canonical
rbit codes, Kraft exact, 2^maxlen table-index, =10 ACCEPT
iff) verbatim; Evidence + OPEN lines verbatim.

## §3 Scope (v10 scope)
v10 scope = v9 scope + C1-RETRACT recorded. No behavior added;
one ungrounded formula removed, replaced by absence-record +
owed-gates pointer. REEXAM surviving-content mapping carried
(recorded, never graded here): maxlen-10 CONVERGENT (lifts);
meta/main two-context shape + meta/lastL routing
shape-convergent (lifts as constraint); w23 formula +
zone-order details ungrounded (DO NOT LIFT; owe .need gates).
"u34 Huffman lifts" CLOSED as a 34-question per REEXAM (no 34
either side; no 34-mapping because no 34). Mailbox tail
triage-only (REFRESH155-158 audits, splits 3+0, staging
#109/#110/#111 intact; ends L5283) — zero spec impact.

## §4 v10 34-census (zero 34-valued Huffman content)
Remaining "34" tokens, all non-behavioral: S3.7 retraction
record (absence statements, §2); `U34-` lane-tag prefixes
(S5.6 Evidence: U34-Q23..Q28 hunter chain + U34-Q37/Q38
pool — C2 lane tag, zero 34-valued content); `Q34` query
label (S5.7, S7.3); `R-034` roster ID (App-E); S3.10 `N34`
test-vector series name; S5.8 `rep-tie lowest-slot-wins
(34/34)` cell count; App-D `0x25d30034c` Ghidra addr (row
8); substrings `34378` (App-D row 5 anchor), `34632`
(App-B idx), `134217728` (S6.7/App-D maxDistance).
No other standalone 34. Decoder and encoder MUST NOT
implement any 34-valued Huffman construct.

## §5 Gaps / owed (unchanged-or-carried, none closed here)
Q28 §8 .need gates (weight-ledger, boundary-consistency,
head-fit) still owed on any weight-model claim. Narrowed
lift-test (a) meta cardinality v8-"9 metas"/"573-entry" vs
coordinator 11-symbol meta, (b) main cap v8-"512-entry" vs
coordinator 1024, (c) .need gates — owned by probe lane, never
cited as graded here. v8-internal tension flag carried
("573-entry meta ctx" vs range 64..575 = 512 entries). App-E
105-open roster untouched (R-028/R-029/R-076/R-083 absent in
v9 and v10 — sequence gaps, not omissions; R-034 present both:
v9 L1177, v10 L1193). Next-verdict grades ride
lanes (A172/P110/R123 records per mailbox tail).

## §6 Apply notes (audit trail)
Two self-caught transcription slips corrected during apply:
(1) App-E R-032/R-033/R-034 block first mistranscribed (true
R-032 "E01 r0.0-L07 footer..." dropped, labels shifted);
caught by line-count check (1353 vs 1354), restored v9-exact
after 3 confirming v9 re-reads (v9 L1175-1177, L1228-1237,
L1330-1338 all consistent; file static, error was clerk-side);
(2) §G-2 AMENDLOG tail corrected to G-2, confirmed v9 L1299 =
v10 L1315 first-hand both sides.

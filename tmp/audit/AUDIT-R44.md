# AUDIT-R44 — R23-close audit (B1/B2/B3 + B4-gap + decode-axis CLOSE)

Role: auditor R44. BIG: audit the R23-close.
Wall: audit lane. read_file ONLY: COMPVERIFY-R23, REFRESH29-NOTES
(R30 ABSENT — fallback, note which: R29 used), PUBLISH-R5, MAILBOX tail
(#67 filed). No base search. No .c. No commits.

## (1) B1/B2/B3 — UPHELD (one caveat carried)

B1 R7R1-29 GREEN — UPHELD. 29/29 port==oracle ACC byte-exact 4-way
(oracle_probe rc0 len==n == live ret==n bytes==oracle == recon ==
port_cli rc0 bytes==oracle). n 50..100 from filenames, all blobs 51B
tag 01. Flip proof present: frozen M36 redrive refuses 29/29 (ret 0),
so M38 flips exactly REF->ACC-exact on this set. proof_b1.py exit 0.
Direction correct (decoder-REFUSE vs oracle-ACCEPT); no inverted forms.

B2 470-CENSUS GREEN — UPHELD with RAW caveat. (a) ACC51 352/352
port==oracle ACC byte-exact both trees. (b) M36 over all 381 COMP
refuses EXACTLY 29, refused-sha-set == R7R1-29-sha-set: no
over/under-fire vs baseline. (c) 352/352 prior-accepts M38-vs-M36
byte-identical, 0 drift. Arithmetic EXACT: 352+29+89=470;
352+29=381 COMP. (d) RAW-89 = path+structural, NOT exact redrive:
3/3 synthetic stored-51B (zeros/range/xrand, n=45) oracle-exact both
trees + M36 parity; exact-89 corpus shapes out-of-wall
(oraclecache/batterycorpus, M38-precedent forbidden); structural cover
stated (H4 L602-650 inside lz_u6v_q1_gate L495 <- lz_u3_fetch L1293 <-
lz_u3_comp_block L1727 <- COMP-tag L1803; RAW branch L1778-1801 never
reaches gate). Caveat carried honestly in R23 FLUSH5(*) — exact-89
redrive owed at full-tail. proof_b2.py exit 0.

B3 ANTI-REGRESSION GREEN — UPHELD. REV-8 8/8 refuse 0/0 both @70000,
v01 sha b6dd3957 == PINSET-R12. R10-47 gap-1 CLOSED: 47/47 oracle ACC
live probe (0 oracle-ref) + 47/47 port==oracle byte-exact both trees;
split e00 26/e05 10/e09 10/e01 1 = 47 EXACT. Q8-census-30: 18/18 pins
refuse 0/0 both @70000. CC exact: accept-sets [2,3,4]@31B +
[18,19,20]@45B, replicas byte-exact, twins agree, u20==D1-exact, U18
cap31 sha 7fe76d37...414a81 == pin, cap70000 refuse. Q13-floors gap-2
CLOSED: F1/F2/F3 refuse both + live-oracle rc10 cross 3/3 (9/9 with Q13
3x3 record); C1 ACC 45B sha49e3aed3 x3; C2-analog both-refuse (pinned
frozen R01, Q12 r012 out-of-wall — restatement-grade in-wall).
PINSET-124: score_r23.py (score_r12.py + EXACTLY 3 line swaps,
diff-verified) 90/90 OK, 0 FAIL; split 26+36+24+4=90 EXACT (matches
A43 decomposition). proof_b3.py + score_r23.py exit 0. Frozen testlane
out/ + binaries untouched.

Hygiene — UPHELD in-allow. Single freeze 549d27ab all blocks, no edits
after FLUSH0. Both trees -std=c11 -O2 -Wall -Wextra, warnings 0/0.
Smoke s37-n000050-runs ret 50 both trees, live==recon==m38_live.
M38-LOG sha-equality itself restatement-grade (M38-LOG out of wall).

## (2) B4-GAP honesty — UPHELD (honest gap, verdict implications bounded)

Enumerated, NOT run, reasons stated: needs fullrun.py + oraclecache +
batterycorpus (M38-precedent forbidden lanes) + ~4968s wall (storm
~3min/turn). No silent substitute attempted — stated explicitly.
Per-slice DEC+ sums EXACT: 6+4+2+3+2+5+0+3+4+0+0 = 29 (cum 29).
S-A (8 P0 slices) / S-B (all 11) / S-C (all 11, conservative) /
S-D (all 11 / 77 seeds / 59752 cells) enumerated.
Proxies RUN, not fabricated: `make smoke` FRESH PASS 1232/0 88.2s
(matches M38 — restatement-grade match claim); S-A/S-B/S-C decode
surface covered EXACT-vector by B1-3. Carried same-freeze honestly:
`make unit` 933/0 + twobuild PASS/PASS (M38 FLUSH2/FLUSH5), NOT
re-ground, zero source delta cited. ENC 16794 / COMP 45.2% STRUCTURAL
not re-measured (enc untouched M35 u32; H4 dec-only +49/-0); future
fullrun ENC/COMP delta = build-contamination flag per TAIL-PLAN —
correct tripwire posture. Resume recipe filed (frozen M38 port_cli +
fullrun.py 11x7 + summary_fulltier.json anchors 59752/16794/DEC-0/ADV-0).
Verdict implication: full TAIL-GREEN NOT achieved; formal P0 close
still needs full-span S-D re-grind + ENC/COMP re-measure + R30 grade.
R23 claims decode-axis only — no overclaim.

## (3) CLOSE verdict justified on decode axis? — UPHELD-AS-SCOPED

"P0-R7R1 CLOSED on the decode axis + both M38 gaps CLOSED" is justified
AS SCOPED: B1 29/29 4-way + B2 COMP-381 exact (+RAW structural) + B3
all 6 legs green + no REOPEN-shape signal anywhere (zero flips outside
29-set by M36-vs-M38 sha set equality, zero drift on 352, zero pin
movement, zero warnings). Owed follow-up correctly framed as NOT a
reopen (parent-sanctioned full-span S-D re-grind + ENC/COMP re-measure).
Formal P0 close + TAIL-GREEN + G6/G5/dec98->99 grading remain with
R30 post-GREEN. No color moves claimed or implied — consistent with
#67 (10/21 HOLDS formally, R29 owns) and PUBLISH-R5 (NO, zero flips).

## (4) R30 — ABSENT (R29 fallback used)

REFRESH30-NOTES.md ENOENT; REFRESH29-NOTES.md read FULL instead.
R29 base (10/21 HOLD zero flips, P0-CLOSING in-lane, G6-HOLD-pending-
merge, F4->CLAIMED, A40-callout, ~98% HOLD dec98/enc94/ver99/pub55)
is the standing verdict basis; R23 does not contradict it. R30
verdict / R30-grade (P0-close grade post-GREEN + Q11-GRADE DIRECT +
R7-DIRECT first-hand + F3/F4 + R1/PINSET-DIRECT + R23-fold + re-derive)
still OWNS, not yet filed — no audit of it possible this round.

## (5) NEW findings + carry-overs

F1 (NEW, INFO): PUBLISH-R5 "R10-47/floors CARRIED-NOT-FAILED" +
"M38 != R7-tail (470-census + 59752 re-grind + ENC/COMP invariance NOT
in M38)" now PARTIALLY SUPERSEDED by R23: gaps CLOSED, 470-census
delivered (COMP exact + RAW structural); 59752 re-grind + ENC/COMP
re-measure still owed. R41/R30 must record the partial supersession,
not cite the R5 carry as current.
F2 (NEW, INFO): Vehicle reconciliation SOUND, no fork. PUBLISH-R5
"R23-tail? NO — TAIL-RUN-R1 owns vehicle" referred to TAIL-GREEN
vehicle ownership; R23 delivers Blocks 1-3 + B4-enumeration and does
NOT claim TAIL-GREEN. #67 reconcile adopted: R23 = decode-axis tail
evidence (folds at R30/R41); full re-grind + ENC/COMP owed under
TAIL-RUN-R1 or coordinator-named continuation. R30 grades completed
evidence, not label.
F3 (carry, OPEN): A42-N4 CC 60-vs-64 NOT reconciled by R23 (accept
sets/replicas/twins given, no 60/64 count definition). Still open —
full-tail must reconcile.
F4 (carry, OPEN): A42-N5 scorer formal acceptance still owed.
score_r23.py 3-swap pattern corroborated 2nd time (diff-verified,
90/90) — corroboration, not acceptance.
F5 (carry, INFO): A42-N8 freeze MET-in-substance (549d27ab verified,
no edits); re-verify at full-tail. A43-F2 b8-key: census adds no new
N-evidence beyond 29-set (B2 sha-set equality confirms 29-set); formal
fold rides R30. A43-F6/F7/F8 one-liners unaffected by R23.
F6 (carry, CHEAP): fresh `make unit` + twobuild re-run owed at
full-tail (R23 carried same-freeze honestly; #67 item 7 agrees).
F7 (carry): RAW-89 exact redrive owed at full-tail (path+structural
only in-wall). G21 merger queue extends: R23-tail-decode + PUBLISH-R5
rows ride H41 (G21 STALER-40/17 per #67).

Verdict: R23-close UPHELD on decode axis (B1/B2/B3 green verified
in-allow, B4 gap honest, CLOSE scoping correct). Formal P0 close +
TAIL-GREEN need full-span S-D re-grind + ENC/COMP re-measure + R30
grade. Next: re-grind (TOP) -> R41 (R23 + PUBLISH-R5 + #67 folds) ->
R30 grade.

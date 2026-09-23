# VERDICT-R79 — R78-ADOPT + L1L5-R1-FOLD + MAILBOX-0-ROW (R78-basis; 11/21 HOLD 0-flips, ~98%)

Date: 2026-09-18. Wall: verdict-lane. Reads (3 slots,
3 hit DIRECT): VERDICT-R78.md full DIRECT
(R78: 11/21 HOLD + L0-R1-fold + mailbox-0-row-
ends-L5310 + G21-96/20-DECLARED + pins-1..172)
+ ghidra-l1l5-R1.md full DIRECT (280 lines;
FIRST-FLUSH; L1-finder/BE/take/skip + zero-
lookahead + L5-3rep/3hash/lazy-A/B/C + 40-gate/
cost + L1/L5/L9-table + G1..G6-gaps; fold-graded-
HERE-§1) + MAILBOX.md tail DIRECT (L5309-5310:
R167-latest + ends-L5310-ZERO-new-rows +
R167-latest-STANDS; LANDED-intake-HERE-§2). FORBID
honored: no base search, no main LZMESH, no
evidence, no .c. No commits.

Basis: R78 11/21 + L1L5-graded-HERE + band-
SELECT-CONFIRMED + DEF-2-EXTENDED + SPECV9/v12/
CERT-R9/P117/P119-FOLDED/ADOPTED + R167-LATEST
+ G21-96/20-DECLARED + Q43-fold + LAZY-R2-fold
+ HASH-R1-fold + L9-R1-fold + Q47-fold + WINDOW-
R1-support + EMIT-R1-support + REP-R1-support +
L0-R1-support adopted whole. THIS round rules
DIRECT-IN-WALL: L1L5-fold (§1: records-graded +
support-grade-ONLY + 0-G-flips + 0-DEF-2-flips +
cross-lane-reads-recorded-as-method + new-pin-
173-followups) + mailbox-0-row-intake (§2: ends-
L5310 + R167-latest + G21-96/20-STANDS-no-new-
declaration). R78 carried (never re-graded). Zero
new lane legs; P119/P120-tracks + R168-grades +
A182-track + R132-grades + v12-full-body + Q42/
Q43/Q47-followups + R2-followups + HASH-R1-
followups + L9-R1-followups + EMIT-R1-followups
+ REP-R1-followups + L0-R1-followups + L1L5-R1-
followups + WINDOW-R1-followups + Q48-scope are
scope records, never pre-staged.

## 1. L1L5-R1-FOLD (body-DIRECT-280L-FIRST-FLUSH; verdict-fold-ONLY; 0-flips)

Body IN wall (DIRECT this round; grade-earned-via-
legs-not-brief). Method (RULED-HERE): RE-lane L1/
L5 round; NO fresh Ghidra runs (no project/dylib);
every claim re-derived FIRST-HAND READ-ONLY from
sibling transcripts tmp/ghidraenc/14-encdecomp-
270.txt (D:nnn) + 13-enclist-270.txt (E:nnn); L0-
R1 + lazy-R2 + hash-R1 + L9-R1 READ first (cites
below this-run's-own; prior-trusted items marked);
no evidence dirs, no .c port sources, no main-
LZMESH reads; base _msh_encode_buffer @0x25d2a0edc
imagebase 0x25d29f000; L1 @1210 via @1114-cmp#1/
@1120-b-E:162-165; L5 @1608 via @1128-b.eq-E:167;
loop-backs L1-@15e0-b.ls-E:472 + L5-@1d40-b.ls-
E:945 re-verified-this-run. Weight: RE-lane grade
(WINDOW-R1/LAZY-R2/HASH-R1/L9-R1/EMIT-R1/REP-R1/
L0-R1-precedent-§R70/§R72/§R73/§R74/§R76/§R77/§R78-
§1) = support-record-ONLY, never pooled legs
(probes-rule), never G-gate mover (probes rule).

(a) Records folded (RECORD-HERE, support-grade-ONLY):
L1-finder-order-@1210 (rep0-2B-head-ldr/sub/ldrh/
cmp-b.ne-@1278-E:225-231; rep0-hit-extend-from-2-
@1234-E:232-242-mov-#2-add#8-8B-loop-rbit+clz-
E:243-248-cbz-len0-@1278-else-marker-0-b-@137c-
TAKE-E:249-250-immediate-no-lazy-D:1561-1566;
hash-path-@1278-u64-M1L1-0x5d97cb4c1db10000-@127c/
1280/1284-E:252-254-mul-@1288-lsr-x25-@128c-
E:255-256-SINGLE-probe-ldr-@1290-E:257;
backfill-loop-@12a8-E:259-269-stores-only +
mov-P-E:270 + store-P-@12d0-E:273 + 6B-head-tst-
0xffffffffffff-@12d4-E:274-b.eq-@12f4-else-skip-
@12dc; extend-from-6-@12f4-dist-mov-#6-8B-loop-
rbit+clz-E:282-298; len-gate-@1338-cbz-@12e0-
E:299-300-then-BE-gate-BE-miss-@1378-TAKE-E:315-
B-rec-E:2051); L1-BE-hash-only-before-take (gate-
@1340-1374-E:301-314-dist+8≤pos-litlen≥1-u64xor>>
0x38==0-cbz-@1140; body-@1140-E:173-182-backlen-
clz-cap-csel-P−=backlen-L+=backlen-cbz-L0-@12e0-
else-TAKE-B-rec-E:2016-D:1632-1641-NO-lazy-after-
BE; rep-path-NO-BE-@1270-1274-direct-@137c); L1-
take-@137c (idx=−marker/4-hist-shift-rep0←new-
E:316-325; tail-@15dc-pos+=matchlen-E:468); L1-
skip-@12e0 (E:276-279-D:1612-1615) + loop-back-
@15e0 (add+9-cmp-ccmp-b.ls-@1210-E:469-472-B-rec-
E:2073-D:1618-1623-else-@15f0-b-@2c7c); L1-zero-
lookahead-§1.5 (full-span-E:225-473-NO-P+1/P+2-
probe-no-2nd-mul/lsr-no-ldrh-P+1-no-cost-idiom-
no-40-gate-no-cmp#0x27-all-paths-converge-@137c-
CONFIRMED-first-hand); L1-consts (M1L1-shift->>
x25-bits-18-big-only-4<<18; heads-rep0-2B-hash-
6B; min-rep-2-min-hash-6; NO-maxDistance-no-adrp#
0x3a4); L5-entry-@1608 (ldp/ldr-E:479-480-fall-
@1610-E:481) + finder-order-strict-first-hit-wins
(rep0-2B-E:481-488-D:281-284; rep1-full-4B-E:489-
493-D:307-308-extend-from-4-marker-−1-@172c; rep0-
extend-@168c-marker-0-@172c; rep2-full-4B-E:530-
534-D:334-335-extend-from-4-marker-−2-@172c; rep-
TAKE-gate-@172c-cbz-@17a8-E:552-any-len≠0-TAKE-
@1738-E:553-555-no-lazy-no-filter-no-BE-D:535-536);
L5-3-hash-@17a8 (muls/shifts-7B/5B/3B-w1=0x3779b100-
>>0x14-E:583-591-D:538-541; 3-SINGLE-reads-E:592-
594-D:542-544; backfill-loop-@17ec-E:595-613-
write-only-D:549-564; store-P-×3-E:618-620-D:569-
571; STRICT-cascade-7B-tst-b.eq-@1abc-E:621-623-
extend-from-7-UNFILTERED-@1b68 + 5B-tst-b.eq-
@1b04-E:624-626-extend-from-5-clamp-6-maxDist-
adrp#0x3a4-E:798-821-D:867-870-@1b60 + 3B-tst-
b.ne-@1d2c-E:627-629-extend-from-3-clamp-6-
maxDist-E:630-653-D:872/893-900-@1b60-b.cs-
@1d2c-E:822); L5-BE-@1b68 (len-gate-E:823-preconds-
E:824-838-D:596-599-cbz-@1d04-body-E:926-932-
backlen-cap-L+=P−=−fall-@1d20-restore-TAKE-lazy-
skipped-D:600-606); L5-40-gate-@1ba8 (cmp-0x27-
b.le-@1bbc-L≥40-TAKE-E:839-843-D:608-610) + cost-
0x24−clz(d+7)-E:844-849-D:611-614-bitlen+4-rep0-
no-dist-cost; L5-lazy-depth-2-3-stages-first-win
(A-rep0@P+1-2B-E:850-882-win-4(L−len1)+4<cost0-
TAKE-+1-E:924-925-D:615-646; B-SINGLE-7B-peek@P+1-
E:883-890-one-u64-one-mul-one-read-no-backfill-
no-store-no-filter-PEEK-vs-FULL-D:648-652-@1d58-
extend-from-7-E:947-965-win-cost1+4(L−len1)+4<
cost0-TAKE-+1-D:653-686; C-rep0@P+2-3B-E:891-924-
win-4(L−len2)+8<cost0-TAKE-+2-D:687-689-asm-win-
E:918-924; order-A→B→C-fallthroughs-E:882/890/
923); L5-all-lose-@1d20 (restore-TAKE-E:933-935-
D:718-722) + take-@1738-E:555-564 + skip-@1d2c-
E:936-940 + loop-back-@1d40-E:941-945-→@1610-
else-@2040-D:902-909; L5-consts (mults/shifts-per-
hash-R1-E:584-591; heads-0xffff/0xffffff/7B/5B/3B;
maxDist-@0x25d3003a4-clamp-6-b.cs-peek-NO-filter;
40-gate-0x27-cost-0x24/+7-lit-×4/+4/+8); L1-vs-
L5-vs-L9-table-§3-23-rows (rep/hash/bits/heads/
extend/filter/backfill/BE/40-gate/cost/lookahead/
A/B/C/order/all-lose/skip/guard/take; net-L1⊂L5⊂
L9-L1→L5-adds-rep1/2-3hash-filters-40gate-cost-
lazy-L5→L9-adds-bits-18→21-peek→full; BE/skip/
guard/rep-immediacy-identical); gaps-G1..G6 (G1-
no-fresh-decomp-transcript-cites-only; G2-26.5-
mirrors-uncompared; G3-stage-C-win-D:714-716 +
7B-extend-D:572-594 + take-litrun-D:726ff-not-re-
read-asm-covers-E:918-924-bodies-per-lazy-R2; G4-
dispatch-E:161-167-trusted-L0-R1-loop-backs-re-
verified; G5-L9-column-trusted-L9-R1-spot-only;
G6-hash-upper-movks+table-trusted-hash-R1-low-
halves+sites-re-verified). All FOLDED as filed
(never re-folded hereafter).
(b) G-gate/DEF-2-impact (RULED-HERE): NO-GO→GO 0
+ GO→NO-GO 0 + DEF-2-leg flips 0. L1L5 moves no
G-gate (support-record-ONLY-never-pooled-legs-
WINDOW/R2/HASH/L9/EMIT/REP/L0-precedent + probes-
rule; L1/L5-finder/BE/lazy/peek-support-carried-
emit-shape-close-no-owed-leg (G8-needs-
generalization + skew + G8-H3-probe/decoder-legs
— L1/L5-finder/BE/lazy/peek/cost/40-gate-is-not-
those-legs; G7-needs-decoder-grades — finder/lazy-
notes-are-not-decoder-grades; G3-needs-dist-
exclusion-pass — finder-shape/L1-vs-L5-vs-L9-
table-are-not-that-leg; G5-blessed-run/blocker-
legs-untouched; G19-no-sanitizer-legs-transcript-
only-no-execs-no-fresh-runs; G2-decoder-grades-
untouched); transcript-cites-are-support-cites-
not-fresh-Ghidra-legs). DEF-2: L1L5-u34-orthogonal-
closes-no-DEF-2-leg (DEF-2 = u34-definition/band/
pool/(lastL,k)/E01/L00; L1/L5-finder/BE/lazy/peek/
cost/40-gate-legs-are-not-u34-legs; pool-census/
decoder-legs-still-gate; L0/REP/EMIT/R2/HASH/L9-
support-never-DEF-2-leg-precedent-applies).
RULING: 0-flips-honest (fold + support-record +
G8-support-join + new-pin-173-followups; verdict-
immune beyond record).
(c) Cross-lane interaction (RULED-HERE): L1L5-
internal-L0/R2/hash/L9-read-RECORDED-as-method
(cites-this-run's-own-prior-trusted-marked; prior-
folds-never-re-folded-HERE). No-Q-body-in-wall.
A later R2 flush grades-on-its-own-body-never-
retro-folds-§1.
(d) Never-cite (RULED-HERE): NEVER cite L1-finder/
BE/zero-lookahead-as-G8-H3 / L5-lazy-A/B/C-as-G8-
H3 / stage-B-peek-as-full-probe-leg / 40-gate-as-
G8-H3 / cost-model-as-G8-H3 / L1-vs-L5-vs-L9-table-
as-dist-exclusion-leg / finder-shape-as-decoder-
grades / transcript-cites-as-fresh-Ghidra-legs /
dispatch-trust-as-re-verified / L9-column-as-first-
hand / hash-const-trust-as-captured / take-bodies-
as-re-derived / L1L5-corroboration-as-pooled-legs
/ L1L5-fold-as-blessed-run-leg / G3/G4/G5/G6-gaps-
as-closed.

## 2. MAILBOX-INTAKE (DIRECT L5309-5310; ZERO-NEW; ends-L5310; R167-latest-STANDS)

DIRECT-HERE: file ends L5310 (R78 saw L5310; +0
lines = 0 new rows). R167-latest-STANDS. R168 absent
(filed-or-flight-scope; never pre-staged).

(a) ZERO-NEW — CLEAN (append only; R78-§2-rulings
STAND, nothing to advance): R167-LATEST-BY-FILING-
chain + POSITIONAL-LAST (UNIFIED) CARRY. R51-§4a
INSERT-SECOND STANDS untouched. R52-§1b FILING-
ORDER-RULING STANDS untouched. R155/R156/R157/
R158/R159/R160/R161/R162/R163/R164/R165/R166/
R167 + #111-staging-tail INTACT (no drift;
reconverged first-hand-HERE: R167-L5309-5310-
DIRECT + R161..R166-splits-3+0-intact-§R78-§2a-
same-substance-no-fork; #111-staging-L5263-5271-
carried-via-R78-§2a-same-substance-no-fork). Never
cite R167-or-earlier-latest-as-current / R168-pre-
staged. Append-only: NO-NEW-VIOLATION (chain-
substance-INTACT-below).
(b) Row-record (intake-verify-ONLY, never re-
graded): no new row-record this round. R167-row-
record (§R68-§2b-via-R78-§2b) STANDS-as-filed.
R78-pin-158-R167-row-check CARRY-unchanged +
R78-pin-160-R168-intake CARRY-unchanged (still-
absent) + R78-pin-153-P118-slot CARRY-unchanged
(P118-body-still-owed; grade rides via adopt
P119→P118→P117).
(c) Chain/counters: R88..R167 row-substance-INTACT
(R78-§2c carries STAND, nothing to advance; R34-
window-CLOSED upheld 71st-round-via-R38-record;
R35/R37/R38-CONVERGENCE-HOLDS upheld; R34-verdict-
lane-count: 27th HOLDS-through-R167 as row-record;
never cite 25th/26th-graded-HERE) + publish-lane-
24th-via-P117-§R78-§2c (converge-check rides next-
merger, never cite either-as-refuting) + P109/P108
ASSERTED-carry (converge rides next) + P108/P107/
P106 + P107/P106/P105 CARRIED-converged + P113-
adopts-P112 + P114-adopts-P113 + P115-adopts-P114
+ P116-adopts-P115 + P117-adopts-P116 + P118-
adopts-P117 + P119-adopts-P118 ASSERTED-by-adopt
(§R78-§2c; converge rides merger). R130-DUPLICATE-
OPEN carried (triage-R130a/R130b ≠ XWALL-R130-HERE;
disjunct-RECORDED-never-conflate; cite NEITHER
triage body as the close). #108-counts: XWALL-40/
40-via-R111/R112 vs publish-43/43-HOLD (R132-row
states NO-#108-count; gap rides next-merger; never
cite either-as-refuting). #109 CARRIED-converged +
#110/#111-staging CARRIED (R59-grade + T5-R7-lifts
+ R55/R59-grades + v7-body + T5-R5/R6/R7-lifts ride
NEXT staging; RECOUNT-2→0 rides NEXT staging never
retro-fold) + #107 REMAINS-latest-refresh. Q25-
scope-track CARRIED.
(d) G21: NO new declaration (zero new rows): G21-
96/20-DECLARED-ACTUAL STANDS (R78-96/20 carried
unchanged; declaration advances ONLY on row-intake;
NEVER cite 95-or-earlier-current / 97/20-as-
declared-HERE; next row-intake declares 97/20).
(e) Publish-row-converge (NO new publish grades):
R166-P118-CLOSED + R167-P119-CLOSED row-records
STAND-as-filed (grades ride next via adopt P119→
P118→P117→P116; never cite graded-HERE; pin-161-
P119-slot CARRY). Verdict-lane folds STAND; no
fork. Publish posture NO-GO STANDS (0-flips).
(f) M39-freeze CARRIED + P55-346-CLOSED carries
(R132-P65-700-vs-2520-tension-CONVERGES-§R78-§2f-
no-fork — same-tension-row-restated; reopen ONLY
on new filed body). Verdict-immune.

## 3. JUDGMENT — STANDS + 0 FLIPS (vs R78 basis)

11/21 count UNCHANGED. Publish posture UNMOVED (NO).
G-gate flips 0. DEF-2-leg flips 0 (band-SELECT-
CONFIRMED carries; L1L5-support-never-DEF-2-leg-§1
+ L0-support-never-DEF-2-leg-carried + REP-support-
never-DEF-2-leg-carried + EMIT-support-never-DEF-
2-leg-carried + Q47-hunter-never-DEF-2-leg-carried
+ L9-support-never-DEF-2-leg-carried + hash-support-
never-DEF-2-leg-carried + R2-support-never-DEF-2-
leg-carried + Q43-hunter-never-DEF-2-leg-carried +
WINDOW-R1-support-never-DEF-2-leg-carried + LAZY-
R1-scope-never-DEF-2-leg-carried + mailbox-zero-
intake-never-DEF-2-legs-§2). DEF-2-EXTENDED STANDS
whole. L1L5-fold (§1: records + support-grade +
G8-support-join + pin-173) + mailbox-0-row (§2:
ends-L5310 + R167-latest + G21-96/20-STANDS) add
fold/scope-record/procedure ONLY.

## 4. POOLED (carried R78 §4 verbatim + L1L5-fold + 0-row-intake)

Emit-path tc≤2 = 2429 cells, 2281 listed-exact, 17095+
unlisted zero, 0 MISSES. (10,k): 556/556 exact. Band:
289/289 pool-rule-SELECT-CONFIRMED-§R55-1a (carries;
v7/v8-spec-text-CONVERGE-substance; pool-census-
SATISFIED-Q38) + Q36-legs + Q37-legs + Q38-legs-POOL-
CONFIRMED + TWIN-R3-legs + TWIN-R4-legs + T5-R2-STRIKE
+ Q26 3 crux + Q27 11 cells + Q25-sub-rule-superseded
+ Q28-pooled-legs-CONFIRMED-REAL + Row-(b) + Locus +
6+/8 + Q34 7/7 + Q35 21+148 (all carried R78-§4;
Q34/Q35 NEVER pooled until decoder grades) + Q39-
PILOT-legs-FOLDED + Q40-BATTERY77-legs-FOLDED +
BATTERY-COMBINED (DET-127/127 + RTself-508/508 +
RTcross-231/231 + E00-tc1-127/127 + HI-tc≥94-254/254
+ 635-encs + 127-seeds-f14000-14126-zero-overlap +
0-splits; all carried R78-§4) + v8-S5.6-pool-record-
CONVERGED + v8-S5.7-battery-10/10-DIRECT + P108/P110/
P111/P112-FOLDED-RECORDS-carried + P113-ADOPTED-RECORD-
carried + P114/P115/P116/P117-FOLDED-RECORDS-carried
(never re-fold) + P118/P119-ADOPTED-RECORDS-carried
(grades ride via adopt; never cite graded-HERE) +
CERT-R5-SOUND + CERT-R6-SOUND-ON-CHECKABLE + CERT-R7-
§2/§4/§6-CONFIRMED + CERT-R8-SOUND + CERT-R9-CONFIRMED
(all carried R78-§4; NOT pooled legs — spec record) +
v9-S5.7.e-first-hand-4/4-EXACT-carried + v10-PASS +
v11-PASS (both SUPERSEDED-by-v12; never cite current-
successor) + v12-PASS-GRADED (dual-merge-SUPERSET +
canonical-sole-v9-successor + 1363L; full-body-verify-
OWED-pin-157; NOT pooled legs — spec record) + Q41-
method-FOLDED-carried (results-owed — NOT pooled legs)
+ Q42-RESULTS-GRADED-carried (§R68-§1-via-R78-§4;
corrected-bands + 800/800-legs + structure-CONFIRM +
tiling-REFUTE-11-holes + F-RE-same; interp-REFINED-
by-Q43-§R71-§1c-no-retro-fold; hunter-lane grade-ONLY —
NOT pooled legs; followups ride pin-162) + RE-
CROSSCHECK-PIN-carried (support-note-ONLY; NOT pooled
legs — probes rule) + RE-LAZY-R1-UNGRADABLE-forever
(§R69-§1-via-R78; ENOENT + brief-claim-record-ONLY;
3rd-scope-carry-CLOSED-by-R2-supersede-§R72-§1c-NOT-
by-fold; NEVER fold/cite; pin-163-STRUCK-satisfied-
carried) + RE-WINDOW-R1-FOLDED-carried (§R70-§1-via-
R78; caps + W1..W8-legs + G1..G5-gaps; support-record-
ONLY; NOT pooled legs — probes rule; followups ride
pin-164; never re-fold) + Q43-RESULTS-GRADED-carried
(§R71-§1-via-R78; H-OFF0-CONFIRM + offsets/gapped-
REFUTEs + 2-OPENs + MOB-mobility + hole-field-map +
446-encodes; hunter-lane grade-ONLY — NOT pooled legs;
followups ride pin-165; 8188..91 + 7009..7016-legs-
SATISFIED-via-Q47-§R75-§1-hunter-record-not-pooled;
never re-fold) + RE-LAZY-R2-FOLDED-carried (§R72-§1-
via-R78; chooser-dispatch + finder-order + L5/L9-lazy
+ backward-extension + G1..G5-gaps; support-record-
ONLY; NOT pooled legs — probes rule; followups ride
pin-166; never re-fold) + RE-HASH-R1-FOLDED-carried
(§R73-§1-via-R78; hash-funcs + chain-tables + probe-
caps + rep-codes + G1..G5-gaps; support-record-ONLY;
NOT pooled legs — probes rule; followups ride pin-
167; never re-fold) + RE-L9-R1-FOLDED-carried (§R74-
§1-via-R78; L9-greedy-lazy + challengers-A/B/C + cost-
model + backward-extension + take-block + G1..G5-gaps;
support-record-ONLY; NOT pooled legs — probes rule;
followups ride pin-168; never re-fold) + Q47-RESULTS-
GRADED-carried (§R75-§1-via-R78; forge-CLOSE-oracle-
only + block-census-8/8/13/13 + edge-coords-4S/4M +
B-EDGE-SHARP + B-POS-STABLE/DRIFT-REFUTE + H-OFF0-
EDGE-REFUTE + B-STRIPES-REFUTE + Q46-RESID-OPEN +
VARIANT-class + 1967/3934-hunter-counts; hunter-lane
grade-ONLY — NOT pooled legs; followups ride pin-169;
never re-fold) + RE-EMIT-R1-FOLDED-carried (§R76-§1-
via-R78; take-OP-IDENTICAL + token-ADDITION + dist-
hash-only + lit/match-len-fields + stream-cap-gate +
block-packing + 0xff-end + L0-path + G1..G7-gaps;
support-record-ONLY — NOT pooled legs — probes rule;
followups ride pin-170; never re-fold) + RE-REP-R1-
FOLDED-carried (§R77-§1-via-R78; rep-9-window + probe-
order/markers + take-asm-identical + BE-hash-only +
@1140-correction + marker-table + G1..G7-gaps;
support-record-ONLY — NOT pooled legs — probes rule;
followups ride pin-171; never re-fold) + RE-L0-R1-
FOLDED-carried (§R78-§1-via-R79; dispatch + 5-insn-
stub + budget-chunking + trailing-lit-framing +
shared-end + @15f4-correction + L0-vs-other-table +
G1..G6-gaps; support-record-ONLY — NOT pooled legs —
probes rule; followups ride pin-172; never re-fold) +
RE-L1L5-R1-FOLDED-§1 (L1-finder + BE + take + skip +
zero-lookahead + L5-3rep/3hash + BE + 40-gate + cost
+ lazy-A/B/C + peek-vs-full + L1/L5/L9-table + G1..
G6-gaps; support-record-ONLY — NOT pooled legs —
probes rule; followups ride pin-173; never re-fold) +
mailbox-0-row-intaked-§2 (ends-L5310 + append-clean +
R167-latest, no fork; row-record, NOT pooled legs).
Pooled numbers RECONVERGED mailbox-lane via 0-row-
intake (ends-L5310 + append-clean-§2a + R167-latest,
no fork).

Counts: 1 fold direct (L1L5-support-grade) + mailbox-
0-row-intake (R167-latest-STANDS + append-clean) +
battery-127-pool-carry + G21-96/20-STANDS + pin-
resolutions 0 full (0 partial; all-carry; 1 new
pin-173).

## 5. Verdict table — 11/21 HOLD + band-SELECT + DEF-2-EXTENDED + dispositions + pins

GO (11, 0 flipped): G1 GO HOLDS + G2 GO HOLDS
(battery-det-note carries: DET-127/127 + RTself-508/
508; RE-confirm-determinism-note-carries-support-ONLY;
24-clean-decoder-grades still owed; TWIN-R3/R4-
framing-CLOSED-legs carry; v7/v8-framing-note carries)
+ G3 GO HOLDS (pool-CLOSED carries; v8-S5.6-record-
CONVERGES-note carries; TWIN-R4-BP1/BP3/JOIN chain as
support; Q43-H-OFF0-band-CONFIRM-JOINS-carried-§R71-§1-
as-support-record (bands-ONLY-consistent-with-carried-
SELECT; closes-nothing); Q47-B-POS-STABLE/block-census-
JOINS-carried-§R75-§1-as-support-record (bands-ONLY-
consistent-with-carried-SELECT; closes-nothing; NEVER
Q47-bands-as-G8-H3 / B-POS-STABLE-as-dist-exclusion-
leg); dist-exclusion-pass still owed) + G4 GO-STALE
HOLDS + G6 GO HOLDS (§3-pins qualifier; CERT-R5/R6/R7/
R8/R9-pointers-SATISFIED-carried + G6-census-leg-CLOSED
carries; v7-diff + Q38-body + SHA + R4-chain + §1/§3-
legs + lift-test + G7-yield + R167-record + R168-intake
+ A182/A131/P67-carry + P118/P119-bodies + Q40-H1/H3-
hunter + Q41-batches + Q42-followups + Q43-followups-
pin-165 + Q47-followups-pin-169 + L1L5-R1-fold + L1L5-
R1-followups-pin-173 + L0-R1-fold-carry + L0-R1-
followups-pin-172 + REP-R1-fold-carry + REP-R1-
followups-pin-171 + EMIT-R1-fold-carry + EMIT-R1-
followups-pin-170 + LAZY-R2-fold + LAZY-R2-followups-
pin-166 + HASH-R1-fold + HASH-R1-followups-pin-167 +
L9-R1-fold + L9-R1-followups-pin-168 + WINDOW-R1-
followups-pin-164 + v9-diff + R6/R7/R8/R9-formal +
v12-full-body + scratch-recheck-watch owed) + G7 GO
HOLDS + G9 GO HOLDS + G10 GO HOLDS + G13 GO HOLDS +
G15 GO HOLDS (o79-guard MANDATORY; 62880B gap persists)
+ G16 GO UNQUALIFIED HOLDS + wall GO HOLDS + iOS GO
HOLDS (CAVEAT-A/B + u32-fire-ENC + u18-cap owed).
Joins: L1L5-fold + L0-fold-carry + REP-fold-carry +
EMIT-fold-carry + Q47-fold-carry + L9-fold-carry +
hash-fold-carry + R2-fold-carry + Q43-carry + window-
carry + scope + 0-row-intake lane-side-recorded.

NO-GO (10, all HOLD): G5 NO-GO HOLDS, NARROWED-
FURTHER-carries (L1L5-fold + L0-fold-carry + REP-fold-
carry + EMIT-fold-carry + Q47-fold-carry + L9-fold-
carry + hash-fold-carry + R2-fold-carry + Q43-carry +
window-carry + scope + intake touch no blessed-run/
blocker leg; blessed-run + decisions + full-battery
still owed + TWIN-R3/R4-G5-NOT-checked carries + twin-
G5-extension-follow-up rides; narrowed pin STRUCK =
publish hard-blocker narrowed, never closed) + G8
NO-GO partial HOLDS, UP-in-red (P117/P119-lane-records
JOIN chain as support; verdict-grade-DONE-R60; RE-
confirm-S5.7.a/b-note-carries-support-ONLY; WINDOW-R1-
caps-JOINS-carried-§R70-§1-as-support-record (finder-
shape-ONLY; NEVER window-caps-as-G8-H3); SPECV5-
battery-10/10-JOINS-carried + SPECV6-S5.7.e-first-hand-
JOINS-carried + SPECV7/SPECV8-S5.7.e-verify-JOINS-
carried + V12-S3.7-merge-JOINS-carried + SPECV9-S5.7-
JOINS-carried + Q42-C-v8-band-CONFIRM-JOINS-carried-
§R68-§1c-as-support-record (bands-ONLY; NEVER Q42-
bands-as-G8-H3) + Q43-H-OFF0-band-CONFIRM-JOINS-
carried-§R71-§1-as-support-record (bands-ONLY; NEVER
Q43-bands-as-G8-H3) + Q43-H-FFC-SUPPORTED-JOINS-
carried-§R71-§1-as-support-record (mechanism-OPEN-D1-
owed; NEVER H-FFC-as-G8-H3 / supported-as-closed) +
Q43-hole-FIELD-JOINS-carried-§R71-§1 (tiling-REFUTE-
EXTENDED; hunter-record-ONLY) + RE-LAZY-R2-chooser/
lazy-JOINS-carried-§R72-§1-as-support-record (dispatch-
shape-ONLY; NEVER R2-chooser-as-G8-H3) + RE-HASH-R1-
mult/table/depth-JOINS-carried-§R73-§1-as-support-
record (finder-shape-ONLY; NEVER hash-mults-as-G8-H3)
+ RE-L9-R1-lazy/challengers-JOINS-carried-§R74-§1-as-
support-record (greedy-search-shape-ONLY; NEVER L9-
lazy-as-G8-H3) + Q47-bands/edges/forge-JOINS-carried-
§R75-§1-as-support-record (bands-ONLY; NEVER Q47-
bands-as-G8-H3 / B-POS-STABLE-as-G8-H3 / edge-sharp-
as-G8-H3 / forge-close-as-G8-H3 / VARIANT-class-as-
G8-H3) + RE-EMIT-R1-take/token/dist/packing/0xff-
JOINS-carried-§R76-§1-as-support-record (emit-shape-
ONLY; NEVER emit-identity/token-format/packing-shape/
0xff-end-as-G8-H3) + RE-REP-R1-rotation/probe/BE-
JOINS-carried-§R77-§1-as-support-record (matcher-
shape-ONLY; NEVER rep-rotation/probe-order/BE-shape-
as-G8-H3) + RE-L0-R1-dispatch/stub/chunk/framing-
JOINS-carried-§R78-§1-as-support-record (L0-path-
shape-ONLY; NEVER L0-dispatch/stub/chunk/framing-as-
G8-H3) + RE-L1L5-R1-finder/BE/lazy/peek/cost/40gate-
JOINS-§1-as-support-record (L1/L5-finder-shape-ONLY;
NEVER L1-finder/BE/zero-lookahead-as-G8-H3 / L5-lazy-
A/B/C-as-G8-H3 / stage-B-peek-as-G8-H3 / 40-gate-as-
G8-H3 / cost-model-as-G8-H3); generalization + skew
+ G8-H3 still owed; NEVER conflate Q40-H3-hunter-with-
G8-H3 / Q42-bands-with-G8-H3 / Q43-bands-with-G8-H3 /
Q47-bands-with-G8-H3 / H-FFC-with-G8-H3 / VARIANT-
class-with-G8-H3 / LAZY-chooser-claim-with-G8-H3 /
R2-chooser-with-G8-H3 / R2-lazy-with-G8-H3 / hash-
mults-with-G8-H3 / depth-1-with-G8-H3 / rep-rotation-
with-G8-H3 / rep-probes-with-G8-H3 / BE-shape-with-
G8-H3 / marker-table-with-G8-H3 / L9-lazy-with-G8-H3
/ L9-cost-model-with-G8-H3 / 40-gate-with-G8-H3 /
backward-extension-with-G8-H3 / WINDOW-caps-with-G8-
H3 / emit-identity-with-G8-H3 / token-format-with-
G8-H3 / dist-packing-with-G8-H3 / 0xff-end-with-G8-
H3 / block-packing-with-G8-H3 / L0-path-with-G8-H3
/ L0-dispatch-with-G8-H3 / L0-stub-with-G8-H3 / L0-
chunking-with-G8-H3 / trailing-lit-with-G8-H3 / L1-
finder-with-G8-H3 / L1-BE-with-G8-H3 / zero-lookahead-
with-G8-H3 / L5-lazy-with-G8-H3 / stage-B-peek-with-
G8-H3 / L5-cost-model-with-G8-H3 / mobility-with-Q42-
refuted) + G11/G12/G14/G17/G18 NO-GO HOLD (carry; zero
legs) + G19 NO-GO HOLDS, UP-in-red (P117/P119-records
+ R115/R113-pins JOIN chain; RE-pin-carries support-
ONLY (L1L5-R1-transcript-only-no-execs-no-fresh-runs-
§1 + L0-R1-transcript-only-no-execs-no-fresh-runs-
carried + REP-R1-transcript-only-no-execs-no-fresh-
runs-carried + EMIT-R1-transcript-only-no-execs-
carried + L9-R1-transcript-only-no-execs-carried +
hash-R1-transcript-only-no-execs-carried + Q47-oracle-
encodes-hunter-counts-not-sanitizer-legs); R6-exec
+ residuals + A49-F1 + remaining-battery/CLI/grammar
owed) + G20 NO-GO HOLDS (B1 owner-decision blocks
all) + G21 NO-GO HOLDS, 96/20-DECLARED-ACTUAL-
STANDS (§2d-no-new-declaration; next row-intake
declares 97/20; #108-staging + #109/#110/#111-
staging own queues, NOT declaration).

DEF-2 (u34 definition gate, NOT a G-gate): EXTENDED-
STANDS (R78-DEF-2 carried whole + L1L5-support-never-
DEF-2-leg-§1 + L0-support-never-DEF-2-leg-carried +
REP-support-never-DEF-2-leg-carried + EMIT-support-
never-DEF-2-leg-carried + Q47-hunter-never-DEF-2-leg-
carried + L9-support-never-DEF-2-leg-carried + hash-
support-never-DEF-2-leg-carried + R2-support-never-
DEF-2-leg-carried + Q43-hunter-never-DEF-2-leg-
carried + WINDOW-R1-support-never-DEF-2-leg-carried
+ LAZY-R1-scope-never-DEF-2-leg-carried + R167-0-
intake-never-DEF-2-leg-§2). 11/21 count UNCHANGED.

Counts: GO 11/21 + wall + iOS; NO-GO 10/21; G-gate-
flips 0; DEF-2-leg-flips 0; support-record-rulings 0.
Percent: dec99/enc94/ver99/pub55 carry. Headline ~98%
HOLDS (NOT 99%: R79 oweds rotating — P116/P117/P118/
P119-docket + R143..R168-grades + INSERT-forensics +
sweep-retire carried; JOIN v7-diff + Q38-body + SHA +
R4-chain + §1/§3-legs + lift-test + G7-yield + R167-
record + R168-intake + A182/A131/P67-carry + P118/
P119-bodies + Q40-H1/H3-hunter + Q41-batches + Q42-
followups + Q43-followups + Q47-followups + L1L5-R1-
followups + L0-R1-followups + REP-R1-followups +
EMIT-R1-followups + LAZY-R2-followups + HASH-R1-
followups + L9-R1-followups + WINDOW-R1-followups +
v9-diff + R6/R7/R8/R9-formal + v12-full-body +
scratch-recheck-watch owed; R97-P61-unsat stays
STRUCK-resolved; A158..A181-scope stay STRUCK-
resolved; HOST-DEAD + PARKED stay RETIRED; P55-
tension stays CLOSED).

F/I-dispositions (R78 carried whole + deltas):
- R78-F/I-DISPOSITIONS: CARRIED whole (never
  re-graded; every R113..R167-row/docket, R73..R132-
  INTAKE, #110/#111-staging, A118..A182, P64..P68,
  Q30..Q47, v7..v12, SPECV5..SPECV9, P104..P120,
  TWIN-R3/R4, U34-REEXAM, T5-riders, RIG/ORACLE/
  SWEEP/APPEND/CERT/DEF-2-edges, P88-R84..P119-R115-
  dockets, RE-WINDOW-R1/Q43/LAZY-R2/HASH-R1/L9-R1/
  Q47/EMIT-R1/REP-R1/L0-R1-folds STAND-as-filed; owes
  ride next).
- RE-L1L5-R1: FOLDED-§1 (L1-finder + BE + take +
  skip + zero-lookahead + L5-3rep/3hash + BE + 40-
  gate + cost + lazy-A/B/C + peek-vs-full + L1/L5/
  L9-table + G1..G6-gaps; support-record-ONLY;
  followups ride pin-173; NEVER re-fold; verdict-
  immune beyond record).
- RE-L0-R1: FOLDED-carried (§R78-§1; dispatch +
  5-insn-stub + budget-chunking + trailing-lit-
  framing + shared-end + @15f4-correction + L0-vs-
  other-table + G1..G6-gaps; support-record-ONLY;
  followups ride pin-172; NEVER re-fold; verdict-
  immune beyond record).
- RE-REP-R1: FOLDED-carried (§R77-§1; rep-9-window
  + probe-order/markers + take-asm-identical + BE-
  hash-only + @1140-correction + marker-table +
  G1..G7-gaps; support-record-ONLY; followups ride
  pin-171; NEVER re-fold; verdict-immune beyond
  record).
- RE-EMIT-R1: FOLDED-carried (§R76-§1; take-OP-
  IDENTICAL + token/dist/len + block-packing +
  0xff-end + L0-path + G1..G7-gaps; support-record-
  ONLY; followups ride pin-170; NEVER re-fold;
  verdict-immune beyond record).
- Q47: FOLDED-carried (§R75-§1; forge-CLOSE + census
  + stability + REFUTEs + RESID-OPEN + VARIANT-class;
  hunter-grade-ONLY; followups ride pin-169; NEVER
  re-fold; verdict-immune beyond record).
- Q46-body: NEVER-IN-WALL (Q47-internal-adopt-
  recorded-as-filed-§R75-§1c; never retro-folded;
  verdict-immune).
- Q45-body: NEVER-IN-WALL (Q47-forge-closed-oracle-
  only-without-read; scope; verdict-immune).
- Q48-scope: SCOPE-carried (candidates-filed-in-Q47-
  log-§Gaps; unrun; never pre-staged). Verdict-immune.
- Q44-scope: SCOPE-carried (candidates-filed-in-Q43-
  log-§Gaps; unrun; never pre-staged). Verdict-immune.
- RE-L9-R1: FOLDED-carried (§R74-§1; support-
  record-ONLY; followups ride pin-168; NEVER re-
  fold; verdict-immune beyond record).
- RE-HASH-R1: FOLDED-carried (§R73-§1; support-
  record-ONLY; followups ride pin-167; NEVER re-
  fold; verdict-immune beyond record).
- RE-LAZY-R2: FOLDED-carried (§R72-§1; support-
  record-ONLY; followups ride pin-166; NEVER re-
  fold; verdict-immune beyond record).
- RE-LAZY-R1: UNSAT-CLOSED-by-supersede-carried
  (§R72-§1c; ENOENT-UNGRADABLE-forever; NEVER fold/
  cite; verdict-immune).
- Q43: FOLDED-carried (§R71-§1-via-R78; hunter-
  grade-ONLY; 8188..91 + 7009..7016-legs-SATISFIED-
  via-Q47-§R75-§1-hunter-record-not-pooled; REMAINDER
  rides pin-165; NEVER re-fold; verdict-immune
  beyond record).
- RE-WINDOW-R1: FOLDED-carried (§R70-§1-via-R78;
  support-record-ONLY; followups ride pin-164; NEVER
  re-fold; verdict-immune beyond record).
- R168-scope: SCOPE (absent; filed-or-flight; never
  pre-staged). Verdict-immune.
- APPEND-R167-clean + APPEND-ONLY-§2a + NO-NEW-
  VIOLATION-§2a: RECORDED (0-row-intake; verdict-
  immune).
- P55-694-vs-346-tension: CLOSED (carried R78;
  346-STANDS; R132-flag-§2f-converge-no-fork; reopen
  ONLY on new body).
- Tensions/INFO (A119-35/35-vs-36, P64-513-vs-1492,
  P64-513-vs-1217, P65-700-vs-1614, P65-700-vs-2520,
  P64-3-way, #108-40/40-vs-43/43): RECORDED-INFO
  (carried R78; converge-checks ride next-merger;
  never cite any-as-refuting).

Tail pins still owed:
SATISFIED/STRUCK-HERE: R78-ADOPTED-whole +
RE-L1L5-R1-FOLDED-support-record-ONLY (§1; L1-
finder + BE + take + skip + zero-lookahead + L5-
3rep/3hash + BE + 40-gate + cost + lazy-A/B/C +
peek-vs-full + L1/L5/L9-table + G1..G6-gaps +
pin-173-NEW) + mailbox-0-row-intaked (§2; ends-
L5310 + R167-latest-STANDS; R78-§2-stands; G21-
96/20-STANDS-no-new-declaration) + 0-partials-
this-round.
OWED (R78-pins-1..172 carried/advanced + 1 new):
1.-12. R78-pins-1..12 CARRIED (= R77-pins-1..12;
  P56-grade still owed next).
13. R78-pin-13 ADVANCED (R113..R168-notes-bodies
  + R71..R132-tail-grades + A117..A182-checks +
  P59..P115-grades + R113/R114/R115-docket-joins;
  mailbox-0-row-R168-still-absent; L1L5-fold-joins-
  record; owed next-verdict/audit/probe).
14. R78-pin-14 ADVANCED (R114/R115-tracks-JOIN:
  A131/A132-checks + P67-grade + R80/R81-grades +
  R80/R81-advances + A133/P68-1st + A181/A182-
  checks + R132-grade + advance + disjunct +
  P67/P66-tracks + R168-intake-check-still-absent
  owed-next-never-pre-staged).
15. DEF-2-APPLY packet CARRIED-CLOSED-VERDICT-
  LANE (never verdict-blocker).
16. R78-pin-16 ADVANCED (R114/R115-docket-join:
  R80/R81-grades + A131/A132-checks + P67-grade +
  A133/P68-1st + P68..P115-grades + R80..R132-
  grades + A131..A182-checks; owed next-verdict/
  audit; R166/R167-row closes ride NEXT staging).
17./19./20./21./23./26./27./30./31./33./34./37.
  CARRIED (record-check pins; owed next).
18./32./35./36./47. CARRIED (R78 carry; owed
  next).
22. TWIN-G5-follow-up CARRIED.
24. R78-pin-24 ADVANCED (R132..R167-record-check
  + P119-converge-join; P118-adopt-advance).
25. T5-riders-R3..R6-track CARRIED (R2-STRUCK-
  closed; R3/R4/R5/R6-lifts ride next; R7-
  R152/R153-joins).
28. PROBE-REPRODUCIBILITY-HOLDS CARRIED (battery-
  DET-127/127-carries; retire rides granted-probe-
  round + audit).
29a. R130-DUPLICATE-RESOLUTION-OWED CARRIED (+
  XWALL-R130/R131/R132-disjunct-§2c).
29b. APPEND-ONLY-VIOLATED-SECOND CARRIED + NO-
  NEW-VIOLATION-§2a.
38. ORACLE-ALIVE-OPEN CARRIED.
39. OQ-SCRATCH-FIX + OQ-BREAK-POST-Q28 CARRIED.
40./41./42./43. CARRIED (R78-40/41/42/43; +
  R147-P99-grade joins).
44. SWEEP-CARRIED (L1L5-fold-§1-joins-sweep-watch
  + L0-fold-carry + REP-fold-carry + EMIT-fold-
  carry + Q47-fold-carry + L9-fold-carry + hash-
  fold-carry + R2-fold-carry + Q43-fold-carry +
  WINDOW-fold-carry + LAZY-scope-carry; retire
  rides audit + INSERT-no-impact-confirm).
45. Q34-P2/G2-DECODER-GRADES CARRIED.
46. P100-R96-docket CARRIED (R78-46).
48. P101-R97-docket CARRIED (R78-48).
49./50./51. R140/R141-checks + INSERT-forensics
  CARRIED (owed audit-lane).
52. Q35-DECODER-GRADES-OWED CARRIED.
53. Q28-pins-RECORDED CARRIED (R78-53).
54./55./56./57./59. CARRIED (R78-54/55/56/57/59;
  owed next-audit/merger).
58. Q36-FOLDED-RECORD (never re-fold).
60./61./62. R144/R145/R146-checks CARRIED.
63. P97/P96-INVERSION-converge CARRIED.
64..71. R78-pins-64..71 CARRIED (R147..R151-
  checks + P103/P104/P105-dockets).
72. Q37-FOLDED-RECORD (never re-fold).
73. P106-FOLDED-RECORD-claim CARRIED (P106-body-
  FILED; grade rides next-DIRECT; never re-fold).
74. TWIN-R3-FOLDED-RECORD (never re-fold).
75. Q38-FOLDED-RECORD (never re-fold).
76. P107-ADOPTED-RECORD-carried-DIRECT (P107-
  body-FILED; grade rides next-DIRECT; never cite
  graded-HERE).
77. R151-row-record-check CARRIED (owed next).
78. #110-staging-grades CARRIED (R55-grade + v7-
  body + T5-R5/R6-lifts; owed next).
79. P103/P102-chain-converge CARRIED.
80. Q37-22-clean-DECODER-GRADES CARRIED.
81. Q38-24-clean-DECODER-GRADES CARRIED.
82. P108-FOLDED-RECORD (never re-fold).
83./96./100./103. STRUCK-carried (stay struck).
84. R152-row-record-check CARRIED (owed next).
85. R153-row-record-check CARRIED (owed next).
86. P105/P104-chain-converge CARRIED.
87. P104/P103-chain-converge CARRIED.
88. P107-grade-DIRECT CARRIED (grade owed next-
  verdict-DIRECT).
89. TWIN-R3-G2-decoder-owed CARRIED (+ TWIN-R4-
  G2-framing-CLOSED-joins).
90. G6-bar-identity-note CARRIED (RULE-bar-
  STANDS + census-leg-CLOSED).
91. Q38-in-scope-517-518-caveat CARRIED.
92. Q39-FOLDED-RECORD (never re-fold).
93. Q40-FOLDED-RECORD (never re-fold).
94. v8-FOLDED-RECORD (never re-fold).
95. v9-battery-text-SCOPE CARRIED (still owed
  next spec revision).
97. Q40-H1-modes1042-trigger CARRIED (hunter-
  lane census owed).
98. Q40-H3-cross-matrix CARRIED (924-matrix
  UNRUN-if-ruled).
99./112./114./117. STRUCK-carried (stay struck).
101. P109-ADOPTED-RECORD CARRIED (grade rides
  next via adopt; chain P119→P118→P117→P116→P115→
  P114→P113→P112→P111→P110→P109; never cite
  graded-HERE).
102. P110-FOLDED-RECORD CARRIED (never re-fold).
104. R154-row-record-check CARRIED (A168-check +
  P106-grade + R119-grade + R119-advance owed
  next).
105. R155-row-record-check CARRIED (A169-check +
  P107-grade + R120-grade + R120-advance + P63-
  532-vs-1249-verify owed next).
106. #111-staging-grades CARRIED (R59-grade +
  T5-R7-lifts owed next).
107. P106/P105 + P107/P106-chain-converge
  CARRIED (converge rides next).
108. RE-CROSSCHECK-PIN CARRIED (support-ONLY;
  grade-impact-NONE; re-opens ONLY via future
  probe refutation).
109. G21-89/20-declaration STRUCK-satisfied-
  carried (stay struck; §2d-96/20-STANDS).
110. R156-intake-check STRUCK-carried (stay
  struck).
111. P111-FOLDED-RECORD (never re-fold).
113. A118/A119-record-checks CARRIED (owed next-
  audit).
115. TRIAGE-R73-grade-track CARRIED (grade +
  R73-vs-R70/R71/R72-advance owed next; NOT this
  verdict).
116. A121/P64-scope CARRIED (A121-CLOSED-check-
  owed + P64-next-carry-owed + A122-next-carry-
  owed; never pre-staged).
118. P113-SCOPE-SLOT ADVANCED (§2c-chain: grade
  rides next via adopt; body-never-in-wall; never
  cite graded-HERE).
119. R156-row-record-check CARRIED (A170-check +
  R121-grade + R121-advance + P63-fold-verify owed
  next).
120. R157-row-record-check CARRIED (A171-check +
  R122-grade + R122-advance owed next).
121. R158-row-record-check CARRIED (A172-check +
  R123-grade + R123-advance + P63-single-fold owed
  next).
122. R159-row-record-check CARRIED (A173-check +
  R124-grade + R124-advance + P64-3rd-carry-track
  owed next).
123. A174-scope STRUCK-satisfied-carried (stay
  struck).
124. SPECV5-owed-next CARRIED (v7-diff + Q38-
  DIRECT-body + SHA-verify owed next-audit/
  probe).
125. CERT-R5-formal-grade CARRIED (verdict-
  grade-formal + R4-chain + §2-legs owed next-
  audit).
126. REEXAM-lift-test CARRIED (narrowed probe-
  lane test + 573/512-tension owed probe-lane).
127. TWIN-R4-G7-yield CARRIED (recalibrated
  yield-prior owed twin-lane-if-extends).
128. R160-intake-check STRUCK-satisfied-carried
  (stay struck).
129. SPECV6-owed-next CARRIED (v9-full-body +
  v8-vs-v9-diff-direct + CERT-R6-formal-grade +
  v9/R6-staging-grades owed next-audit; never pre-
  staged).
130. V10-FORK-reconcile STRUCK-satisfied-
  carried (stay struck).
131. Q41-batches CARRIED (§R68-§1g-converge-via-
  R78: Batch-A/B + reruns + tally + standing owed
  next; body-or-10th-carry (9th-unmet-no-body-in-
  wall); never cite results-HERE).
132. P113-adopted-track ADVANCED (§2c: grade
  rides next via P119→P118→P117→P116→P115→P114→
  P113 adopt; P113-body-never-in-wall; never cite
  graded-HERE).
133. P115-SCOPE-SLOT STRUCK-satisfied-carried
  (stay struck).
134. R160-row-record-check CARRIED (A174-check +
  R125-grade + R125-vs-R124-advance + P64-4th-
  carry-track owed next).
135. A175-scope STRUCK-satisfied-carried (stay
  struck).
136. R161-intake-check STRUCK-satisfied-carried
  (stay struck).
137. V10-vs-V11-order STRUCK-satisfied-carried
  (stay struck).
138. P116-SCOPE-SLOT STRUCK-satisfied-carried
  (stay struck).
139. R161-row-record-check CARRIED (A175-check +
  R126-grade + R126-vs-R125-advance + P64-5th-
  carry-track owed next).
140. R162-row-record-check CARRIED (A176-check +
  R127-grade + R127-vs-R121-advance + R127-vs-
  R126-disjunct + P64-ailing-recovery owed next).
141. R163-row-record-check CARRIED (A177-check +
  R128-grade + R128-vs-R123-advance + P64-513-vs-
  1492-count-check owed next).
142. A178-scope STRUCK-satisfied-carried (stay
  struck).
143. R164-intake-check STRUCK-satisfied-carried
  (stay struck).
144. P117-SCOPE-SLOT STRUCK-satisfied-carried
  (stay struck).
145. R164-row-record-check CARRIED (A178-check +
  R129-grade + R129-vs-R127-advance + R129-vs-
  R128-disjunct + P65-ailing-recovery + 513-vs-
  1217/700-vs-1614-tensions owed next).
146. R165-row-record-check CARRIED (A179-check +
  R130-grade + R130-vs-R128-advance + R130-vs-
  R129-disjunct + P65-fold + 700-vs-2520-check +
  #108-40/40-vs-43/43-converge owed next).
147. A180-scope STRUCK-satisfied-carried (stay
  struck).
148. R166-intake-check STRUCK-satisfied-carried
  (stay struck).
149. Q42-results STRUCK-satisfied-carried
  (§R68-§1g-via-R78; stay struck; Q43-§R71-§1c-
  refinement-JOINS-no-retro-fold).
150. A131/P67-tracks SCOPE-STRUCK-satisfied-
  carried (§R68-§2b-via-R78-§2b; stay struck;
  checks + grades ride pin-158).
151. A179-scope STRUCK-satisfied-carried (stay
  struck).
152. V12-PASS-grade + CERT-R9-formal STRUCK-
  satisfied-carried (stay struck).
153. P118-SCOPE-SLOT ADVANCED (§2b; P118-body-
  still-owed (body-or-11th-carry; 10th-unmet-no-
  body-in-wall-0-row-intake); grade rides via
  adopt P119→P118; never pre-staged).
154. R166-row-record-check CARRIED (§R68-§R67-
  §4b-via-R78; A180-check + R131-grade + R131-vs-
  R129-advance + R131-vs-R130-disjunct + P66-fold
  + 513-vs-1217-vs-1492/700-vs-1614-tensions owed
  next).
155. A181-scope STRUCK-satisfied-carried (§R68-
  §2b-via-R78; stay struck).
156. R167-intake-check STRUCK-satisfied-carried
  (§R68-§2-via-R78; stay struck).
157. R9-record-check + v12-full-body-verify
  CARRIED (§R68-§R67-§1a-via-R78; R9-record-check
  + full-body + S5.7-sweep-132-sample owed next-
  spec-audit; never cite full-read-HERE).
158. R167-row-record-check CARRIED (§R68-§2b-via-
  R78; A181-check + P119-row-NO-NEW-GRADE +
  R132-grade + R132-vs-R130-advance + R132-vs-
  R131-disjunct + P67-fold + P65-700-vs-2520-check
  + R34-27th-converge + H-queue + A131/A132-checks
  + A133/P68-tracks owed next).
159. A182-scope CARRIED (§R68-§2b-via-R78-§2b;
  body-or-10th-round-carry owed next-audit (9th-
  unmet-no-body-in-wall); never pre-staged).
160. R168-intake-check CARRIED (§2; absent; owed
  next row-intake; never pre-staged).
161. P119-SCOPE-SLOT CARRIED (§2e; P119-body-or-
  grade-via-adopt-P119→P118 owed next; P120-body-
  or-10th-carry owed next-publish (9th-unmet);
  never pre-staged).
162. Q42-followups CARRIED (§R68-§1f-via-R78;
  true-edges-thru-sb10-SATISFIED-via-Q43 (§R71-§1;
  hunter-record-not-pooled); REMAINDER-carried:
  dealer/decoder-holes-D1 + H-FFC-mechanism + F1/
  F2 + extended-hole-census + sb10/11-interior owed
  hunter/decoder-lanes; new-Q43-items ride pin-165;
  new-Q47-items ride pin-169; new-EMIT-items ride
  pin-170; new-REP-items ride pin-171; new-L0-items
  ride pin-172; new-L1L5-items ride pin-173;
  verdict-immune beyond record).
163. RE-LAZY-R1-fold STRUCK-satisfied-carried
  (§R72-§1c; R1-ENOENT-UNGRADABLE-forever; body-
  DIRECT-arrived-as-R2-supersede (R2-§G5-ADOPTED);
  3rd-scope-carry-CLOSED-not-folded; 4th-carry-
  OBVIATED; stay struck hereafter; followups ride
  pin-166; never cite R1-folded).
164. RE-WINDOW-R1-followups CARRIED (§R70-§1-
  via-R78-carry; fresh-Ghidra-run confirm + 26.5-
  mirror-re-grep + L9-main-full-read + block-
  budget-cross-block-trace + E3/E7-prior-
  reverify owed RE-lane; verdict-immune beyond
  record; fold itself NEVER re-folded).
165. Q43-followups CARRIED (§R71-§1-via-R78 +
  §R75-§1; 8188..8191 + 7009..7015-legs-
  SATISFIED-via-Q47-STANDS (closed-forge-in-block/
  census; hunter-record-not-pooled); REMAINDER-
  carried: 7129..7900-census + 8177..8181 + 7936/
  8000/16336/32688-reseed + sb10/11-interior-census
  + sb6/sb8-deep-interior-stride + multi-seed-rows-
  364/509/510-fixity + hole-depth-seeding + H-FFC-
  D1-alignment-sweep + F3-TAIL-olen + true-edges-
  16376/16377-32760/top owed hunter/decoder-lanes;
  verdict-immune beyond record; fold itself NEVER
  re-folded).
166. RE-LAZY-R2-followups CARRIED (§R72-§1-via-
  R78; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-re-grep + G3-L9-main-7B/5B/3B-full-read
  + G4-block-budget-trace + G5-R1-closure-RECORDED
  owed RE-lane; verdict-immune beyond record; fold
  itself NEVER re-folded).
167. RE-HASH-R1-followups CARRIED (§R73-§1-via-
  R78; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-compare + G3-upper-movk-capture-x7/x30 +
  G4-take-body-first-hand-re-read + G5-L1/L9-
  single-ldr-opcode-cites owed RE-lane; verdict-
  immune beyond record; fold itself NEVER re-
  folded).
168. RE-L9-R1-followups CARRIED (§R74-§1-via-
  R78; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-compare + G3-take-block-litrun/token/
  budget-first-hand-re-read + G4-maxDistance-table-
  bytes-first-hand + G5-L1/L5-spans + hash-upper-
  movks + L5-vs-L9-stage-B-diff-first-hand-verify
  owed RE-lane; verdict-immune beyond record; fold
  itself NEVER re-folded).
169. Q47-followups CARRIED (§R75-§1-via-R78;
  6986/6994-s9-pre-length/phase/pattern + sb9-
  stripe-census-8+5-geometry/lower-edge-S-lead +
  fixed-A-sliding-window-d-keyed-confound-kill +
  8192+/sub-6970-sweeps + 8151-s15-gap owed hunter/
  decoder-lanes; verdict-immune beyond record; fold
  itself NEVER re-folded).
170. RE-EMIT-R1-followups CARRIED (§R76-§1-via-
  R78; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-compare + G3-stored-gate-field-resolve +
  G4-L0-var-flow-trace + flush-first-call-param-
  resolve + G5-Huffman-payload + dist-bitplane-full
  + G6-L1-emit-asm-locate + G7-unreachable-combo-
  decoder-probe owed RE-lane; verdict-immune beyond
  record; fold itself NEVER re-folded).
171. RE-REP-R1-followups CARRIED (§R77-§1-via-
  R78; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-compare + G3-init-bytes-data-section-
  capture + G4-L9-rep/BE-asm-first-hand-verify +
  G5-x6-setup-insn-locate + G6-rep-len-0/1-edge-
  trace + G7-aux-deadness-cross-function-escape-
  check owed RE-lane; verdict-immune beyond record;
  fold itself NEVER re-folded).
172. RE-L0-R1-followups CARRIED (§R78-§1-via-
  R79; G1-fresh-Ghidra-run-confirm + G2-26.5-
  mirror-compare + G3-budget-0x28-floor-rationale +
  G4-litpos-+2-rationale + G5-stored-gate-field-
  resolve-shared-emit-R1-G3 + G6-multi-block-
  resume-live-trace owed RE-lane; verdict-immune
  beyond record; fold itself NEVER re-folded).
173. RE-L1L5-R1-followups-NEW (§1; G1-fresh-
  Ghidra-run-confirm + G2-26.5-mirror-compare +
  G3-stage-C-win-D:714-716 + 7B-extend-D:572-594 +
  take-litrun-D:726ff-first-hand-re-read + G4-
  dispatch-E:161-167-first-hand-re-read + G5-L9-
  column-first-hand-verify + G6-hash-upper-movks-
  capture + table-bytes-first-hand owed RE-lane;
  verdict-immune beyond record; fold itself NEVER
  re-folded).

READS: 3/3 DIRECT (R78-full + L1L5-280L +
mailbox-tail-L5309-5310). 1 write (this file). No
LZMESH/contact. No commits.
VERDICT-R79-CLOSED.

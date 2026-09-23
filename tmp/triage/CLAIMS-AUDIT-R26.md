# CLAIMS-AUDIT-R26 — refresh26 + sanitizer-R2 + specappend rigor

Date: 2026-09-17. Auditor: cleanroom-re (this session). Wall: read_file ONLY
REFRESH26-NOTES + OPEN-FIXES + CLAIMS-AUDIT-R25 + SANITIZER-R2 + AMENDLOG tail
+ DECISIONS MERGE-M36 + MAILBOX tail. NO base search, NO main LZMESH, NO
evidence, NO .c. No commits.

STATUS: FINAL (all tasks; all allow-list reads done).

## T1 — refresh26 5+1+1 split audit (PRELIM, tails pending)

Claimed: 5 substance + 1 intake + 1 note, open 29.
(R25 30 -1 M36-CLOSED +1 T4-native-11 -1 dense-island-CLOSED; Q7 note
SUPERSEDED net-0; sanitizer note net-0; packer net-0; mailbox net-0.)

### The 5 substance closes — each justified?

1. AUDIT-R25 FOLDED FULL — PRELIM UPHELD. Triage's restatement of R25 T1-T4
   matches R25 text read direct: u6x counts/deltas (47/47+34-lines, 8/8,
   43/43 16-UP 0-DOWN, 422-census 103=45+58, F9c-baseline control), F7
   regression self-caught/repaired, B1 mechanism + 51B fail-open posture,
   caveats (n-small, tag11-FAIL ZERO traversal, armed-B1 ZERO post-fix R10
   traversal), gaps (1)-(3), M36-T5 soft spot (2 tag11 valids unnamed),
   Q7 UPHELD 890/6000, M36-checkpoint FAITHFUL + H1/HUNK-A nit + pack1
   timing note, weakest-1 = Q7-ABSENT SUPERSEDED, T4 experiment. All
   verified present in R25 as cited. Triage refinement (stay-OPEN 3 -> 6)
   is flagged OPENLY as triage's own narrowing correction, verdict
   unaffected — honest, note-grade. No fabrication signal seen.
2. SPECAPPEND-R11 FOLDED DIRECT — PRELIM UPHELD-AS-FOLD, second-hand check
   OWED (AMENDLOG tail not yet read). Triage claims normative NONE H45-H54,
   first-hand staleness flags correct, + honest intake-lag note (M36-T1T2
   and Task2 folds one-round-stale here, no content falsified). Structure
   matches R10/R11 pattern; content verification pending tail read.
3. M36-CLOSE T3-T6 — PRELIM UPHELD-AS-FOLD, citation fidelity OWED
   (DECISIONS MERGE-M36 not yet read). Internal coherence strong: 933/0
   EXACT with m24 19/0 + m26 24/0 pins, T5 47/47+8/8+o79 6/6+43/43,
   smoke PASS, racer re-check (dec stable 12:54, enc lane 5735->5983
   pack1-only excluded). Sequencing breach (sanitizer never ran pre-T3)
   recorded OPENLY, not buried — strong honesty signal. Must verify T5
   counts vs DECISIONS verbatim.
4. Q7-ANSWERS FOLDED — PRELIM UPHELD-AS-GRADE (second-hand BY DESIGN).
   Triage is explicit: Q7 file outside read-allow, cites audit-R25 T2
   grade + #36 rows only, never beyond. (a)-(e) restatement matches R25
   T2 + T2 SUPERSEDE note. Still-OPEN-6 vs audit's 3 refinement is
   disclosed. Grade: cite as audit-grade UPHELD, not direct — triage
   does exactly this. No overclaim.
5. GAPLOG-pack1 TASK3 — PRELIM UPHELD-AS-FOLD (lane file outside
   read-allow; fold claims S3.8-R1 111 lines, smoke-1 OK, HELD
   non-degenerate, compile clean, correctly excluded from M36). Content
   check impossible from allow-list; structural claims (header-DONE
   solver-HELD, P3-gated, M36-excluded) coherent with M36 T6 racer note.
   Grade: lane-report fold, weakest of the 5 by evidence distance.

Intake (#35+#36) + note (sanitizer-R2 absent 2nd miss, NOT close per T3b)
both correctly graded. NOTE: sanitizer-R2 EXISTS at read time (file read
direct this audit) — the "2nd miss / ENOENT" note is STALE as of this
filing; R26-fold of R2 owed (see T2). Triage could not have folded it
(R2 landed after refresh26 snapshot); not a triage error.

Split honest? PRELIM YES: 5+1+1 with never-bare-"5"-or-"6" hygiene,
open-29 arithmetic checks (30-1+1-1=29). Dense-island-CLOSED-inside-Q7
-1 is the only subtly-split item (close counted inside Q7 fold, then -1
on open count) — disclosed, net-0 ambiguity none. No close->note or
note->close inflation seen.

## T2 — sanitizer-R2 GO audit (PRELIM)

Verdict GO on M35 DUT (enc 5735 c605ad41 / dec 1751 e181dbf0 / port_cli +
lzmesh.h + Makefile =R1 hashes). Unit 933/0 under ASan/UBSan both
platforms (macOS Apple clang 21 + Linux gcc 12.2 docker). Corpus 2698 ops
(enc 496 ok/0 bad; dec 1341 ok/861 refuse/0 bad), 0 crash, 0 hits, 0
roundtrip mismatches. R1 F1/F2 carried lane-owned.

Coverage adequate? PROVISIONAL YES for M35-new-code (TC2 + B2 over-long):
Phase A 195 TC2 COMPs at EXACT lane-pinned sizes + self-decode exact;
Phase B 900 B2 forges with 540/540 byte-identical accept (c19 path
genuinely exercised) + 360 fail-closed + lenc-BYTES proof + 0 B2-DIFF;
Phase C R10-47 proxies + E1 + edges + multi-block incl 62880/62881/65536;
Phase D 80 mutant COMPs fail-closed-or-exact. TC2/B2 shapes representative
YES — pinned-size emits + over-long accept/refuse split + byte-count
semantics proof is exactly the new-code surface of M35 (enc-u32 SHAPE-R-TC2
+ dec-c19 B2-accept).

Gaps (all DISCLOSED by the file itself — honesty high):
- G1: F2 carried BY SIGNATURE only (33/34 clean + roundtrip-only trip =
  R1 pattern; frame re-capture blocked by ENV-1 staging-dir deletion).
  Downgrade: F2 is corroborated-not-proven on M35. Verdict unaffected
  (test-lane nit, zero port frames in R1).
- G2: STALE-1 — live portrepo moved mid-round (dec now 1879 2724056c =
  M36 u6x, enc still M35). R2 says NOTHING about M36 dec (u6x hunks
  F7-a5/F9c/HUNK-A/B, c19 accept-path on new tree, u32 566 lines still
  zero-coverage-per-triage). GO is M35-scoped; triage's GO-M34-STALE line
  must ROLL to GO-M35-STALE (M36), never cite R2-GO for M36.
- G3: ENV-1 (build/linbuild/pedchk deleted externally) — no M35 re-run
  possible; evidence = flushed logs only. Acceptable (logs flushed pre-
  deletion) but single-copy fragility noted.
- G4: No MSVC/BSD/32-bit/gcc-13/14, no source Darwinism scan (wall),
  unit blind spots test-lane-owed (corpus covers behaviorally).
- Gap vs R1: R2 CLOSES R1's M34->M35 staleness on enc+dec-delta; does NOT
  close u32-566-lines-zero-coverage or c19-escape-31-zero-executions as
  EXECUTION evidence beyond corpus behavior (B2 forges exercise accept
  path 540x — partial close of c19, full close needs R3 on M36).

PRELIM verdict: R2 GO UPHELD as M35-scoped (GO-M35, conditional on F2
signature + log-only evidence). Triage must fold as GO-M35-STALE for M36
(dec 1751->1879 delta uncovered), sanitizer on M36 still URGENT pre-R11.
Pre-T3 sequencing breach STANDS (R2 DUT=M35 predates M36 T3-T6; breach
is about M36-tree coverage, unaffected by R2 landing).

## T1-final — refresh26 5+1+1 (UPHELD, all five)

Tails read since DRAFT-1 (DECISIONS M36 T1-T6, AMENDLOG R11/R12, MAILBOX
#34-#38) confirm every prelim:

1. AUDIT-R25 FULL — UPHELD (verified vs R25 direct; restatement exact).
2. SPECAPPEND-R11 DIRECT — UPHELD. AMENDLOG R11 verified: normative NONE,
   H45-H54, u6x-LIVE + audit-R23/R24 + refresh23/24 + verdict-r18 +
   ios-R3 + packer-Task2 + M36-T1T2 + #34, 2 FIRST-HAND staleness flags
   both genuine (see T3). Triage's one-round-stale intake-lag note
   (M36-T1T2 + Task2) is honest and now confirmed: M36 T3-T6 CLOSED,
   Task3 filed.
3. M36-CLOSE T3-T6 — UPHELD. DECISIONS M36 verified T1-T6: T3 exit-0
   zero-warnings; T4 933/0 EXACT (m24 19/0 + m26 24/0 + q1-gate 20/0 +
   q1-skip 17/0 + b1-len 19/0); T4b selftest; T5 47/47+8/8+o79-6/6+
   43/43 (see T4-fidelity); T6 smoke + racer (dec 12:54 stable, enc
   5735->5983 pack1-only excluded). Mailbox #37 independently records
   the same T1-T6 with identical counts — second reader, same text.
   Sequencing-breach disclosure (sanitizer never ran pre-T3) confirmed
   as correct process record: M36 entry carries no sanitizer leg, and
   #38 agrees the breach STANDS even after R2 lands (R2 DUT=M35).
4. Q7 FOLDED (audit-grade) — UPHELD. (a)-(e) restatement matches R25 T2
   AND #36 Q7 rows AND #37 Q7-UPHELD rows (890 arithmetic
   5+45+197+227+130+4+110+95+48+0+0+29=890 verified in R25; K(n) and
   27+u pins verified in R25). Triage never cites beyond audit-grade.
   Still-OPEN-6 refinement disclosed as triage's own; #38 adopts it
   ("Still-OPEN-6 incl island-micro/dist-texture/packer-build per R26
   refinement") — downstream agreement.
5. pack1-TASK3 — UPHELD as lane-report fold (corroborated, not proven).
   #37 packer rows independently record the same Task3 content (111
   lines, worst-lane 225b, smoke-1 nbits97/32 used256, HELD, 5983).
   Both cite the same lane log, so corroboration-count is 1 source +
   2 readers — grade stays lane-report, correctly not upgraded by
   triage. Arithmetic check done here: 5983-5735 = 248 = 137+111
   (S3.7+S3.8) EXACT — line-count close supports the M36-exclusion
   claim. Weakest of the 5 by evidence distance (single-vector smoke,
   throwaway driver) but the claim as stated (header-DONE solver-HELD
   progress, VERDICT owed at P4) is proportionate — no overclaim.

Intake (#35+#36): staleness calls VERIFIED against #35/#36 text —
"T3-T6 PENDING / R25 ENOENT / Q7 miss / Task2-stands / audit-R25 ENOENT /
Q7-ungraded" all correctly SUPERSEDED-or-STALE. #35 cleanup-HOLD +
#36 READS-6/8 + R18-carry + L0-COMP lines correctly HELD.
Note (sanitizer-R2 absent 2nd miss, NOT close per T3b): TRUE at
refresh26 time (#36 READS 6/8: exactly the 2 ENOENTs) — UPHELD, and now
STALE-as-of-this-filing (R2 exists; #38 marks it SUPERSEDED). Triage
could not have folded R2 (landed after the R26 snapshot); not an error.
Split 5+1+1 HONEST; open-29 arithmetic 30-1+1-1=29 HOLDS. #38 adopts the
R26 fold wholesale with matching counts — no downstream dispute.

## T2-final — sanitizer-R2 GO (UPHELD as M35-scoped; line rolls to GO-M35)

DRAFT-1 prelim CONFIRMED, one sharpening from #38: #38 folds R2 as
GO-M35 covering "c19-executed (540x) + u32 NOW COVERED" — i.e. mailbox
closes the two execution gaps triage-R26 listed as uncovered FOR M35.
Agreed with one precision: executed-540x closes "ZERO executions"; the
c19a-escape-31 / c19b-tag-11 EXPLICIT legs stay owed (B2 forges are not
escape-31/tag-11 forges). Gaps G1-G4 (F2-by-signature, STALE-1 M36-move,
ENV-1 no-re-run, no MSVC/BSD/32-bit, no source Darwinism scan, unit
blind spots) all DISCLOSED by R2 itself; #38 carries ENV-1/STALE-1/F1/F2
verbatim — no hidden softening anywhere in the chain.
Required triage update (fold owed at R27): GO-M34-STALE -> GO-M35
(M35 fully covered; M36/u6x-128-lines still ZERO sanitizer executions;
never cite R2-GO for M36). Pre-T3 sequencing breach STANDS (R2 DUT=M35
predates M36 T3-T6; #38 concurs).

## T3 — specappend R11/R12 second-hand audit (HONEST, zero unmarked)

R11 (H45-H54, normative NONE): the 2 FIRST-HAND staleness flags are both
genuine corrections, verified against mailbox text — (a) #34 "DECISIONS
ends M35 (no M36)" (#34 L1471 verbatim) vs DECISIONS M36-T1T2 flushed;
(b) #33/#34 "Task1-only code-zero / a4 not started" (#34 L1501 verbatim)
vs pack1 Task-2 S3.7-R1 flushed (#35). All 8 entries carry claim +
proof-pointer + DUT; refresh23/24 + verdict-r18 + #34 folds are labeled
record-folds (reads of those records, not direct measurements) —
correct category, no stolen grade. Normative NONE holds (v2.md unedited,
proof/correction/wording only). UPHELD.
R12 (H55-H61, normative NONE; postdates R26 — folds R26 itself, so no
circularity for triage which folded R11 only): staleness flags all
FIRST-HAND genuine — #35/#36 "M36 T3-T6 PENDING" superseded (T3-T6
flushed, verified DECISIONS); "Q7 6th+ miss" superseded (#36 filed Q7);
"audit-R25 ENOENT / Q7 filed-grade-only" superseded (R25 filed, UPHELD);
"Task2-stands / no a5/header" stale (Task3 filed); "R25 ENOENT"
superseded (R25+R26 filed); R25 Q7-absent note superseded (R25 weakest-1,
R26 re-grades); R18 DUT=F9c stays STALE (carried correctly); audit-R25
"T3-T6 owed / T4 owner @ M36-T5" RE-POINTED pre-R11 (T5 ran without —
independently re-pointed by #37 too). Q7 line is DIRECT (Q7-ANSWERS
L14-144 read in spec lane — stronger than triage's audit-grade fold, no
conflict: both report (a)-(e) + Still-OPEN-6). M36 line DIRECT from
DECISIONS (counts match verbatim, see T4). Normative NONE holds.
UPHELD. Zero unmarked second-hand in either round.

## T4 — M36-T5 citation fidelity (FAITHFUL, all three citers)

DECISIONS M36-T5 (ground): "R10-47 valids 47/47 ACCEPT ret==raw EXACT
(vs added_r10.log) + REV-8 8/8 refused (incl all six 51B rows: 3
sig-path + 3 keyed-path = L0cap ARM cover) + o79-shape 6/6 identical to
lane a8 (all refuse 0/0) + MUT-SPOT 43/43 accept (all oracle=ok, zero
wrong-direction). Verdict-r18 proof bar met on the merged binary."
- Triage R26: same four counts EXACT, same six-51B split, same
  qualifiers; drops only "(vs added_r10.log)" + "rows". FAITHFUL.
- Mailbox #37: keeps even the "vs added_r10.log" pin. FAITHFUL.
- Mailbox #38: same counts in M36-carry rows. FAITHFUL.
- AMENDLOG R12: same four counts + "verdict-r18 bar MET ON MERGED
  BINARY". FAITHFUL.
T4-unit pins (m24 19/0 + m26 24/0 + q1-gate/q1-skip/b1-len), T3, T4b,
T6 racer (dec 12:54 stable; enc 5735->5983 pack1-only excluded), T1
118-line H1/HUNK-A/F9c/H2/HUNK-B/M23 composition — all match DECISIONS
verbatim across triage + #37/#38 + R12 (with audit-R25's H1/HUNK-A
double-name nit honestly carried everywhere). No count contradicts any
other count in any reader. Zero fabrication signal in the whole chain.

## T5 — ONE refutation experiment: M36-T5-FROZEN replay

TARGET (weakest load-bearing structure): M36 T5 is transient record-only
("rm after, zero files kept", DECISIONS M36-T5) — corroboration-count 1
as a TREE proof (lane-side F10b agrees on counts, but no kept artifact
lets anyone re-execute the tree leg). This is the exact single-source
class audit-R18 flagged for M34/M35-T5 and audit-R22 carried as the G2
caveat. P0 MERGED-in-tree rests on it.
PROCEDURE (zero NEW oracle decodes; port redrive + filed records only):
1. Freeze the M36 tree identity (dec 1879/68842B + enc 5735/206343B
   hashes, `make clean && make all` exit-0 log) and rebuild the T5 probe
   (redrive.c + port sources, cap 70000) from the filed T5 description.
2. Re-run all four legs vs the PORT-built M36 decoder: R10-47 valids
   (expect 47/47 ACCEPT ret==raw vs added_r10.log), REV-8 (expect 8/8
   refused with the six-51B 3+3 split), o79-shape (expect 6/6 identical
   refuse 0/0), MUT-SPOT-43 (expect 43/43 accept; oracle=ok legs taken
   from FILED verdicts, no new oracle contact).
3. ADD the omitted leg: M33 B1 lo-1/hi+1 re-run on single-L0 zeros-100
   (base both-accept + lo-1/hi+1 both-refuse both sides — M33 T5 pins).
4. FREEZE everything (redrive.c, vector bytes/hashes, per-row ret table,
   build hashes) as the kept T5 battery R11 re-executes.
FALSIFIERS (any one REFUTES): F1 any row flips vs the T5 record
(T5-record wrong -> P0-in-tree re-opens); F2 B1 lo/hi legs fail to
reproduce M33 (armed-B1 cover gap, not just code-untouched argument);
F3 any accept->refuse direction vs lane F10b (tree/lane divergence).
PASS = four legs byte-identical to record + B1 legs reproduce M33 +
frozen battery executable by R11. OWNER: q1-gate review pre-R11 (rides
with T4 + tag11-branch leg; may share the freeze artifact). Cost: builds
+ ~100 port-side redrives, zero oracle decodes.
HONORABLE MENTION (second-weakest, thinner evidence but correctly
non-load-bearing): pack1-TASK3 smoke-1 — single-vector (all-8s) round
trip via throwaway driver. Re-proof design (one line): reconstruct the
driver from filed S3.8 text, reproduce nbits97/32-used256-byte-ident
(F1: non-repro REFUTES the smoke record) + run one non-degenerate meta
(2+ length-values) expecting clean-fail on the stub (F2: accept or
misparse REFUTES the HELD posture). Owed at P4 battery, not pre-R11.

## FINAL VERDICTS

- Refresh26 5+1+1: UPHELD (all 5 closes justified, split honest,
  open-29 arithmetic holds; sanitizer note TRUE-then-STALE, correctly
  graded at the time; #38 downstream adoption corroborates).
- Sanitizer-R2 GO: UPHELD as M35-scoped (933/0 both platforms + strict
  34/34 + 2698-op corpus with TC2-pinned + B2-540x-executed +
  lenc-BYTES proof; gaps G1-G4 all self-disclosed; F2 downgraded to
  corroborated-not-proven). Required: roll GO-M34-STALE -> GO-M35;
  M36/u6x re-run still URGENT pre-R11; pre-T3 breach STANDS.
- Specappend R11/R12: HONEST (normative NONE holds; every staleness flag
  a genuine verified correction; zero unmarked second-hand; R12 Q7/M36
  lines direct, consistent with triage's audit-grade folds).
- M36-T5 citation fidelity: FAITHFUL (triage + #37 + #38 + R12 all match
  DECISIONS counts verbatim; no contradiction anywhere).
- Weakest claim + experiment: M36-T5 transient single-source tree proof
  -> T5-FROZEN replay (F1 row-flip / F2 B1-lo-hi / F3 tree-lane
  divergence), owner q1-gate pre-R11, zero oracle decodes.
- Gaps carried (unchanged, all honestly held): 62880B TRUE-vector absent;
  B1 hi-leg untouched; keyed sets n-small (overfit watch); tag11-FAIL
  branch ZERO traversal (R25-T4 experiment owed); armed-B1 ZERO post-fix
  R10 traversal (T5-FROZEN F2 + M33-leg re-run owed); pre-gates
  Pass0/R16/L0[6] UNRUN post-merge; SIB + triple-arm UNFROZEN pre-R11;
  sanitizer on M36 ASAP; unit blind spots TC1/TC2/trailing-short.
No fabrication signal anywhere in the audited chain.

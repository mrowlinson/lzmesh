# DERIVATION-HANDOFF-R38 — cross-wall promotion packet (merger applies without reading lanes)

Basis: ADDENDUM-R36 (Blocks A/B/C/D) + PROMOTE-R37.log (staged deltas + U6Z-ROW) + COMPVERIFY-R12 (B2-P1-CLOSE) + REFRESH24-NOTES (10/21 HOLD, G16 narrowed) + Q10-ANSWERS (N*=22, MOOT) + MAILBOX #49.
Target: root DERIVATION.md (other side's; unreadable from derivation lane). Merger maps anchors → lines.
Result R37: NO EDITS APPLIED (DERIVATION.md ENOENT from this lane). This packet stages everything.

## (1) Packet manifest

| # | Block | Source | Action |
|---|-------|--------|--------|
| 1 | A1–A6 (§2) | R36 + R37 staged | A1/A2(+caveat)/A3(+scope)/A4 stand; A5→COMPATIBLE; A6→CAP-SUSPECT |
| 2 | B1–B6 (§3) | R36 + R37 staged | B1(+R30-formal+R20-adjudicated); B2→PROVEN frozen-class-only; B3 fold→A5; B4 fold→A6; B5(+R21-filed); B6 stands |
| 3 | C1–C7 (§4) | R36 + R37 staged | C1(+T4/T5 flags); C2/C3 stand; C4(+R21-filed); C5→T2-both-legs; C6→VACATED; C7(+Q9/pack2/T4-split/T5/T6/T7/S5.13) |
| 4 | U6Z-ROW (§3 append) | R37 staged | Append verbatim (R19-compatible + u18-explained + M37-vacated) |
| 5 | D1–D5 (merge instr) | R36 + R37 staged | Anchors stand; D5 extended per #46; not executable from this lane |
| 6 | R12-ROW (§3+§4 append) | NEW R12-close | B2-P1-CLOSE + u18-spot record |
| 7 | R24-ROW (§4 append) | NEW R24 | 10/21 HOLD, G16 narrowed-not-removed, ver97-up-small |
| 8 | Q10-ROWS (§2+§4 enc append) | NEW Q10-MOOT | N*=22/Cmin=23/MOOT + gate rule + goldens + H1-blocked |

## (2) Per-block: anchor + verbatim delta + why

### A1 — anchor: any "M35-T5 ORACLE ACCEPTS 12/12" record row → tag SUPERSEDED-R36, point here.
> M35-T5 12/12 SUPERSEDED. "ORACLE ACCEPTS byte-exact 12/12" REFUTED where testable (Q8 §d first-hand): match-pos u=08 analog REF vs claimed ACC; lit-pos analog REF vs claimed ACC (incl lit u16/u254 class). UNREPRODUCIBLE elsewhere: bases out-of-wall, transient probe rm'd, bytes never kept → exact re-measure IMPOSSIBLE. u254-value native not found in hunt (zeros64/AABA100/AB50/ABC100/run22/altAB35: 36/00/3d/41/03/3c/0c/00); u254-short construction unguessable, no probe; u255 floors = minimal-5B, trivially accept per S3.13 min2 (no probe needed). Rule: never cite 12/12 as oracle-accepts again.
Why: closes false oracle-accepts record.

### A2 — anchor: after last oracle-accepts row. Append + #46 caveat.
> Q8-P1 oracle record (first-hand, oracle live, 53/200 decodes, 0 crash/nondet). Oracle REFUSES over-long-5B 30/30 legs, 0 ACC. Replicas (x3 sels identical): FLIP u=04 31B nat ACC exact → 35B forge REF; u19n24 u=02 25B ACC exact → 29B REF; n44 analog A18X2B22Y2 32B ln0=08 ACC exact → 36B u=08 REF; lit-pos u=00 ol REF. Controls 7/7 natives ACC byte-exact. Twins FLIP-pos0: u=2,3 twin ACC INEXACT / ol REF = DIVERGE same-dir-as-port; u=4 twin ACC EXACT (control) / ol REF = DIVERGE same-dir; u=18 twin REF / ol REF = AGREE-both-refuse vs port DIVERGE (port twin ACC) → FLAG A6. Agree-spots u=0,1,5,27,254 both-refuse 5/5, match port. 20/20 value-or-changed ol REF; 30/30 incl spots.
Caveat (append at merge): replica census = 6 exact + 1 n44 analog (L2R5-exact out-of-wall for Q8) — cite "6 exact + analog, 30/30 legs", never "all 9 R20 replicas oracle-refused".
Why: first-hand oracle-refuse record replaces second-hand accepts.

### A3 — anchor: S3.10 decode-through MUST-accept row. Append.
> S3.10 decode-through MUST-accept CLOSED-answered: does NOT hold on oracle — form/minimality gate, value-independent (RAW-lane FLIP, REPEAT-lane u19, lit-pos, n44 ALL refuse despite identical values + exact cursor end).
Scope note (#46): S3.10 frozen-class; Q17-precedent NARROWED (no over-long).
Why: closes S3.10 arbitration first-hand.

### A4 — anchor: c19 accept row. Append.
> c19 accept-ening revised: was oracle-DIVERGENT (fail-open direction); u6x/M36 restored agreement. Mechanism lane-owned (u6y). G6 c19-CLOSED-M35 note: RECORD REVISED per Q8.
Why: c19 record corrected per Q8.

### A5→R19-COMPATIBLE — anchor: R19-question OPEN row. Merge as ANSWERED, not OPEN.
> R19-COMPATIBLE (answered by u6z FLUSH2): R19 6/6+13/13 were count-consistent forges (b2_census.py L51-52 lenc+=4, L68-69 twins OL lenc=7/1B lenc=3); 73-vector rebuild reproduces R19 6/6+13/13 EXACTLY on BOTH trees incl M36-live (accepts exactly u=18/19/20, 45B). Compatible with Q8+u6y (native-class accepts, not over-long accepts). R19-B2-LIVE label DOWNGRADED record-only/second-hand history. Never cite as live.
Why: u6z answered the frozen-vs-consistent question; R19-question CLOSED.

### A6→CAP-SUSPECT — anchor: u=18 FLAG row. Merge as EXPLAINED P1 CAP-SUSPECT.
> u=18 EXPLAINED (u6z FLUSH1 + A30-T3): minimal-1B twin @cap31 ACCEPT 31B byte-identical port_v057.out / @70000 REFUSE = ds-cap prefix artifact; lane@70000 == oracle both-refuse. Merge as P1 CAP-SUSPECT with cap-controlled re-probe owed; S4.4-C17 bound + (floor,cap) sweep carry. Never cite as P0.
Why: u6z explains the port-looser direction; downgraded to cap-semantics INFO-track.

### B1 — anchor: B2-REFUTE P0-grade-pending row → tag old SUPERSEDED-R36, replace with:
> B2-REFUTE P0-grade-pending → P1-agreement (Q8 decides). Oracle REFUSES 30/30 first-hand; M36 port agrees (refuse); P0 set EMPTY (first time since slot created). P0 requires oracle-accepted bytes M36 refuses — set EMPTY on all reconstructions. Slot converts B2-OUT/P1-IN: 1 P0 → 0 P0; P1 1 → 2 (ZA-415 byte-stable + B2-P1); open 31 net-0.
Upgrades (#46): R30 triage FORMAL (P0-slot VACANT, open 31 net-0, revision+R19+u18 rows); R20-§3 ADJUDICATED (behavior legs STAND as agree-record; P0-grade classification REFUTED-as-P0).
Why: Q8 empties the P0 slot; P0→P1 conversion.

### B2→PROVEN — anchor: new PROVEN subsection (tag was PROVISIONAL in R36).
> Forge-method drift thesis PROVEN (u6y FLUSH2 gate-trace 9/9 + 83/83 M35-recon==M36; audit-A30 UPHELD frozen-class; u6z re-confirms live==recon full-file identical). R20 forges (bo==fo, modes0, cnt0=3) → B1 SKIPs (HUNK-B tc≠1) → fetch any_huf==0 && fo==bo early-return (Q1 UNREACHED) → replay 5B path ss[1].n=lenc=3 ss_byte bounds FAIL (C16) + C19-exact (len_used==len_count) off-by-4 ALWAYS. Gates CANNOT discriminate native-vs-forge (lanes/bo-fo/modes/counts/tok-bytes identical; only len-lane bytes + bo/fo +4 differ). Brief's HUNK-A premise predicted WRONG; refusal pre-existing C16/C19-structural IDENTICAL on M35 (same fetch/replay) → R20 "REFUTE" = forge-method drift (frozen counts), NOT u6x regression. R19/c19b/M35-T5 accepts predicted count-consistent forges. Q8 corroborates DIRECTION (refuse==refuse, zero regression signal). Scope: FROZEN-CLASS ONLY (A30-T1: CC-accept oracle leg MISSING — never bake lane-accept into battery).
Why: gate-trace + 83/83 + audit prove drift; frozen-class scope binding.

### B3/B4 — fold into A5/A6 answers above (no separate rows).

### B5 — anchor: G16 B2-qualifier row → P1-note.
> G16 B2-qualifier LIFTS → P1-note (R21: 10/21 HOLDS, zero flips). GO HOLDS narrow (fuzzdec-pool P0-verified; P1-415 carried as accept-leg backlog). Qualifier now: R19-question (u6y-owned) + u=18-flag (P1-track) + mechanism-unproven-until-u6y-VERDICT + R12-refuse-equality battery owed + standing R20 qualifications (T4/T5-FROZEN-hygiene/q1-gate/pre-gates + sanitizer-M36 + quiet-rig/LSan + tag11-FAIL-branch + R7R1-watch). WHY HOLD-GO (not flip, not hold-red): G16 flipped R20 on R11 proof; Q8 removes P0-threat inside qualifier without touching proof — qualifier downgrades, color cannot move (already green). WHY NOT UNQUALIFIED: mechanism UNPROVEN, R19 OPEN, u=18 OPEN, R12 owed. ~97% HOLD (dec98/enc94/ver96/pub55).
#46 note: R21 formal filed (10/21 ZERO flips, qualifier→P1-note RIGHT CALL); A30: R22 may drop mechanism leg only, keep R19-question + revision + R12 + u18.
Why: qualifier downgrades on Q8 without touching R11 proof.

### B6 — anchor: compverify-R20 §3 carry. Append as-is.
> Compverify-R20 §3 carried (port-side first-hand M36 8fcc95b8 frozen cmp-identical, NO oracle/lane contact). Replicas 0/9 ACCEPT (framing-validated 35B + twin-control green → REAL decoder refuse) + twins 25/29 agree + 4 DIVERGE (u=2,3,4,18) vs R19-M35 13/13 agree (3 accept + 10 refuse). M35-accept SECOND-HAND (R19 + sanitizer-R2 B2-540x via AMENDLOG-R13; M35 replay wall-blocked). S3.10 MUST-accept VIOLATED port-side. B1 trio HOLDS ONLY-96. Over-long NEVER re-proofed on M36 (M36-T5 no B2 leg; lane F10b no B2 leg). Q8 DOWNGRADE APPLIES: oracle leg now FIRST-HAND refuse (not second-hand accept); P0-class premise GONE; port==oracle AGREE.
#46: R20-§3 adjudicated — behavior STANDS, classification REFUTED-as-P0. Numbers unchanged.
Why: port-side record stands; P0 classification refuted.

### C1 — anchor: append after last filed round row.
> R11 P0-CLOSED campaign (DUT M36 8fcc95b8 == R7 freeze EXACT cross-pin; oracle 5bd4fef5 bit-identical R2–R11; harness md5-identical R2–R10; 107520 muts + 2240 valids = 109760 pairs ~223k execs 8 shards). 884→415: VALID 47→0 (closure 47/47) + MUT 837→415; added 0 (empty file); removed-469 == R10-added-469 SET-EXACT both ways; carried ZA→ZA 415 only. both-ok 27318→27787 (+469 == R9 EXACT); both-refused 81558 == R9+8. Sanity 109760 EXACT. Preview == campaign. Split 26 e00 (HUNK-A keyed-N + F9c ctx-arm) + 21 B1-side (HUNK-B tc==1) = u6x-LIVE prediction CONFIRMED on merged binary. REV-8 8/8 regen both-refused (3rd leg R9→R10→R11). Monotonicity 469/0/0/0. ZA-415 P1 byte-stable (append/dup/valid drained). SIB RETIRES by own rule. Gaps ×3 carry (62880B TRUE-vector absent F8-only; B1 hi-leg untouched; keyed n-small). 0 crash/nondet/DIFF/REV; expansion GONE.
#46: audit-R28 T2 process FLAG carries (pre-R11 gate ZERO evidence → T4/T5-FROZEN/q1-gate/pre-gates/sanitizer POST-hoc confirmatory, M31 warning STANDS); T4 T5-FROZEN→hygiene; T5 PAIR-PROV-NEW.
Why: files the R11 P0-close campaign.

### C2 — anchor: append after C1.
> Audit-R28 FULL: P0-CLOSED UPHELD. T1 drain UPHELD first-hand (884−469=415 EXACT, per-shard re-added, sym-diff zero both ways, 5 records + preview + stability, triple-lock R9/R10/R11 109760 EXACT). T2 comparability UPHELD behaviorally (415/415 bytes, pin char-identical, DUT=M36 record+behavioral, 0-new 3 legs) + PROCESS FLAG (pre-R11 gate ZERO evidence → T4/T5-FROZEN/q1-gate/pre-gates/sanitizer now POST-hoc confirmatory, M31 warning STANDS). T3 counts UPHELD (47/47 3 ways, 8/8 keys re-verified, 2240/2240 derived, sanity re-added). T4 TWO LEGS (R11 independent 109760 vs T5 ~100; T5-FROZEN DOWNGRADED load-bearing→hygiene still-owed; o79/MUT-SPOT T5-only record-only). T5 PAIR-PROVENANCE-REPLAY NEW (weakest = frozen-pair provenance: DUT sha↔M36 + oracle bit-copy; cmp + fresh make-B + re-redrive 469+8+10+3; F1 pin / F2 DUT / F3 repro; fuzzdec pre-R12). No fabrication anywhere.
Why: files the audit upholding R11.

### C3 — anchor: append after C2.
> R20 verdict (OWNS grade): 10/21 ONE flip G16 NO-GO→GO narrow/qualified (R15/R19 campaign bar EVERY element MET; narrow = fuzzdec-pool P0-verified + P1-415 carried; qualified = T4/T5-FROZEN/q1-gate/pre-gates + sanitizer-M36 + quiet-rig/LSan + tag11-FAIL-branch + R7R1-watch + triage-carried B2). G6 HOLD NO-GO UP-in-red P0-VERIFIED-on-fuzzdec-pools (R7R1 6+4 DEC untriaged Task3-pending BLOCKS flip; triage decides P0-tail vs out-of-scope). G2 GO HOLDS (R7 Task1 933/0 EXACT 6th leg; single-source caveat + T5-replay-EXTENDED carry). G5 NO-GO holds (R7 slices 0-6/11, decode-0 6-remain, single-build). G8 small-progress (Task4+Task5, STILL PRE-EMISSION, P3-gated, PACK1-COUNT-REPLAY at P4). G12 UP-HOLD. G19 GO-M35-M36-STALE MORE urgent (R11 DUT unsanitized). G21 STALER-8. Wall/iOS GO. R7-partial (Task1 DONE + freeze 8fcc95b8 == R11 cross-pin + probe DONE + dry-run REMOVED; slices 0-6 ENC 1586 == dry-run as-expected, DEC 6-remain R7R1 P0-WATCH). R19 demoted SUPERSEDED inline. ~97% UP-1 (dec98 UP-1 / enc94 HOLD / ver96 UP-1 / pub55 HOLD).
Why: files the R20 grade-owning verdict.

### C4 — anchor: append after C3.
> R21 verdict: 10/21 HOLDS formally, ZERO flips, ONE qualifier change (G16 B2-qualifier P0-grade → P1-note). G6 HOLDS (c19-record revised per Q8; P0-non-growth HOLDS — zero accept→refuse regression, R20 B2 legs re-read as agree-refuse; s313 CLOSED; #53/#58 STANDS; 62880B gap; B1 hi-leg; keyed n-small). G12 HOLDS (S3.10-arbitration leg ANSWERED first-hand by Q8 → folds into G16-P1-note support, not a G12 flip). G2/G5/G1/G3/G4/G7/G9/G10/G13/G15/G8/G11/G14/G17/G18/G19/G20 hold (G19 nuance: sanitizer-R2 B2-540x-exercised fold stands as port-side EXECUTIONS — M35 ran the accept path; only M35-T5 oracle-accepts half refuted-testable). G21 STALER-9 (§2/§3/§4 refresh12-basis, rewrite owed — THIS addendum). Wall/iOS GO (#43 + R29 "Q8/u6y absent" SUPERSEDED). Open 0 P0 / 2 P1 / 31. ~97% HOLD (Q8 leg gained, record-debt found, net wash; decoder holds 98 — agreement already the held position, R7R1-watch caps).
#46: R21 FILED direct (10/21, zero flips, ~97% HOLD, G21 STALER-9); #44/#45 restatements FAITHFUL.
Why: files R21 zero-flip hold + qualifier change.

### C5→T2-both-legs — anchor: REPLACE any R12-planned accept-expectation row (tag old SUPERSEDED-R36).
> R12 RESCOPED (post-u6y; A30-T2 RESOLUTION binds expectations): keeps BOTH legs — (a) frozen-census (Q8 30-shape, expect port==oracle REFUSE) + (b) CC where expressible with ORACLE-FIRST expectations. Never cite u6y count-consistent prescription bare. PAIR-PROVENANCE-REPLAY FIRST + same pools/seeds/pinned oracle + B2 battery Q8 30-shape census asserting port==oracle REFUSE + u=18 twin spot + 0-new gate + REV-8 standing + R11-lineage. Doubles B2-P1-close. (Supersedes R29 rerun-2 accept-expectation; R29 reruns 1/3/4/5/6/7/8 carry.) T1 CC probe still needs a home (Q9-ext vs R12-oracle-leg; coordinator routes).
Why: A30-T2 binds both-legs expectations; expectation inverts accept→refuse-equality.

### C6→VACATED — anchor: M37 conditional row. Merge as VACATED, not conditional.
> M37 VACATED (u6z VERDICT: NO-DEFECT; forge-drift confirmed 3 ways; P1-close via R12). Never cite M37-pending as M37-needed.
Why: u6z verdict resolves the conditional — no defect, no merge.

### C7 — anchor: append after C6. Carries + #46 updates.
> Carries (no new evidence). R7 stalled HOLDS (e00.zip infra missing; 14/77 seeds; ENC cum 3130 DEC cum 10; Task3 triage owed, gates G6). R29 substance carried (R11-fold + audit-R28 + R20 + R20-B2-tracked; triage fold owed R30). L0-COMP HOLDS coordinator-owed sufficient-as-open (Q8 touches nothing ticketed; decision UNBLOCKED decoder-axis; addendum owed; e00 43B LANE-OUT, e00 RAW n+6). a13/a14 ZERO bytes. #53/#58 STANDS (no wrap probes at Q8 — len-lane over-long + twin/minimal forms only, not wrap). G21 counters: 19 mailbox-rounds / 9 verdict-refreshes stale at R21 (coordinators pick one counter; STALER agreed).
#46 updates: R7 stalled HOLDS (14/77, e00.zip infra, Task3 owed, gates G6); L0-COMP UNBLOCKED-decoder-axis (addendum owed); a13/a14/a10/a11 zero bytes; #53/#58 STANDS (no wrap probes at R11 either); pack2 oracle-gate GREEN + PRECEDENCE AMBIGUOUS (A-vs-B distinguisher 5x'A' → merge battery decides); Q9-REQUEST filed 21/60 (Q9b retry running); T6 enc 6130→6356 +226 unexplained (packer lane to confirm); T5 R30-visibility fork (reconcile at R31); T7 wording fix; S5.13-cite watch (S5.13 ABSENT in SPECFINAL-v2, S5 ends S5.9 — Q8/R30 cite "S5.13 min2"; record hygiene).
Why: carries unchanged rows + #46 intake so nothing silently drops.

### U6Z-ROW — anchor: §3 append after B-rows.
> u6z NO-DEFECT FINAL (base LIVE 1879/68842B mtime 12:54 + u6y + Q8 + R20/R19): R19-COMPATIBLE — R19 forges were COUNT-CONSISTENT (b2_census.py L51-52 lenc+=4, L68-69 twins OL lenc=7/1B lenc=3); 73-vector rebuild reproduces R19 6/6+13/13 EXACTLY on BOTH trees incl M36-live (accepts exactly u=18/19/20, 45B); R20 "REFUTE" = forge-method drift (missing lenc+=4), NOT u6x regression; zero M35→M36 delta on 83 R20 + 64 CC + 73 R19 vectors. u=18-EXPLAINED — twin1B @cap31 ACCEPT 31B byte-ident port_v057.out / @70000 REFUSE = ds-cap prefix artifact; lane@70000 == oracle both-refuse; Q8 §e flag explained (CLI cap semantics out of scope). M37-VACATED — forge-drift confirmed 3 ways (R20-frozen refuses BOTH trees C16/C19-structural; Q8 oracle refuses 30/30 lane==oracle==port; R19-CC accepts reproduce BOTH trees); P0 DEAD; forcing frozen-accepts needs fetch/replay/C19 surgery (write-forbidden + fail-open + oracle-divergent). P1-close via R12. ZERO edits (live cmp-identical to u6y dec_m36.c; -fsyntax-only + full -O2 -Wall -Wextra clean). Owed: (i) CC-vs-oracle leg untested (A30-T1; predict oracle-refuse, P0-opposite); (ii) R11 battery MUST use count-consistent forges (reconcile A30-T2 both-legs); (iii) m24/unit rerun needs port repo; (iv) M35-T5 exact re-measure impossible; (v) REPEAT-len over-long inexpressible (carried); (vi) S5.13 absent in v2 (no dependency).
Why: the NO-DEFECT verdict closing B2-frozen; P1-close rides R12.

### R12-ROW (NEW) — anchor: §3 append after U6Z-ROW; §4 append after R24-ROW (or with it).
> R12 B2-P1-CLOSE (first-hand, DUT pair M36 tree-A frozen + tree-B fresh make-B + lane dec + live oracle oq8). Block1 PAIR-PROVEN: A==B cmp-silent, sha256 8fcc95b8… == R11 DUT pin EXACT; fresh make-B rc0 zero-warnings rebuild-identical; dec 1879/68842B + enc 5735/206343B pins exact; lane-vs-port 43B ONE comment line L1317 (behavior-neutral, proven by census); smoke e05-"test" 10B + run22 23B COMP + SELF exact; 469+8+10+3 re-redrive INPUT-GAP wall-blocked (standing carried). Block2 Q8-CENSUS 30/30 REFUSE-agree (oracle-live == A == B == lane, x3 sels + 2 API caps; 6 rep + 12 ol + 10 spot + lit + n44) + controls 7/7 ACC-exact + 9/9 inexact-twin byte-agree; 49 oracle decodes MISS 0/49. Block3 u=18 SPOT-CONFIRMED: full-cap 4-way REFUSE agree; cap31 artifact byte-pinned A==B==L==b (A28 X2 B inexact); small-cap port-looser trunc-prefix → INFO lane-owned (P0-opposite, minimal-form not over-long). Block4 LINEAGE-HELD: smoke+enc live-exact, DUT exact, campaign/REV-8/unit carried 0 contradictions. Block5: P0 EMPTY on every redriven shape (49 census + 24 spot + pins); B2-OVERLONG-REFUSE CONFIRMED forge-drift artifact (u6z/Q8); M37 stays VACATED; S3.10 re-proven-live 30/30. Gaps owed not divergences: (i) 469+8+10+3 bytes; (ii) CC-vs-oracle untested; (iii) small-cap semantics INFO; (iv) unit-rerun needs port repo; (v) M35-T5 re-measure impossible. Ledger: 53 live oracle + 322 CLI + 200 API, 0 crash/nondet.
Why: closes B2-P1 + u18-spot with live three-way proof.

### R24-ROW (NEW) — anchor: §4 append after C-rows/R12-ROW.
> R24 verdict: 10/21 HOLDS formally, ZERO flips. G16 GO HOLDS narrow — NARROWED not removed: DROPPED B2-P1-census leg (GREEN-verified) + u18-spot leg (RECORD-only close); KEPT CC-vs-oracle UNTESTED (T1 gates) + M35-T5 T4-split revision owed + 469+8+10+3 wall-blocked + standing R20 quals. Never cite G16-unqualified / CC-tested / 469-redriven / M35-T5-revised. G8 NO-GO PRE-EMISSION HOLDS (qualifier ADVANCES on Q10: mootness + N*/Cmin + COMP goldens; H1 BLOCKED, zero HUF, emission bytes ZERO). G6 HOLDS R7R1-gated. G2/G5/G1/G3/G4/G7/G9/G10/G13/G15/G11/G14/G17/G18/G20/G12/G19 hold; G21 STALER-12. ~97% HOLD (dec98/enc94/ver97-UP-small/pub55). Open 0 P0 / 1 P1 (ZA-415; B2-P1 CLOSED-verified, u18 INFO) / 28 verdict-tracked pending R33 formal (Q11-docket +1 expected).
Why: files R24 grade — B2-P1 close narrows G16, verification ticks up.

### Q10-ROWS (NEW, enc) — anchor: §2 append (oracle-encode rows) + §4 append (campaign rows).
> Q10 leg-d (alleq boundary, 18 encodes): N*=22 EXACT (n=21 RAW, n=22 COMP); Cmin=23 (all alleq-COMP outlen 23, bo=fo=12); Cmin 23>16 → precedence A-vs-B PROVEN MOOT at container layer (no n<=10 input can go COMP; keep oracle order=A + comment owed). First-COMP golden d06 23B: 01160000000c000c0041070c49000100010001000000ff (tag01|ds22|bo12|fo12|lit41|tok07|len0c|modes4900|tc/lc/litc0100,dc0000|END; 1+21=22 ✓). FRAMING NOTE: NOT pure min-size — crossover n+6>23 ⇒ n>=18 but flip at n=22 (saves-5; n=21 saves-4 stays RAW). Gate ≈ savings>=5 or n>=22 floor; follow-up owns rule.
> Q10 leg-e (T5-at-scale, PARTIAL e5-only; e1-e4+e6 wall-blocked need Q9 b1/b3): e5 n=510 COMP 80B modes 0x0008 tc2/lc8/litc44/dc2, pads RULE-PAD1 clean, NO HUF. "Scale forces HUF" REFUTED for matchable layouts. T5-at-scale COUNT-REPLAY golden = e5 bytes. H1 golden len[44] STILL BLOCKED.
> Q10 leg-f (periodic, 4/4 COMP, zero HUF): single-token ⇒ REPEAT (f1/f2/f3), distinct ⇒ RAW (f4 07/47). Goldens: f1 29B / f2 32B / f3 49B / f4 25B.
> Q10 leg-g (entropy): g3 LCG-512 RAW 518 HIT — size-driven framing HOLDS; g1/g2 COMP 285/289 explained (match-structure, controls mis-specified, not a falsification).
> Q10 budget 26/60. ZERO HUF in 26 encodes. GAPS: (1) e1-e4,e6+len[44]x2 need Q9-read grant; (2) no HUF vector exists → H1/H2-rollback unpinned (Q11: low-match high-u forcing vectors); (3) framing-gate rule follow-up. A32-F1 half-bounded wording now CLOSED (N* pinned); A32-F2 30th-leg staging flag SATISFIED by R12 (own 30-enumeration 6+12+10+lit+n44).
Why: first packer proof (MOOT + N*/Cmin + COMP goldens); closes A32 wording flags.

### D5 prohibited-cites (extended) — anchor: DERIVATION cite-rules section.
R36 list + #46 extensions: "all 9 R20 replicas oracle-refused" (use 6-exact+analog); "G16-GO B2-clean" (use P0-lifted/P1-note-carries); u6y-landed (partial, u6z owns VERDICT); B2-closed (P1-agree→now CLOSED-verified per R12 — cite "B2-P1-CLOSED per Q8/u6z/R12"); R23-Q10-pending as current (Q10 FILED); G16-unqualified / CC-tested / 469-redriven / M35-T5-revised; H1-pinned / HUF-emitted / e1-e4-answered / enc-reverified / N*-unpinned.
R36 base list stands: 12/12 as oracle-accepts; R19-B2-LIVE as live; u=18 as P0; M37-pending as M37-needed; u6y-landed (until VERDICT — now VERDICT-filed via u6z); Q8-pending (filed P1); 9/21 or 96% (R19 basis); 98%.

## (3) Application order + conflict notes

Order: (i) A1 strikes/tags + A2/A3/A4 appends; (ii) A5/A6 as ANSWERED/EXPLAINED (not OPEN); (iii) B1 replace-with-history + B2 PROVEN + B3/B4 folds + B5 + B6; (iv) C1→C7 in order; (v) U6Z-ROW; (vi) R12-ROW; (vii) R24-ROW; (viii) Q10-ROWS; (ix) D5 extensions; (x) counters: §2/§3/§4 basis refresh12 → R38-closed (mailbox #49, verdict R24, triage R32, Q8-P1, Q10-filed, R12-close).
Conflict checks (merger must verify against DERIVATION current text):
- If DERIVATION already has an R12-planned accept-expectation row, REPLACE it (tag SUPERSEDED-R36) — do not append C5 alongside.
- If DERIVATION already carries a post-R21 G16 qualifier row (R22/R23), reconcile: R24-ROW narrows further (drops B2-census + u18-spot); keep CC + T4-split + 469-gap + R20 quals.
- If DERIVATION M35-T5 section already revised (T4-split applied), keep revision; A1 tag must still point at it.
- B2 tag must read PROVEN frozen-class-only, never PROVISIONAL; scope line (A30-T1) mandatory.
- C6 must read VACATED, never conditional.
- Q10-ROWS are the first enc-oracle rows — if DERIVATION §2 is decode-only, create the enc-oracle subsection; do not force into decode rows.
- Counts: open 0 P0 / 1 P1 / 28 verdict-tracked pending R33 formal (triage owns; R32 formal says 30/2-P1 pre-R12-close — R24 verdict-tracks the 2 P1-closes; note the pending-R33 status, do not overwrite triage's formal count).

## (4) Staleness statement

Rounds covered → current: R36 addendum closed mailbox #44 / verdict R21 / triage R29 / Q8-P1. R37 staged #45/#46 deltas (R30-formal, R20-adjudication, u6z verdict, A30 resolutions, Q9/pack2/T4-T7/S5.13 intake). This packet adds R12-close + R24 (verdict) + R32 (triage via #49 restatement) + Q10-filed + #49. G21 counter at last read: STALER-22/11 (#49) → STALER-12 (R24 tmp/ count). After merger applies: §2/§3/§4 current through R38; next round re-opens counter. NOT covered: R22-direct fold (second-hand only), R33 fold (owed), R30 full fold (T5-fork remainder #44/#45+FLUSH2/3+pack2), CC-oracle leg (homeless), Q11 (not filed), R7-resume (stalled).

## Gaps (merger / coordinator owned)

- G1 TARGET: DERIVATION.md ENOENT from this lane — merger applies all blocks.
- G2 R30-visibility fork (A30-T5): #44/#45/R21 cite REFRESH30 ENOENT yet R30 exists in triage lane — reconcile at R31/R33.
- G3 CC-oracle leg unhomed (A30-T1/A31-C2): Q9-extension (headroom 36-26=10 if Q10 spent from same cap — coordinator confirms) vs R12-oracle-leg.
- G4 Q10 e1-e4+e6 + len[44]x2 need Q9-b1/b3 READ GRANT (wall-lift or coordinator re-issue).
- G5 469+8+10+3 byte re-redrive wall-blocked (gap, not divergence; R21 490/490 stands as byte-proof).
- G6 M35-T5 T4-split revision still owed (record-only, ZERO decodes) + m24/unit rerun needs port repo.

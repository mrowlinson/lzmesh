# LANE-P19-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: PROGRESS (partial), landed — primary MISSED, NO SHIP

P19 ships nothing: no SEP win exists anywhere this wave.
Target cell text enc L9 Apple-lead +5.0% -> +4.9% still
SEPARATED (cool back-to-back, load 1.18, 0 refusals);
0.1pt move is pipe-floor noise, not a close. lane-4:
332615fa -> 84cabbbf (FF) + this report. Verify branch
lanes/p19-verify @ f26dc75b: PASS 5/5, NO SHIP stands.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP nothing in port/ (merged port/src == base EXACT,
  diff 0 lines, `port/src/lzmesh_enc.c` md5 5585ce81).
  Killed code held out: S-T0LAZY (+106/-11) + S-ESCLAZY
  (+35/-25) never entered the union; markers 0 in port/src.
- HOLD S-T0LAZY as KILLED (pack c4e07a74): n70 0 SEP /
  24 OVER, L9 -0.1% OVERLAP, neutral + 106 lines.
  Ceiling (+0.5%) unrealized. Not shippable.
- CLOSE S-ESCLAZY permanently (pack 3a6c1c17, 2nd kill):
  SEP-slower on spanhoist (P18 L5 -1.3%) AND on
  spanhoist+T0 (L9/L5/L1 -0.5/-0.7/-1.0 SEP- direct
  smoke). Two independent SEP-slower readings = true
  negative interaction with spanhoist, not noise.
  Ceiling (~0.5%) below noise+interaction bar. Done.
- CLOSE red 8 (first-hand beds, all builds fresh):
  B-DIRECTFULL whole (DIFFs text+Mixed e09 @char2, +732B)
  + 6 legs (dirnoh3/h2/h1, spanlegh3/h2/h1, all DIFF e09)
  + SPANCOST loop surgery (stores ~100%, rare ~0, no
  residual >0.2%; SPANHOIST took the micros). Every i5
  store leg load-bearing; parse-side elision EXHAUSTED.
- REVERTED S-DIRECTDEL stands reverted (tree == base):
  cut on stale-green chain, VOID (see infra lesson).
- SHIP README fold (merged-tree CURRENT on Air, cool
  pair n70 + Apple n70 + PGO n70). Apple-lead set stays
  1 cell (text L9 +4.9% SEP). NO-CLAIM margins: txtL1
  +68.8, txtL5 +49.9, mxL9 +67.3 (all SEP). PGO 14SEP/
  10OVER, caveats txtL0 -1.3 SEP- + txt-dec-L0 +8.3
  OVERLAP (suspect-opt run1, downgraded to NO-CLAIM).
  Hot pair +10.2% disclosed with cause, not quoted.
- SHIP memo docs (HINT-P19-LASTCELL, docs-only,
  consumed). Q/A: red Q1 answered by memo2 (1Q/1A);
  0 open p19 Qs at close.
- ROUTE A1 B-PARSESELF to P20 (memo2 ANSWER-p19-red-1):
  parse-self 34.4% timer-split bed, ownerless. Only
  live vein left (pack split/emit tapped ~0; red
  parse-side CLOSED). P20 needs parse-self whale >=3%
  or project banks NO-CLAIM again. Memo bets ride
  along: B lazy-index wave / C block-split ride.
- CRITERION: primary MISSED — text-L9 gap NOT flipped,
  NOT overlap (+4.9% SEP, bands disjoint). FULL 0 NEW
  held (91=91 row-level NEW=0 FIXED=0). Second arm HIT
  (closes >= 2: 10 mechanism closes banked — red 8 +
  pack 2). NO-FLIP: criterion via second arm only.

## Verification table (verify lane f26dc75b, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| TREE IDENT | PASS | port/src base->merge diff 0 lines; enc.c md5 5585ce81 @base blob == @merge worktree == @Air both twins; cmp base-blob vs worktree BYTE-IDENTICAL; killed markers (S-T0LAZY/S-ESCLAZY tags, cutlog, t0have) 0 hits; non-tmp diff = port/README.md only. Parent re-ran diff/md5 first-hand: match |
| CORRECTNESS (Air) | PASS | fresh oracle 24/24 sha 1e627ce5 byte-IDENT pin (md5 cc1e7e4b, all 5 committed oracle files same). FULL 91=91 NEW=0 FIXED=0 (16/16 chunks, shards 0/0/17/13/24/11/17/9 EXACT committed); hold 3=3; fresh 9=9; units 1076/0 x4 0 FAIL; smoke 12/12 OK fail=0; builds rc=0 0 warnings; own n70 0/24 identity; PGO bytes 12/12 first-hand (no committed merge byte-log existed — closed here); own 20 finding sets byte-identical to merge committed |
| TSV REPROS | PASS | cmp.py 9/9 whole-file EXACT (merge 5: n70 0/24 + smoke 9/15 n=2 noise + fold-hot 24 SEP +10.2 + fold-cool 24 SEP +4.9 + pgo 14/10; pack 4: n70-t0 0/24 + smoke-t0 8/16 + smoke-combo 16/8 + smoke-t0vsc 13/11 L9/L5/L1 -0.5/-0.7/-1.0 SEP-). Committed verdicts match merge-LANE numbers in all 9 txts |
| A/B SPOT (Air) | PASS | cool pair quoted: load 1.18, 20/20 PASS exit 0, 0 refusals, text-L9 +4.9% SEP (39.75v41.69). Hot pair NOT quoted: load 2.64-2.67/2.54-2.57, text-L9 +10.2 SEP (38.13v42.01), depression 4.1% ~4% as claimed; 3x 39.7 cool readings agree. PGO cmp-pgo.txt 14/10 exact: L1/L5/L9 +11.9/+9.9/+19.9, dec +47.8/+46.7/+46.3, L0 -1.3 SEP-, dec-L0 +8.3 OVERLAP suspect run1; fold-pgoab 20/20 PASS load 1.30 |
| README TRACE | PASS | 24/24 cells == cool-txt medians to 0.01 (all 6 rows); gap +4.9% SEP, was-+5.0 P18 prior ✓; margins +68.8/+49.9/+67.3 recomputed ✓, priors +69.4/+50.6/+66.6 ✓ base; kill cites resolve; byte note carried + first-hand backed (smoke 12/12 + FULL 91 NEW=0); PGO cells + caveats exact; thermal disclosed w/ cause; all 9 cited paths resolve at merge tip — no P18-style filing gap; 0 refusals (grep exit=[^0] empty, merge+pack+verify) |

## Infra notes

- Seventh wave under v2 shape (single n70, readme folded
  into merge): verify PASS 5/5 first try, no rework.
- ERRATUM (merge-LANE prose, verdicts unaffected, evidence
  left as-filed — correction recorded here): LANE-P19-MERGE
  §0 claims identity-n70 "uplifts all -0.1..+0.1%";
  committed cmp-n70-merge.txt actual is -0.9% (mixed-dec
  L1) .. +0.2% (mixed-enc L5), all 24 OVERLAP. 0/24
  verdict + "timing-clean" stand. No PGO byte-log was
  committed in merge evidence (pgo-build.log only);
  verify closed 12/12 first-hand. pgo-build.log carries
  1 benign llvm profile warning (rc=0).
- THERMAL ARTIFACT CAUGHT: hot fold pair +10.2% SEP at
  load ~2.6-2.8 (port 38.13 depressed ~4%) vs cool pair
  +4.9% (load 1.18, port 39.75). Same-binary trend
  38.13->39.71->39.75 as box cooled. Rule banked: never
  fold within ~15min of batteries/PGO build without a
  cool-down + load check. Both pairs committed; README
  quotes cool, discloses hot.
- STALE-CHAIN LESSON (red, load-bearing, proven): macOS
  GNU make 3.81 has 1s mtime granularity — sub-second
  cp+patch+make prints `up to date` and tests a BASE
  COPY. First 7/7 smokes + directfull FULL were
  tautologies (VOID); S-DIRECTDEL cut on the false
  green, then reverted. Rig now rm's objects + asserts
  enc-rebuilt (stale-proof.txt committed). Pack warned
  + re-verdict under fresh binaries.
- No P18-style filing gap: all 9 README-cited paths
  resolve at tip. Verify-branch evidence kept on
  lanes/p19-verify (not lane-4). Air clean: /tmp/p19v +
  tgzs removed (verify); /tmp/p19merge + ev tgz removed
  (merge). Repo @ ed9443a8 clean both.
- P20 queued: txtL9 +4.9% SEP remains THE cell. Only
  route: A1 B-PARSESELF (34.4% timer-split) + memo bets
  B/C. Pack-side structural remainder ~0.

## Next: push -> P20 (A1 parse-self whale hunt on txtL9 +4.9% SEP, gap still open)

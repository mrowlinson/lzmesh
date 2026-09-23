# AUDIT-R135 — R115-SOUND-R115-only + R116-absent-3x-scoped-out + R37-NEW-BASIS + R34-26th + #108-PASS-5/5+44/44 (0 faults, 6 INFO)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH115-NOTES full DIRECT
(205 lines: A131-CLOSED + A132-CLOSED + R81-
INTAKE-CLOSED + A133-STAGED-UNSAT-1st, split
3+0+1unsat + #108-PASS-5/5+44/44 + R35-HOLDS +
R34-26th) + REFRESH116-NOTES absent-3x-ENOENT
(initial + retry-x2 per brief → SCOPED-OUT-
R115-only-HERE) + VERDICT-R37 full DIRECT
(413 lines: DEF-2-FLIP + 11/21-HOLD-0-G-flips +
~98% + Q23..Q27-chain + spec-bar + R113-row-
intake + R112-unsats-confirmed + #108-PASS-
42/42 + G21-80/20) + MAILBOX tail DIRECT
(L5050-5121: R92..R115 rows first-hand; R115-
row L5120-5121 NEW-closer; file ends L5121 =
R115 body; queue-L4971-4979 + #107-zone-
L4923-4967 second-hand via R113/R114/R115-
row-records-first-hand-HERE converging per
lane-read-window). FORBID honored: no base
search, no main LZMESH, no evidence, no .c.
No commits.

## 1. Soundness: R115-SOUND-R115-only (R116 scoped out)

- A131-CLOSED-UPHELD (R111-SOUND + R112-SOUND
  + R35-HOLDS + R34-24th-there + 0-faults-6-
  INFO + #108-PASS-5/5+42/42-there; resolves
  R114-A131-unsat-1st; 221L; row-record
  L5121 converges notes-record same-
  substance-no-fork; A131-correct-at-A131).
- A132-CLOSED-UPHELD (R113-SOUND + R114-
  absent-3x-scoped-out-2nd-there-SUPERSEDED-
  by-R114-FILED + R35-HOLDS + R34-24th-
  there + 0-faults-6-INFO + #108-PASS-5/5+
  43/43-there; first-close; 154L; row-
  record converges; A132-correct-at-A132;
  see I4 for R34-24th-vs-25th timing).
- XWALL-R81-INTAKE-CLOSED-UPHELD (R79-delta
  + P57-unsat-1st-record + R83/R84-NEW +
  R70..R84-carries + #107-INTACT-TAIL +
  #108-queue-5-UNTOUCHED; 722L; intake-
  verify-ONLY-never-re-fold; supersession
  chain exact: ends-L5028→L5118, R83/R84-
  rows-FILED, P57-converges-R85-row (I5),
  R34-5th→26th-via-R35, R45/R46-STAGED→
  R83/R84-rows; R81-correct-at-R81).
- A133-STAGED-UNSAT-1st-UPHELD (absent-3x-
  HERE-per-R115; storm-timing-no-fault;
  converges-prior-pattern; 2nd-round-
  owned-next-audit).
- Split 3+0+1unsat EXACT. R115-row L5120-
  5121 first-hand-HERE matches R115-notes
  substance (closes, splits, gaps-head,
  grades-owed). Append-only HOLDS (ends
  L5121 = R115 body; L5118→L5121
  sequential append, no truncation).
- R116-SCOPED-OUT (absent-3x-ENOENT HERE;
  writer-in-flight-or-unlaunched; R115-
  only scope; A133-2nd + A134/P68-1st
  owed next-never-pre-staged).

## 2. Convergence: R37-NEW-BASIS ADOPTED (11/21 HOLD + DEF-2-FLIPPED carried)

- R37-RECORD-UPHELD: 11/21 HOLD 0-G-flips
  (GO-11: G1/G2/G3/G4/G6/G7/G9/G10/G13/
  G15/G16 verified-counted; NO-GO-10:
  G5/G8/G11/G12/G14/G17/G18/G19/G20/G21
  verified-counted) + DEF-2-FLIPPED (NOT
  a G-gate; 11/21 UNCHANGED) + ~98%.
- DEF-2-flip chain VERIFIED-ARITHMETIC:
  pooled-emit 1948 = 8+26+681+750+483
  EXACT + listed-B-exact 1724 = 8+30+
  689+524+473 EXACT + 13804+-unlisted-
  zero + 0-misses + Q27-630-fresh-
  EXCEEDS-500-gate + bar-(i)(ii)(iii)
  (iv)-all-MET-per-§3-dispositions.
  Guard-supersede Q24-tc==1→Q25-tc<=2
  dispositioned; numbers-stand.
- R35→R37-CARRY: R115-window R35-HOLDS
  records (A131/A132/R113/R114-rows)
  correct-at-window; G-gate substance
  IDENTICAL under R37 (11/21-0-flips-
  ~98%); zero gate flips claimed
  anywhere in-window. R37 SUPERSEDES
  R35 as convergence basis going
  forward; next audits cite R37-HOLDS
  + DEF-2-FLIPPED. DEF-2 never cited
  in R115-window (flip parallel/in-
  flight) — correct-at-window, carried
  forward HERE, no contradiction.
- R37-#108-42/42 vs R115-44/44:
  sequential advance, no fork (I2).
  R37-R112-unsats-confirmed (A129-277L
  + P66-1837L landed) converges R113-
  row first-hand-HERE. G21-80/20-
  DECLARED carried (next-formal-81/20;
  never cite 79-earlier/81-current).

## 3. R34-window: CLOSED-record, 26th-HERE-27th-owed

- R34 body NEVER landed/graded/cited —
  honored. CLOSED-BY-SUPERSEDE upheld
  (R35-adopts-R33; R37-recorroborates;
  no lane solicits body).
- Count: 26th-HERE-EXACT (R113-row-gaps-
  25th + R114-row-gaps-26th both first-
  hand-HERE, sequential, no skip, no
  fork); 27th-owed-next-via-R37/R35.
  R37-coarse-"5th..25th"-carry spans
  pre-R100 gap-label drift verdict-
  immune (I3); in-window chain exact.
  Verdict-immune. Standing carry.

## 4. #108-queue cross-check: PASS-5/5+44/44-HERE

- Queue-5 INTACT-second-hand (P35-CLOSED
  + P36-CLOSED + R33-CLOSED + XWALL-
  R31-STAGED + A72-STAGED-UNSAT; L4971-
  4979 no truncation; via R113/R114/
  R115-row-records-first-hand-HERE +
  R115-A131/A132-DIRECT-records
  converging). Staging untouched.
- #107-zone INTACT-second-hand (PRESENT
  L4923-4967; converging same-
  substance-no-fork; REMAINS-latest-
  refresh; intake-verify-ONLY).
- R70..R91 22/22 second-hand + R92..
  R114 23/23 first-hand-HERE splits-
  intact (spot-verified R112-2+0+2unsat
  + R113-4+0 + R114-2+0+1unsat +
  R115-3+0+1unsat-NEW-closer exact vs
  notes). Zero mismatches.
- PASS-5/5+44/44-HERE (queue-5 + R70..
  R113-44-rows; R114-row closer; R115-
  row NEW-closer grade-rides-next;
  +1-vs-A132-43/43 sequential). Zero
  emission legs. Staging-NOT-refresh.

## 5. Faults: NONE (0 faults, 6 INFO)

- F: (none).
- I1: R116-absent-3x → R115-only scope;
  A133-2nd-round + A134/P68-1st-round
  owed next-never-pre-staged.
- I2: R37-42/42-count vs "R70-R113"-
  parenthetical = presence-verified
  (all filed, splits match) vs count-
  claimed (A129/A130-record-basis,
  closer-excluded); advance rides next
  (43-A132 → 44-HERE); sequential-no-
  fork.
- I3: Pre-R100 R34-gap-label drift
  (stalls R92/R93-5th, R101/R102-15th,
  R109/R110-22nd; skips R94-7th,
  R95-9th) historical-second-hand,
  verdict-immune, superseded by HERE
  first-hand chain (25th→26th→27th).
- I4: A132-R34-24th-there one behind
  R113-row-gaps-25th (R112-window
  carry at ends-L5115); resolved HERE
  26th; timing-no-fault.
- I5: P57-dual-unsat-record (R81-
  1st-record + R85-row-record) timing-
  ordered convergence, no fork; P57-
  grade still owed; no double-close.
- I6: R37-NEW-basis adoption (see §2);
  next audits cite R37-HOLDS +
  DEF-2-FLIPPED; R35-records stand
  correct-at-window.

## 6. Gaps (NOT faults)

A133-2nd-round + A134/P68-1st-round-next
+ A131/A132-record-checks + R81-grade +
P67-grade + R80-grade + A130/A129-record-
checks + P66-grade + R79-grade + R78-grade
+ A128-record-check + R77-grade + A127/
A126/A125-record-checks + P65-grade + R76-
grade + A124/A123-record-checks + A122-
record-check + P64-grade + R75-grade + R74-
grade + A121/A120-record-checks + R73-grade
+ A119/A118-record-checks + R72/R71-grades
+ R70-grade + P63-grade + A116/A115-record-
checks + R69-grade + A114/A113-record-checks
+ R68-grade + R67/R66-grades + R65/R64/R63/
R62-grades + R61/R60/R59-record-checks +
A111/A110/A109-record-checks + P62-grade +
R58/R57/R55/R56-grades + R54..R47-grades +
R46/R45/R44/R43-tails + R37-record-check
(NEW-basis) + R35-record-check + R34-27th-
round-via-R37 + DEF-2-APPLY-packet (spec-
edit + DEFS-cert + Q25-tc-split-recheck +
(10,k)-hunt-or-accept) + P59/P58/P57/P56-
grades + A108..A77-record-checks + A72-body-
via-relaunch + A73-slot-if-filed + R52-body-
or-carry + R115..R76-notes-DIRECT + R72-
R77-DIRECT-grades + R56/R55/R54/R53/P68..
P39-bodies + Q20-APPLY/Q20-bytes + R9-
beyond-record + HUFTABLE-proofs + Q19-apply
+ DEFS-cert-half + G-table/solver + sealed-
vector-legs + budget-cap + LONG-run + N4-
bodies-A71 + R56-section/relocation + below-
L7460. (A131/A132/R81-closes SATISFIED-HERE,
struck from unsat; R116-unfiled-carried.)

## 7. Scope / never-cites

Scope: R115-close-grade + R116-absent-
scope + R37-record-adopt + R34-recheck +
#108-PASS-5/5+44/44 ONLY. Bodies carried
via close/row-record (never beyond grade/
close/intake). Never cite: R116-contents /
R34-body/graded/contents/F / R35-reverted /
R37-reverted / DEF-2-as-G-gate / 12/21 /
flip-as-spec-edit / DEFS-cert-closed /
band-as-SELECTED / (10,k)-tested / 6+/8-
probed / tc5/7-resolved / Q24-tc==1-
current / gate-flip / 99%-bare / P0-
closed-bare / audits-as-refresh / #108-
as-refresh / 81/20-as-current / 79-or-
earlier-current / audits-as-declaring.

READS: 4/4 (R115-205L + R116-absent-3x +
R37-413L + MAILBOX-L5050-5121). 1 write
(this file). No LZMESH/contact. No commits.
AUDIT-R135-CLOSED (R115-SOUND-R115-only +
R116-scoped-out + R37-NEW-BASIS + R34-26th
+ #108-PASS-5/5+44/44 + 0-faults-6-INFO).

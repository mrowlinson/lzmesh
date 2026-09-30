# LANE-P17-MERGE (p17-merge; base 38c21888; SHIP full union)

STYLE: caveman. Wall: black-box + own-source only. Slots 2+3 first-hand.

## 0. verdicts (numbers first)

- SHIP: full union — finder win256 (08aa9616) + pack S-ESC + S-SPLITSKIP
  + S-SBSTASH (6d26deda). Conflict-free merge (5/5 auto-ok), port-side
  diffs IDENT to each lane tip, md5 bd69720e.
- HOLD: nothing new. Prior kills stand (flood-delete div=360, S-SVSKIP
  -17.6% toxic, S-ACCFUSE, E3/tc) — re-verified by inheritance, no retest.
- CRITERION: primary flip MISSED — txtL9 Apple gap +14.4% -> +7.0%
  SEPARATED (halved ~51%, not overlapped). FULL 0 NEW ✓. Closes ≥2 ✓
  (duel CLOSED per ANSWER-1; flood-delete CLOSED w/ div=360 proof per
  ANSWER-2; Q/A 2/2 consumed). Verdict: NO-FLIP, criterion met via
  second arm only — parent decides if that counts as progress.
- Pack-only slot2 (NEVER run before): txtL1 +2.1 / txtL5 +1.9 / txtL9
  +5.6 SEPARATED-faster, 0 slower, 21 OVERLAP.
- Merged slot3: txtL9 +6.5 / mxL5 +3.8 / mxL9 +6.1 SEPARATED-faster,
  0 slower, 21 OVERLAP. Interaction clean (no svskip-class toxicity).
- Port-vs-Apple (merged tree): txtL9 38.57 vs 41.28, Apple +7.0% SEP;
  all else port-higher NO-CLAIM (pipe-floor artifact, honesty kept).
- PGO on merged tree: 15 SEP / 9 OVER; txtL9 +22.1%; 1 SEP-slower
  (txtL0 -1.8%); PGO bytes IDENT 12/12.

## 1. union (local; branch lanes/p17-merge from 38c21888)

- Merges: finder + pack@ff312193 + close + memo + memo2, each --no-ff,
  each "Automatic merge went well". Tips: 6b2fab19/a835327b/cfdba9be/
  74d783b9/3d6360e3.
- Proof: merged-vs-finder port lines IDENT pack-tip port lines;
  merged-vs-pack port lines IDENT finder-tip port lines (grep-diff both
  empty). Markers: P17-FINDER x5, P17-PACK x5.
- Sibling branches read-only (no commits); finder claim already gone
  (finder2 removed); pack claim left in place (superseded, not mine).

## 2. gates (Air; oracle 24/24 IDENT 1e627ce5 throughout)

- Pack tree adopted as-is (/tmp/p17pack: base e8d04533 == 38c21888,
  new 41762e80 == pack tip, bins 08:52/53Z). Re-gated pre-slot2.
- Merged /tmp/p17merge: base copy e8d04533 + shipped enc md5 bd69720e
  (matches local). Builds base+new rc=0, 0 warnings. PGO rc=0
  (1 profile-staleness note, IDENT to p16 norm), PGO bytes 12/12.
- Merged gates: smoke fail=0; FULL 91=91 0 NEW 0 FIXED; hold 3=3;
  fresh 9=9; units x4 1076/0 (brief asked x2, ran x4).
- Local repros EXACT (7/7): pack n70 + smoke; merged n70 + smoke +
  port-vs-apple + pgo; battery cmp (ev+ev-hf overlay); oracle cmp IDENT.

## 3. timing (Air slots 2+3; cmp.py only; MB/s higher=better)

- Slot2 pack: smoke PASS load1 1.07; n70 10/10 PASS load1 1.06-1.14
  pin t0l0; bz 0.0% pre-slot, no transmit/batt procs.
- Slot3 merged: smoke PASS; n70 10/10 PASS load1 1.79-1.86 pin t0l0;
  fold port/apple/pgoab back-to-back, all exit 0, 0 refusals (60 PASS).
- Rail: PARTIAL-p17-finish.md ACTIVE/DONE both slots; no overlap load.

## 4. README fold (port/README.md ## Performance ONLY + bench tooling)

- Tables = merged-tree CURRENT medians (gated-port/gated-apple n=70);
  gap +7.0% SEP (~51% closed); NO-CLAIM margins txtL1/L5 +72.2/+51.3,
  mxL9 +62.5 (arithmetic verified); PGO paragraph re-measured;
  sources point at tmp/verify-p17-air/p17-merge/. Byte note carried
  (new==base 12/12 + identical 91 FULL findings).
- Bench tooling untouched (no bench/ changes this lane).

## 5. consumed / handoff

- Consumed: LANE-P17-PACK + LANE-P17-FINDER2 + LANE-P17-CLOSE +
  HINT-P17-L9TAX/LAZYIDX + ANSWER-1/2 (via finder2) + p16 fold/slot rig.
- Filed: 0 QUESTIONs (nothing blocked on Apple-behavior questions).
- Evidence: this dir (pack-slot2/ + ab-*/ + gated-*/ + ev/ + ev-hf/ +
  logs + rig + jobs + oracle). Air /tmp/p17merge REMOVED at end;
  /tmp/p17pack + /tmp/p17finder untouched; Air repo @ ed9443a8 clean.
- Next wave: txtL9 +7.0% SEP remains THE cell. Flood volume (14.7%
  ceiling) needs take-level shadow or duel-aware work, not re-bedding.
  Pack-side ceilings now ~tapped (ESC+SPLITSKIP+SBSTASH shipped).

## 6. provenance

- Base 38c21888; branch lanes/p17-merge; union tips above; fold tree
  cited 3d6360e3 (port/ frozen since a835327b).
- Air: /tmp/p17merge/{port,port-new,oracle_probe,ev,ev-hf,ab-*,gated-*,...
  } (removed at close). Claim CLAIM-p17-merge.md removed at close.

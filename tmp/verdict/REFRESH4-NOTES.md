# REFRESH4-NOTES.md — verdict refresh4 checkpoint log

Task: refresh VERDICT-DRAFT.md with R4-battery decode-0 + R5 + M20/M21 +
u18/u6p + re-grade gates + percent + done-def.
Wall: read_file ONLY on allowed lanes (verdict/fullbattery-round4/
fuzzdec-round5/portrepo-DECISIONS/triage/derivation). No .c contact.
No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: NO M21 — DECISIONS.md ends at M20 (absent, not skipped).
u18/u6p via triage REFRESH5-NOTES only (lane-complete merge-pending,
headers second-hand). COMP-VERIFY-R5 NOT in lane — numbers cited
second-hand via checklist/triage, never opened.

## Flush 1 (reads complete + header — task 1)

- DIVERGENCE-R4 (M16 DUT): 59,752/59,752 cells, skipped 0, valid campaign
  (cache-audited 112/112 + 20,607/20,607 re-encode). Buckets: ENC_DIFF
  20,607 ONLY; ALL decode buckets 0 (DEC_ZERO_ASYM/DEC_DIFF/CROSS/
  ROUNDTRIP/ORACLE_BAD/NONDET/CRASH/TIMEOUT) + adv 180/180. E1 20,372
  RAW-vs-COMP + E2a 234 e00 split-miss + E2b 1 packing. Decode ZERO
  (R2 D1 + R3 wrong-bytes gone), S1.4/S2.1/S4.3/S4.4/S4.8 + P-D2/D3/D4
  satisfied, S2.7/S3.13/S4.6 satisfied. Port COMP-matches 9,825/30,432
  (32.3%) + all 29,320 RAW/empty. STALE vs HEAD (post-M16 unmeasured).
- FUZZDEC-R5 (M20 DUT, oracle pinned R2->R5): PASS-WITH-KNOWN-REMAINDER.
  107,520 mutants + 2,240 valid (109,760 pairs, ~239k execs). TRUNC-1024
  GONE 2,698->0, REV 1,976->8 carried e00, ZA 417 set-identical (+0/-0),
  DIFF 0, valid-DIFF 0, 0 crash/timeout/nondet. Findings 5,091->425.
  both-ok +2,698 / both-refused +1,968 exact. R5R1==R4R5, R5R2==R4R6 bytes.
- DECISIONS M19: u17 M12 fix merged byte-ident (5 edits, u16 section),
  unit 377/0 (L0cap XFAIL->PASS), smoke PASS, 3-leg POSITIVE (leg1+leg2
  rc=0 exact, leg3 holds, leg4 frozen, extra 31437 = ds-3). M12 CLOSED
  as roundtrip; 79B-ident NOT claimed. M20: port_cli ONLY (cap = env
  else walk), R4R1/R4R2 identical, R4R3/R4R4 both-refused, R4R5/R4R6
  unchanged (non-cap P1), expansion holds three-way, 1536B + no-env
  preserved. Gates: build 0-warn, unit 377/0, selftest OK, smoke PASS.
- OPEN-FIXES refresh4: 7 closed (M12-roundtrip, u15-merged, EXP-dec,
  EXP-caller, REV-non-e00-8, ZA-valid-131, R4-bundle) + 2 P0 new
  (TRUNC-1024, REV-1968) + R5 rollover; 15 open, C11 OPEN P0.
- REFRESH5-NOTES: P0s PROVEN-closed by M20+R5, C11 closed; E1/E2a/E2b
  docket; u6p (wrap-split, 8/8 lane probes) + u18 (SHAPE-P-SUF p9..32,
  38/38 + 914/914) lane-complete merge-pending; open 18, 0 P0;
  encoder now critical path; 9 reruns owed listed.
- PROMOTE-CHECKLIST round4: 9/21 GREEN (G1-G4/G7/G9/G10/G13/G15),
  unit 377/0, G5 RED (R4 file absent at round4 read — NOW EXISTS,
  FAIL-ENC), G8 RED-partial (M12 closed), G16 RED (R5 owed at round4 —
  NOW DONE, narrow remainder).
- Header + OVERALL rewritten (decoder ~98%, encoder ~65%, NO-GO general).

## Flush 2 (gate table — task 2)

Gate count 9/21 → 9/21 GREEN (no gate fully closes — see Flush-5 note on
the "decode gates should close" guidance): G1-G4 hold via M20 (unit now
377/0); G7/G9/G10/G13/G15 hold (+u6p/u18 pending noted, audit #14 noted).
Partials strengthened: G5 (first battery file EXISTS, FAIL-ENC-only on one
stale build — still RED); G6 decode-green++ (R4 59,752 decode-0 + adv
180/180 incl min2-ACCEPT + R5 valid clean + M12 closed; killers-narrow +
P1 + COMP-touch open); G8 (M12-roundtrip CLOSED + R4 remainder quantified
E1/E2a/E2b + u18 pending); G16 narrow ~90% (P0s proven, R5 leg done,
u6p+R6 + reruns owed). G11/G12/G14/G17(stale)/G18/G19(+lanes)/G20/G21 RED;
wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (P0s closed → encoder docket now #1 per triage).
CLOSED preamble adds M12-roundtrip, TRUNC-1024, REV-1968-new, M20-merge,
R4-bundle, C11. New rank: 1 encoder docket (E1/E2a/E2b + seq/text + u18),
2 u6p merge + R6 (ZA-417 + REV-e00-8), 3 R5 proof bundle (COMP direct +
fullbattery-R5 + PERFMUST-R3 + finals), 4 killers (min2 now PROVEN, pads/
wrap/K28/C14-C16 open), 5 models (+U18/R-015), 6 G5+R-130, 7 perf (R2
STALE), 8 G19+minors (u6p/u18 join at merge), 9 G20/G21+DOCS batch.
§3: ~76% → ~82% (decoder ~96%→~98%, encoder ~60%→~65%, verification
~60%→~72%, publish ~32%→~35%). Basis rebuilt: R4 59,752 decode-0 + adv
180/180, R5 2,698->0 / 1,976->8 / +0 rows, M19 3-leg, M20 repros, R4
9,825/30,432 COMP-match census, u6p/u18 lane-complete, unit 377/0. Gate
sanity 11/23 ≈ 48% lower bound → ~82% weighted. NOT-85% guard (E1 20k,
unmerged lanes, reruns, G5, license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1-G4 (M20 377/0 baselines), G7 (+u6p pending), G9, G10,
G13 (+377/0 mtf suite), G15 (+audit #14). RED PARTIAL: G6 ~85% (was ~75%),
G8 (M12 closed, E1/E2a/E2b + u18 added). RED: G5 (file exists, FAIL-ENC,
single stale build), G11, G12 (+U18-HUF), G14, G16 NARROW ~90% (R5 leg done,
u6p+R6 + reruns owed), G17 (R2 STALE), G18, G19 (+lanes), G20, G21. Wall+iOS
GO (no new runs). Waiver log empty.

## Flush 5 (this file — DONE)

Refresh4 COMPLETE. No new gates. No commits. Wall kept (read_file on
allowed lanes only; COMP-R5 second-hand, never opened; writes to the 2
allowed files). Net: 9/21 GREEN held (+strengthened partials), ~76% → ~82%.
Note on "decode gates should close": decode EVIDENCE complete on valid
cells (R4 59,752 decode-0 + adv-0) and mutant axis down to carried P1
(R5 +0 rows) — but formal closure blocked by narrow remainders (REV-e00-8
lenient-accept means G16 sweep not literally clean; ZA-417 + killers
pads/wrap/K28/C14-C16 keep G6 partial) plus owed reruns (u6p+R6, A2*,
trailing-garbage, COMP touch post-M20). Flipping G6/G16 now would claim
clean where 425 carried rows + unproven killer cells exist. Close path:
u6p merge → R6 zero-new-rows + flips → killer proofs → G6/G16 GO.
Triage 18-open reconciled: 0 P0 (both P0s closed+proven), encoder docket +
2 P1 + 2 merge-pending + rerun bundle carry as verdict blockers 1-3.
Top risks: E1 20k-cell match-finding gap, u18/u6p merges (+R6/COMP-R5/
fullbattery-R5/PERFMUST-R3 confirms), seq/text general 0%, killers, models,
G5 two-build, perf numbers, re-audit, license/docs. Live-misdecode class
GONE (R4+R5 valid-DIFF 0); unbounded-write + truncation + lenient-accept
P0 classes PROVEN fixed (M17/M20 + R4/R5); M12 roundtrip CLOSED.

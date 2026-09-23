# SPEC-VERIFY-R5 — SPECFINAL-v8 + DEF2-CERT-R5 audit

Scope: v8 head + S5.6 + S5.7.a + tail (spot-check) + CERT-R5 full + Q40-log full + MAILBOX tail.
Wall: read_file ONLY allowed paths. No v7, no Q38-log, no .c, no evidence, no base search, no bash.
Verdict-grade: intake/audit-grade (spec lane). Formal fold rides next-verdict/next-audit.

## Inputs (5/5 hit)
- SPECFINAL-v8.md: 1328 lines CONFIRMED (tail read ends L1328). Head L1-10, S5.6 L625-700, battery L717-738, tail L1200-1328.
- DEF2-CERT-R5.md: 66 lines CONFIRMED (ends L66). Full read.
- U34-Q40-LOG.md: 79 lines. Full read.
- MAILBOX.md: ends L5274. Tail = #111-staging L5263-5271 + R155 L5273-5274.

## (1) v8 = v7 + 4 zones — spot-check, no-v7 caveat
Claim (v8 §0 L8 + history L1324): zones (a) head, (b) S5.6 pool, (c) S5.7 battery, (d) tail. NOTHING else.
- (a) head L1-10 PRESENT: v8 title, 1328L, Q-chain to Q40, zone list, SHA line.
- (b) S5.6 pool para L649-662 PRESENT, Q38-cited.
- (c) S5.7.a battery sub-bullet L717-738 PRESENT, Q40-cited.
- (d) tail PRESENT: SEC-PROOF L1267-1280 + history v8 row L1324 + roadmap L1326-1328.
- Internal cross-refs converge: head-zone-list ↔ history-row ↔ SEC-PROOF cites ↔ roadmap. Line count 1328 EXACT.
- LIMIT: v7 unreadable in-wall (READ-FORBID) → "NOTHING else" unverifiable HERE. No internal contradiction found. Full diff rides next-audit with v7 in-wall.

## (2a) Battery cites vs Q40 DIRECT — 10/10 MATCH
v8 L717-738 vs U34-Q40-LOG.md cell-for-cell:
1. 77/77 vectors rt-ok/rerun-IDENT ✓ (log L3)
2. rt-ok 39 + rerun-ident 38 ✓ (log L5-6)
3. 8/8 cands EXACT + 9/9 ib-ladder EXACT ✓ (log L46-51)
4. r6/r33/r34 listed-hit all-NO (strict) ✓ (log L11-13)
5. B-j7 in-band (ib=6,[6,8]) ✓ (log L19-20)
6. H-j1 out-of-band (ib=1,[3,5]) ✓ (log L14-15)
7. B-j6 admissible-tie-keep ✓ (log L33-35)
8. H-h1/u16 sizes-only ✓ (log L24-26)
9. unused-win NO + e5/h1 14/14 + E9 comp + no-P3-gaps ✓ (log L52-68)
10. SHA abdf996f… + END-STATE-OK + u34-bar ✓ (log L69-78)
Framing "CONFIRMED ≠ SELECT-FIRST / oracle pads decide" carried verbatim ✓.

## (2b) Pool cites vs Q38 — SECOND-HAND converge (Q38 log out-of-wall)
Q38 log NOT in read-allow → checked vs MAILBOX #111 Q38-record (L5269) only:
519/500 ✓, 24/24-clean ✓, 495/495-smear-class ✓, 0-splits ✓, pins-2/2-CAT-EXACT ✓, leg-2-SATISFIED ✓, 517-518-caveat ✓.
All 7 converge. DIRECT Q38-body check owed next-audit/probe.

## (3) CERT-R5 — SOUND-as-filed, 0 faults
- 66 lines EXACT ✓ (v8 "66-line" cite converges).
- §1 58/58 (8/8 H-EMIT + 50/50 B) framed "evidence-recorded" = carried-from-R4, honest, never re-measured HERE.
- §2 4/4 cross-checks (m0000/u16/u18/TIE-sha) reference out-of-wall evidence → recorded-not-verified HERE.
- §3 gates G1/G2/G3 owed; roadmap L1326 carries same → converge, no fork.
- Grade: intake SOUND. Verdict-grade + R4-chain + §2-legs ride next-verdict/next-audit.

## Mailbox tail (L5263-5274)
- #111 staging: R59-NEW (Q38-pool/TWIN-R3/G3 records) + Q40-77/77-scope + v8-in-flight-scope, both intake-ONLY bodies-owed-next. This file IS the owed v8-body grade.
- R155: #111-staging-verified intact, split 3+0. No fork vs v8. Nothing contradicts v8.

## Findings (INFO, 0 faults)
- F1 nit: §0 L8 "battery sub-bullets" plural vs single (a) bullet. Wording only, verdict-immune.
- F2 carried: head SHA line present, value unverifiable in read-only lane. Rides next.
- F3 carried: Q38 DIRECT-body owed (second-hand converge only HERE).
- F4 carried: v7-diff "NOTHING else" owed (v7 out-of-wall HERE).
- F5 note: Q39 absent from v8 Q-chain AND mailbox #111 alike → consistent skip, no fault.

## Verdict: PASS (flawless modulo carried seconds)
v8 internally coherent; battery 10/10 DIRECT; pool 7/7 second-hand; cert SOUND-as-filed.
Owed-next: v7-diff, Q38-body, SHA, R4-chain, §2-legs, formal fold.

READS: 4/4 file-hit (+ mailbox tail-walk). Zero writes except this file. No LZMESH/ contact. No commits.

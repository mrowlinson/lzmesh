# PUBLISH-R1.md — first standalone-release prep (docs-only, no code changes)

Date: 2026-09-17. Lane: publish-prepper round1 (BIG).
DUT basis: portrepo M34 state (enc-u30 5158/186981B + dec-M33-u6w
1751/62622B) + SPECFINAL-v2 + AMENDLOG + IOS-R2 + REFRESH15-NOTES +
MAILBOX #20. Wall held: `read_file` on allowed lanes only; no `.c`
reads, no evidence, no LZMESH-doc search. No commits. No portrepo
edits — all four files below are DRAFTS in this dir.

## 1. What's drafted (this dir)

- `README-DRAFT.md` — what it is, clean-room provenance, build
  quickstart (from `Makefile`), platforms/floors (from IOS-R2),
  verification summary (from verdict/battery/fuzz/compverify),
  LICENSE-TBD flag.
- `BUILD-DRAFT.md` — exact build commands, flags, requirements,
  test targets (from `Makefile` verbatim); sanitizer-target gap
  recorded honestly (none exists).
- `API-DRAFT.md` — public API transcribed faithfully from
  `include/lzmesh.h`: 5 functions, params, returns, 0-only errors,
  edge vectors, NULL rules, scratch table (values from SPECFINAL-v2
  S1.5/App C). No invention.
- `PUBLISH-R1.md` (this file) — drafts + blocker register + next round.

## 2. Release-blocker register (each: owner + gate)

| # | Blocker | Owner | Gate to clear |
|---|---|---|---|
| B1 | LICENSE DECISION (user-owned — NOT chosen here) | owner | Owner names license → LICENSE + NOTICE committed, per-file headers added, first-commit shape settled (DECISIONS.md D10/O1). Gates G20. Blocks every publish claim. |
| B2 | R10 P0 FAIL-REGRESSION: 47 oracle-accepted valids refused in tree (first R2–R10) | dec lane (u6x narrow) | u6x Final (Q1 regime-narrow per Q3-QA s01-exact + tag-11-universal dropped/s01-scoped + idx-8B + B1 re-gated on 21-valid L/ds) → M35 dec merge with o79-guard (true-o79 self+cross) + tag-11-shape legs + q1-gate pin review. Gates G6/G16-down. NOTHING ships while HEAD refuses valid Apple blobs. |
| B3 | FUZZDEC-R11 re-fuzz post-M35 | fuzzdec lane | Same pools/seeds/pinned oracle: 47/47 re-accepted + REV-8 8/8 re-closed + 422-mut triaged + 0 NEW rows + R10R1/R10R3 + R9R1/R9R2 lineage. Cheap pre-gate: Q1-misfire probe (<50 decodes, QA frozen blobs, no oracle contact) BEFORE u6x rework bakes the split; Pass0 parse-audit (259 e00, no build) decides ≤26/≥21 first. Gates G16. |
| B4 | Full-battery R7 post-M35, then TWO-BUILD verdict | battery lane | R7 re-baselined (E1 drop u27+u29+u30, E2b/E2c HEAD counts, TRAIL 96, g2b, s313/E2a hold); decode-0 MUST hold = Q1/B1 safety re-gate. Then DIVERGENCE PASS on two Apple builds → G5; R-130 XBLD5 breadth → G14. Single-build-only evidence blocks ship (README + TESTING.md say so). |
| B5 | Final byte-identity verdict | verdict lane | VERDICT-DRAFT re-derive to GO: G6/G16 re-greened on R11 binary proof, G5/G14 closed, §2/§3/§4 rewritten (now 3-rounds-stale, refresh12-basis). No release without a GO verdict. |
| B6 | COMP-R18 u30 census on M34 DUT | compverify lane | TC1 flips byte-ident vs LIVE oracle? R-class legs? Q1-gated dec legs? 0 other rows move vs R17 M32-frozen? + wrap-probe rerun (79B offsets) + oracle cross-legs closes #53/#58 forged-vector tension (STANDS through R17). Gates G8/G6 row-level. |
| B7 | c19 VERDICT → folds into M35 | dec lane (c19b) | One `## VERDICT` line on the DONE-but-UNVERDICTED B2-accept leg (Task-3 ALL-OK: 6757/4461 checks, 255×3 flips out-exact, no-new-refuse holds). Cheapest dec-merge close; M31 precedent bars merging it without. |
| B8 | DERIVATION promote | docs lane | DERIVATION.md + PROMOTE-CHECKLIST.md (G1–G21) promoted from tmp/ into portrepo `docs/`; per-file provenance current through M34/M35; CLEANROOM-LOG session pins complete. Gates G21. |
| B9 | Repo cleanup for standalone release | docs/test lanes | tmp/ + research/ stay out (`.gitignore` from first commit, P10.10); results/ + probe droppings removed; static lib exports ~135 `_lzmesh_*` non-static helpers next to 5 public syms — framework pack step may add export list (lane-owned, IOS-3 note); docs/BUILD.md + TESTING.md + API.md + PERF.md promoted from shells (this round's drafts feed three of them); n39-shape + trailing-short + TC1 + R10-shape unit/battery pins landed (test lane; unit 933/0 + smoke 1232/0 are PROVEN-BLIND to R10 shapes). |
| B10 | Perf + audit batch | perf/audit lanes | PERFMUST-R4 post-M34 (zeros-enc ~2x systematic may-grow +u29/u30, zeros-dec 3–35x, raw-dec 15–30%, raw-enc VACUOUS; PM-D1..D13 STATIC; O5 bench scope still OPEN); G18 harness asserts; A2 quiet-rig + Linux LSan/ASan; G19 full re-audit CLEAN (owed incl u19→u30/u6w/c19). |

## 3. Next round (publish-R2)

1. Re-read R11 + R18 + R7 verdicts (when filed) + M35 DECISIONS tail;
   refresh the README verification summary + floors (iOS re-green on
   final tree owed).
2. Promote drafts toward portrepo `docs/` ONLY after B1 (license) +
   B5 (GO verdict) clear — never before.
3. Fill BUILD.md sanitizer section from whatever B10 lands (target or
   recorded ad-hoc runs).
4. API.md stays frozen unless `lzmesh.h` moves (header sha
   `c5f46459…` == M21–M34; any change re-pins this draft).

## 4. Gaps / risks in this round's drafts

- Verification summary is second-hand (verdict/MAILBOX restatements;
  battery/fuzz/compverify reports outside wall) — numbers cited with
  DUT pins so the next round can re-verify.
- Spec appendices beyond AMENDLOG (E/F/G/H) not re-read; API.md uses
  header + S1/App-C clauses only, which fully cover the 5-function
  surface.
- `tmp/perfmust`, `tmp/portrepo` docs/ shells, FINDINGS.md not read
  (not needed for R1 drafts; perf claims stay at "owed" level).
- iOS static-vs-executed floor distinction preserved from IOS-R2;
  do not compress to "iOS 7 GO" without the slice table.

# PUBLISH-R2.md — second standalone-release prep (docs-only, no code changes)

Date: 2026-09-17. Lane: publish-prepper round2 (BIG).
DUT basis: portrepo M36 state (enc-u32 5735/206343B + dec-u6x 1879/68842B)
+ SPECFINAL-v2 + AMENDLOG through SPECAPPEND-R12 + lzmesh.h + Makefile
+ IOS-R3 + REFRESH19-NOTES (verdict R19) + MAILBOX #39.
Wall held: `read_file` on allowed lanes only; no `.c` reads, no evidence,
no LZMESH-doc search. No commits. No portrepo edits — all files below are
DRAFTS in this dir. LICENSE STILL TBD-OWNER — not chosen here.

## 1. What's drafted (this dir)

- `README-DRAFT.md` — M36-current (provenance, build quickstart, floors
  from IOS-R3, verification summary from R19/R26/R2/Q7-mailbox folds).
- `BUILD-DRAFT.md` — Makefile verbatim (no drift) + sanitizer section
  updated (R1/R2 GO filed, still no Makefile target) + iOS from IOS-R3.
- `API-DRAFT.md` — UNCHANGED from R1 (header frozen, spec normative
  NONE since). Re-verified, not re-written.
- `CHANGELOG-SKELETON.md` — NEW: M1–M36 one-liners (merge + verdict
  per line, no prose) from DECISIONS.md.
- `PUBLISH-R2.md` (this file) — drift fixed + blocker register + R3 preview.

## 2. R1-vs-tree drift: every item found and fixed

R1 DUT was M34 (enc 5158/186981B, dec 1751/62622B, IOS-R2, REFRESH15,
MAILBOX #20). Current tree is M36. 14 drift items:

| # | R1 claim | Current truth | Fix in R2 |
|---|---|---|---|
| D1 | README DUT pins: enc 5158/186981B, dec 1751/62622B | M35 enc-u32 5735/206343B; M36 dec-u6x 1879/68842B (DECISIONS M35/M36) | README re-pinned to M36 |
| D2 | Floors from IOS-R2 (M34 DUT) | IOS-R3 filed (M35 DUT): 558/558 sim+host zero drift, floors GO unchanged, `_lzmesh_*` 135→138, DUT now M36-stale, qualifier-carry mandatory | README floors from IOS-R3 + staleness flag |
| D3 | Verdict ~95% (REFRESH15), 9/21 | REFRESH19 (R19): 9/21 HOLDS formally, NO flips, ~96% UP-1 (dec97/enc94/ver95/pub55) | README verification re-based to R19 |
| D4 | "R10 P0 FAIL-REGRESSION open, 47 valids refused" | P0 CLOSED in-tree: M36 T5 47/47 ACCEPT + REV-8 8/8 + o79 6/6 + MUT-SPOT 43/43 vs PORT-built decoder; NOT verified (R11 still proof) | README + blockers rewritten P0-in-tree |
| D5 | Compverify R17 (M32): TRAIL/R12CD | R18 (M34, TC1 PROVEN port-side, oracle-less) + R19 (M35: TC2 PROVEN port-side, B2 LIVE, unit 933/0 first-hand) filed | README cites R19 latest; R17 demoted |
| D6 | APIFUZZ-R4 (M25) GREEN cited fresh | No newer apifuzz filed; DUT now M25 = 11 merges stale. Still latest — flagged stale, not dropped | README flags staleness |
| D7 | BUILD sanitizer: "none exist, ad-hoc ASan, LSan owed" | Sanitizer-R1 GO-M34 + sanitizer-R2 GO-M35 filed (933/0 both platforms, 2698-op corpus, c19 540/540 genuinely exercised); still NO Makefile target; M36 re-run owed; pre-T3 sequencing BREACH recorded | BUILD sanitizer section rewritten |
| D8 | BUILD iOS sizes/globals from R2 | R3: libs +7.4–8.3KB, CLIs +8–16KB (page-cross), 138 globals (+3 u32 funcs), zero-warning 12th round | BUILD iOS section re-pinned |
| D9 | API draft (header sha c5f46459… M21–M34) | Header sha c5f46459… == M21–M35 per IOS-R3 identity log; SPECAPPEND R5–R12 all normative NONE → scratch table + edge vectors unchanged | API confirmed FROZEN, no edit |
| D10 | Makefile transcription (M34) | Current Makefile read verbatim: targets/flags/vars identical (73 lines, R2 hash-match) | BUILD confirmed, no edit |
| D11 | README cites `LICENSE-CHOICE.md` options file | No such file exists in round1/ (dangling reference) | Cite removed; B1 owns the decision |
| D12 | B6 "COMP-R18 u30 census owed" | R18 ran (TC1, oracle-less, audit-downgraded port-side) | B6 closed as R18-leg; wrap-rerun carried |
| D13 | B7 "c19 VERDICT owed" | c19 VERDICT filed + merged M35 (B2-accept, 12/12 both-accept, R19 B2 LIVE) | B7 CLOSED |
| D14 | B2 gate "merge with o79-guard + tag-11 legs + q1-gate review" | Merged (M36 T5 green) BUT: TRUE-79B legs need 62880B vector (gap stands), q1-gate review UNRUN (re-pointed pre-R11), M33 B1 lo-1/hi+1 legs not in T5 | B2 advanced to merged-verify-owed, gaps explicit |

## 3. Release-blocker register (each: owner + gate)

Carries R1 B-numbers where the item survives; CLOSED items stay listed
once with verdict, then drop next round.

| # | Blocker | Owner | Gate to clear |
|---|---|---|---|
| B1 | LICENSE DECISION (user-owned — NOT chosen here) | owner | Owner names license → LICENSE + NOTICE committed, per-file headers added, first-commit shape settled (DECISIONS D10/O1). Gates G20. Blocks every publish claim. UNCHANGED. |
| B2 | P0 CLOSED in-tree, verify-owed (was: R10 regression open) | verify lanes (q1-gate + fuzzdec) | Pre-R11 gate (B11) green → R11 (B3) green → P0-verified. Carried gaps: 62880B TRUE-vector absent (F8 gate-level only); B1 hi-leg untouched; keyed sets n-small overfit watch. Gates G6/G16. |
| B3 | FUZZDEC-R11 re-fuzz post-M36 (UNRUN, TOP critical path) | fuzzdec lane | DUT=M36 (dec 1879/68842B, enc 5735). Same pools/seeds/pinned oracle: 47/47 re-accept + REV-8 8/8 re-close + 422-triage + 0 NEW + R10R1/R10R3 + R9R1/R9R2 lineage. Doubles P0-close + attribution-close. B11 freezes land BEFORE any R11 result. Gates G16. |
| B4 | Full-battery R7 post-M36, then TWO-BUILD verdict | battery lane | Re-stage checklist + rm dry-run shards + re-point PORT; 11-slice campaign (E1 drop u27+u29+u30+u32, TC1/TC2, E2b-640/E2c-108, TRAIL 96, g2b, E2a hold); decode-0 MUST hold = Q1/B1 re-gate on M36. Then DIVERGENCE PASS on two Apple builds → G5; R-130 XBLD5 → G14. Post-R11 preferred. Single-build-only blocks ship. |
| B5 | Final byte-identity verdict GO | verdict lane | VERDICT-DRAFT re-derive to GO: G6/G16 on R11 binary proof, G5/G14 closed, §2/§3/§4 rewritten (now 14-rounds-stale, refresh12-basis — was 3 at R1). No release without GO. |
| B6 | CLOSED as R18-leg (R18 + R19 ran) — wrap-probe rerun carried to B12 | — | — |
| B7 | CLOSED (c19 VERDICT filed, merged M35, R19 B2 LIVE) | — | — |
| B8 | DERIVATION promote | docs lane | DERIVATION.md + PROMOTE-CHECKLIST.md (G1–G21) promoted from tmp/ into portrepo `docs/`; provenance current through M36; CLEANROOM-LOG session pins complete. Gates G21. STALER (14 rounds). |
| B9 | Repo cleanup for standalone release (PARTIAL: audited, HELD) | docs/test lanes | CLEANUP-AUDIT-R1 filed (tmp/ 24.55 GiB; firm ~11.8 GiB + conditional 11.5 GiB IPSW; top-5 + KEEP-10) but coordinator HOLDS all deletion until final cleanup — zero deletes. tmp/ + research/ stay out (P10.10); results/ + probe droppings removed at final cleanup; static lib exports ~138 `_lzmesh_*` helpers + 5 public (was ~135; +3 u32 funcs; framework export list lane-owned); docs/BUILD.md + TESTING.md + API.md + PERF.md promoted from shells; unit/battery pins still owed (test lane): n39-shape + trailing-short + TC1 + R10-shape (R1-carry) + TC2-shape (new). Unit 933/0 + smoke 1232/0 remain PROVEN-BLIND to R10 shapes. |
| B10 | Perf + audit batch (PARTIAL: R5 + R2 filed) | perf/audit lanes | PERFMUST-R5 post-M35 filed (determinism 96/96, self-roundtrip, enc-2x PASS worst 1.70x, dec-no-growth PASS; (a)(b) UNVERIFIED wall; HUF-dec + over-long-accept gaps; PM-D1..D13 STATIC; O5 OPEN). Sanitizer-R2 GO-M35 filed (see B11); pre-T3 BREACH stands. Still owed: G18 harness asserts; A2 quiet-rig + Linux LSan/ASan; G19 full re-audit CLEAN (incl u32/c19/u6x). |
| B11 | NEW: pre-R11 gate bundle (ALL before R11 results land) | q1-gate + sanitizer + triage lanes | T4 native-11×key cross-check (script-only, filed q7e artifacts; F1/F2 falsifiers; uc2 N=1 sharpest; PASS = PINNED R11 prediction) + T5-FROZEN replay (audit-R26 T5: freeze M36 identity, re-run 4 legs + ADD M33 B1 lo-1/hi+1 leg as kept battery; may share T4 artifact) + q1-gate review (THREE baked arms HUNK1-pow2/F9c-triples/F10b-key + overfit watches + 2 tag11 valids UNNAMED + c19a/c19b; sign or widen to Q5(a)-keyed ctx) + pre-gates (L0[6]-boundary URGENT — arbitrates THREE MERGED arms; Pass0 259+21; R16 <50 decodes) + fences frozen (SIB THIN/FAT + middle-band sibs==3→THIN + TRIPLE-ARM on/off inventory + T4 predictions PINNED) + sanitizer re-run on M36 (c19+u32+u6x coverage; F1 re-triage, F2 rides). Post-hoc freezes = M31-class tuning risk. |
| B12 | NEW (carried): wrap-probe rerun + oracle cross-legs (#53/#58 tension STANDS) | compverify lane | 79B-offset wrap probes + oracle cross-legs; closes forged-vector tension (no wrap coverage in R18/R19/R3). Credit ONLY M23 T6 7/7 until then. |
| B13 | NEW: L0-COMP coordinator ticket (gates e00-E1 ONLY) | coordinator | Ruling + SPECFINAL-v2 addendum (32.9% HUF-mass-gated + B-run-list + C-criteria/deadline + Q6-cite). e00 43B LANE-OUT, e00 stays RAW n+6 meanwhile. Packer proceeds regardless (non-e00 shapes). |
| B14 | NEW: packer solver + P2–P4 + first-shape proof (STILL PRE-EMISSION) | packer lane | Solver completion (CR-owned, no fake-optimal) + P2 index/pads + P3 tests/rollback + P4 self-tests (63B/43B + Q7 edges; validity-not-identity) + VERDICT-at-merge-battery. P3 stays gated on S5.5-experiment (k,g)-informed + fallback line FIRST. Then u34 e05-63B lead (exact-shape-routed, (family,k,g)+margin, never e00-first). Zero merged emission bytes to date. |

## 4. R3 preview

1. Re-read R11 verdict (when filed): P0-verified? → B2/B3 close, README
   verification summary + G6/G16 re-grade, T4/T5-FROZEN outcomes fold.
2. Re-read R7 campaign: decode-0 held? → B4 advance, E1/E2b/E2c census
   re-pin, G5 two-build status.
3. Sanitizer M36 re-run: GO-M36? → B10/B11 advance, BUILD sanitizer
   section re-pin (target vs recorded-runs decision).
4. Promote drafts toward portrepo `docs/` ONLY after B1 (license) +
   B5 (GO verdict) clear — never before.
5. API.md stays frozen unless `lzmesh.h` moves (sha `c5f46459…` ==
   M21–M35; any change re-pins this draft).
6. Drop CLOSED B6/B7 rows; fold L0-COMP ruling if filed (B13).

## 5. Gaps / risks in this round's drafts

- Verification summary still second-hand (R19/R26/mailbox restatements;
  battery/fuzz/compverify/sanitizer reports outside wall) — numbers cited
  with DUT pins for re-verify.
- API scratch table + edge vectors rest on SPECAPPEND R5–R12 "normative
  NONE" record (AMENDLOG direct-read) + R1's S1/App-C transcription;
  full spec re-read not in wall.
- iOS static-vs-executed floor distinction preserved from IOS-R3;
  do not compress to "iOS 7 GO" without the slice table + M36-stale flag.
- Q7 UPHELD-grade (audit-R25) feeds packer-gating claims only; no Q7
  oracle numbers are release claims.

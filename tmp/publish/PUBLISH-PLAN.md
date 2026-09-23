# PUBLISH-PLAN.md — pre-publish gate plan (DRAFT)

Date: 2026-09-17. Lane: STAGE-6 publish preparer (docs only).
Sources: PROMOTE-CHECKLIST.md (G1–G21, round3 re-grade on M15/M16 + R3 +
PERFMUST-R2) + DECISIONS.md (M17 newer than the checklist: dec-u6k
EXP/REV + port_cli EXP-CAP + P0 proof, unit 318/0, smoke PASS) +
VERDICT-DRAFT.md refresh2 (NO-GO, ~70%) + IOS-BUILD.md + IOS-RESMOKE2.md
(M16; round-3 re-smoke recommended after M17) + DERIVATION.md round3.
No .c contact. No commits.

Rule (from PROMOTE-CHECKLIST): every gate GREEN, or an explicit
coordinator waiver in the checklist waiver log with the S5.9 non-parity
label updated to match. Byte-identity claims need every byte-gate GREEN.
This plan ties each publish gate to its checklist gate; gate states below
are checklist-round3 + M17 delta, NOT a re-grade.

## 1. Gate states (checklist round3 + M17 delta)

| Gate | Checklist round3 | M17 / newer delta | Publish need |
|---|---|---|---|
| G1 make all zero warnings | GREEN (M16) | GREEN holds (M17 zero warnings) | Re-green on final tree |
| G2 make unit exit 0 | GREEN (127/0/4) | GREEN, stronger (318/0: boundary 64, comp-rt 82/0/10, e00 4/0/0/6, framing 18, huff-suffix 18, mtf 5/0/2, rt 127/0/4) | Re-green; XFAIL shrink-only |
| G3 make selftest OK | GREEN | GREEN holds | Re-green |
| G4 smoke clean per merge | GREEN (PASS 1232/0, empty buckets M10–M16) | GREEN holds (M17 smoke PASS 1232/0) | Re-green + corpus pin (smoke lacks periodic non-run flippers — SHAPE-P proven by oracle probes) |
| G5 FULL battery PASS, TWO Apple builds | RED (not run; DIVERGENCE files absent) | No change known | BLOCKER: PASS file must exist + read PASS |
| G6 killer vectors byte-exact (P-H3) | RED PARTIAL, decode-green (288/288 (b), run/Huffman/periodic both-legs, R3 valid-DIFF 0; open: min2-ACCEPT/pads/wrap-pair/K28/C14-vs-C16 + asym 131) | No change known | BLOCKER (or waiver + label) |
| G7 decoder COMP lands (D-B1..B5) | GREEN | GREEN holds (+u6k EXP/REV guards M17) | Verify no fail-closed COMP stubs on final tree |
| G8 encoder COMP lands (E-B2) | RED PARTIAL (runs + SHAPE-P live; seq/text + L0-62881 open) | No encoder landing (u15 Task-1-only; u16 M12 multi-block L0 LANDED but NOT merged — needs FINAL + L0cap XFAIL re-pin) | BLOCKER: seq/text + L0-cap/split |
| G9 cheap fixes (E-B3/E-B7/E-B5/E-B4) | GREEN | GREEN holds | C3 grep-at-merge + Q36 note-check |
| G10 API-shape O3/O4 | GREEN (M14 full-only) | GREEN holds | Verify holds on final tree |
| G11 R-002 F5 model | RED MAJOR | No change known | BLOCKER for ident-encoder claim (or S5.9 label, no ident claim on affected cells) |
| G12 Q26 h1/h2 collision | RED OPEN-guess | No change known | BLOCKER (run cell, pin winner) |
| G13 E-B8 MTF | GREEN (R3 PROVEN) | GREEN holds (V1/V2 byte-exact on final binary) | Minor carried: new-dist == slot (gate per-cell) |
| G14 R-130 XBLD breadth | RED | No change known | BLOCKER (all single-host27 provisional) |
| G15 D-B7 T-cap | GREEN | GREEN holds | Final-binary T/R re-proof rides G5/G6 |
| G16 port fuzz clean | RED (R3 on M15: valid-DIFF 0, mut residual = EXP-CAP P0 49B→1.5GB, asym 131+1475 + rev 16 set-identical, 0 crash) | P0 PROOF LANDED (M17: port_cli cap min(walk,env); DECODE_SIZE=1536 port==oracle 1536B byte-identical; ds=511 clamp-down identical; ds=513 both refuse) — post-fix RE-SWEEP still owed + post-M16 ZA rerun + asym/reverse triage | BLOCKER: re-sweep on final build + triage |
| G17 bench scope O5 + PM-D1..D13 numbers | RED (R2 numbers filed; O5 open; PM STATIC; §3 gaps: zeros-run dec worst 0.008x, zeros-run enc 0.14–0.76x, raw dec 25–40% overhead) | No change known | BLOCKER: settle O5 + publish numbers |
| G18 inversion harness asserts | RED (A1 PASS x2 supports MUST-NOT; no asserts) | No change known | BLOCKER: asserts in harness |
| G19 re-audit after COMP | RED (R3 ~223k clean + M13 ASan macOS-only interim; full + Linux LSan owed; now incl u6i/u6j/u14/u12/u6l/u6k) | Scope grows (u6k/u16) | BLOCKER: auditor CLEAN on final tree |
| G20 license O1 + LICENSE + NOTICE + headers | RED (memo only) | This lane's LICENSE-MEMO.md filed (still NO decision) | BLOCKER: coordinator decision + batch |
| G21 publish docs final | RED (DERIVATION round3 in tmp/; README stale; API/TESTING/PERF shells; DOCS re-pin batch grows; E-B11 unratified) | This lane's 4 drafts filed in tmp/publish/ | BLOCKER: final review + promote + cleanup |
| Wall integrity | GO (prior PASS stands; this lane docs-only) | — | Final-tree wall PASS |
| iOS target | GO static + sim smoke (M16 RESMOKE2 41/41) | STALE by one round (M17 unmerged at RESMOKE2; u6k bytes landed mid-run) | Re-green verify + sim smoke on final tree; device run still owed |

## 2. Pre-publish gate checklist (in run order)

1. Code complete: G7/G8/G9/G13/G15 GREEN on the final tree (u16 M12
   merge w/ FINAL + XFAIL re-pin; seq/text E-B2; models G11/G12 or
   S5.9-label waivers; no fail-closed COMP stubs; headers full-only).
2. Battery PASS: G4 smoke clean w/ corpus pin + G5 FULL PASS on TWO
   Apple builds (DIVERGENCE files exist + read PASS, zero
   CRASH/TIMEOUT/skipped) + G6 killers byte-exact both directions
   (min2-ACCEPT/pads/wrap-pair/K28/C14-vs-C16 + COMP-VERIFY R3 bundle).
3. Fuzz clean: G16 post-EXP-CAP-fix re-sweep on the FINAL build (stable
   seeds, oracle pinned, R3R1 regression cell) — zero crash/timeout/
   hang, rejects fail closed, no DEC_DIFF on accepts — + asym/reverse +
   trailing-garbage triage + A2 quiet-rig rerun; G19 full re-audit CLEAN
   (incl Linux LSan for malloc paths).
4. Perf MUSTs: G17 O5 settled + PM-D1..D13 port numbers published
   (table-index, batched refill, dual-path copy, raw=memcpy,
   REPEAT=fill, token loop ≤6ns, 64-bit LSB; §3 gaps dispositioned) +
   G18 inversion asserts in harness (E09≤E05 never asserted; trat bands
   sane vs ENCPERF2).
5. License decision: G20 coordinator O1 decision → LICENSE + NOTICE +
   per-file headers applied in one batch (see LICENSE-MEMO.md §4);
   D10/O1/G20 marked with decision ref.
6. Docs + tree: G21 final review (README status corrected from this
   draft; BUILD/API/TESTING/PERF filled; DERIVATION.md promoted to
   docs/; CLEANROOM-LOG current; MAILBOX refreshed; DOCS re-pin batch
   applied; E-B11 ratified; root free of .a/binaries/results;
   ios/build/ + results/ ignored) + wall PASS + iOS verify + sim smoke
   re-green on the final tree.
7. Waiver audit: waiver log holds every non-GREEN gate with clause +
   reason + coordinator sign-off; S5.9 label matches; no waiver outside
   the log.

## 3. Publish steps (after §2 all GREEN/waived)

1. Freeze tree; record spec path + freeze hash + oracle builds + fluent
   gate evidence (unit/smoke/full/fuzz/perf/iOS logs) in the release notes.
2. Final `make all`/`unit`/`selftest`/`smoke` re-green witnessed on the
   frozen tree; tag the commit.
3. Push public repo per REPO-STRUCTURE.md (root README/BUILD/LICENSE/
   NOTICE/Makefile/DECISIONS/PROMOTE-CHECKLIST + include/src/tests/bench/
   docs/ios/spec-queries; no research/tmp/results/binaries/Apple libs).
4. Post-publish: file remaining model work (R-002/R-100/Q26/U9-beyond,
   seq/text general) as tracked issues against the published label —
   never as silent scope creep.

## 4. Top blockers right now (verdict refresh2 + M17)

1. EXP-CAP P0 fix PROVEN at M17 (port_cli cap + byte-identical clamp)
   but post-fix fuzz RE-SWEEP not run — G16 stays RED until the final
   build re-sweep is clean.
2. Encoder general COMP remainder (seq/text + Huffman packer +
   scheduler + R-100/R-002) + L0-62881 cap/split (u16 landed, unmerged).
3. G5 two-build FULL battery never run (files absent) + G6 killer
   residuals + G14 R-130 breadth.
4. Perf: O5 open, PM-D1..D13 STATIC, §3 gaps persist (one worse tail).
5. License undecided (memo only) + docs unpromoted + iOS one round stale.

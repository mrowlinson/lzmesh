# AUDIT-R46 — R42-triage + sanitizer-R2 + pack6f-claims (audit lane)

Date: 2026-09-17. Wall: audit lane. Reads ONLY: tmp/triage/REFRESH42-NOTES.md +
tmp/triage/OPEN-FIXES.md (R42 head/tail) + tmp/sanitizer/SANITIZER-R2.md +
tmp/implenc/GAPLOG-pack6f.md + MAILBOX.md (#69 tail L3201-3254; mid-rounds #30-#53
sampled for lineage only, no grade from them). No .c. No commits.

Verdict: R42 SOUND (folds faithful, counts exact, 0-row discipline holds);
R2 SOUND M36-scoped CLEAN (method honest, counts exact, gaps complete);
pack6f SOUND as scoped (S3.3 both-directions, solver done+ported, header seam
live, residue refuted-on-h6 n=1, gaps honest). 0 refutes. 5 INFO findings
(all sequencing/staleness/assumption notes, no faults). Folds owed at R43:
pack6f-DIRECT + sanitizer-R2-DIRECT (R42 "none" lines now globally stale).

## 1 — Triage-R42 (R30/R23 folds, counts, #67 intake)

- R30-DIRECT fold UPHELD. R42 text (10/21 HOLD zero flips; P0-CLOSING ->
  P0-TAIL-SUBSTANTIAL regrind-gated; decode-axis CLOSED verdict-grade;
  3 asterisks; G6-HOLD; ~98% HOLD; R23-tail-NO SUPERSEDED vehicle-MOOT;
  N8/N5-satisfied N4/F2-carry; weakest 8+1+1) matches #69 R30 rows point
  for point (count, P0 advance, B1/B2/B3 legs, asterisks i/ii/iii,
  structural-sufficiency rationale, G6/G5/G8/G16/G19/G2/G21 texts,
  sequencing a-f, regrind bar, Q15-numbering adopt). OPEN-FIXES R42 head
  + Closed-this-refresh42 + New-this-refresh42 restate identically.
  Grade through R30, R31 owns next: correct.
- R23-DIRECT fold UPHELD. R42 text (M38 freeze 549d27ab single-freeze;
  B1 29/29 4-way; B2 470-census COMP-381-exact + RAW-89 path+structural;
  B3 all-green BOTH M38 gaps CLOSED; B4 enumerated-not-run + resume
  recipe; decode-axis CLOSE + regrind owed) converges with #69 A44 rows
  second-hand (arithmetic 352+29+89=470 / 352+29=381 EXACT; R10-47 split
  26/10/10/1=47; PINSET 90 split 26+36+24+4; B4 per-slice sums =29;
  RAW-89 caveat carried; B4 honest gap; CLOSE-as-scoped). M38 gaps
  R10-47/floors CARRIED-NOT-FAILED -> CLOSED-direct HERE: correct.
  TAIL-RUN-R1 PARTIAL (B1-B3 DONE, B4 rides TAIL-REGRIND): correct.
- #67-intake fold UPHELD intake-grade. R42 (#67 R23-rows VERIFIED vs
  direct MATCH + PUBLISH-R5 rows STAGED second-hand: NO 10/11 zero
  flips, G6/G5/F4 moves, B-rows B1/B4/B5/B8/B9/B-NEW HOLD + B2/B3 CLOSE,
  12 blockers, THREE hard-blockers, grant list, vehicle reconciled, no
  fork, PUBLISH-R5 DIRECT owed) matches OPEN-FIXES R42 lines verbatim.
  #67 itself out-of-audit-wall; no direct verification claimed or
  possible here. Intake discipline (staged, second-hand, DIRECT owed)
  correct. No fork signal in-allow.
- Counts UPHELD. Closed 2 substance (R30 + R23 DIRECT) + 1 intake (#67)
  + 0 notes; split 2+1+0 enforced with never-bare cites. Open 30 HOLDS
  (R41 30 +0 -0, every fold net-0): 1 P0 refuse-side tail-substantial
  regrind-gated + 1 P1 ZA-415 + 3 split + 1 intake + 1 audit-owed + 6 enc
  + 5 verify (PACK1-COUNT-REPLAY 8+1+1) + 0 merges + 1 coordinator +
  closed legs + TAIL-PARTIAL + bundles. P0/P1 lines in REFRESH42 and
  OPEN-FIXES agree. Zero-new-rows adjudication explicit and sound
  (verdict grade / run legs line-internal / intake / staged sheet /
  gate conditions / watch pins / merger-queue carries — none are rows).
- Posture UPHELD: L0-COMP wording (refuse-side only, R37-ERRATUM cites,
  addendum gaps owed, e00 RAW n+6 LANE-OUT); Q15-renamed AFTER
  REGRIND-GREEN (converges #69: R30 "Q14-round" = R41 Q15-ROUND);
  regrind-gate rows adjudicated (asterisks/watch-pins ride regrind,
  never rows; storm-runners cannot satisfy — parent long run only);
  #53/#58 tension STANDS with R23/R30 added to no-probe list (valid-
  decode/emission legs only, credit still ONLY M23 T6 7/7): correct.
- Sequencing notes (no-fault, windowed): R42 folds #67, predates #69/
  A44-filed. Its "A44-AUDIT owns R30/R42..." rerun line + verdict-grade
  "N5 SATISFIED-demonstrated" are true-in-R42-window; both need R43
  update per #69 (A44 filed as R23-close scope; N5 acceptance tension).
  Filed as F2/F3 below, not faults.

## 2 — Sanitizer-R2 (M36 CLEAN basis)

- Scope UPHELD. SCOPE NOTE explicit: portrepo HEAD drifted past M36
  (dec 70901B vs M36 68842B), no VCS, R2 builds from own-lane r1work M36
  byte-copies (dec md5 132138711ffdd76eeb80a4861fd0f407 68842B; enc
  4a99a054 206343B; cli 631efd72 5652B; header + 34 test_*.c + vectors
  diff-clean). All findings M36 findings. HEAD round explicitly owed in
  gaps. (Note: HEAD dec 70901B == M38-freeze dec 70901B per R23 — next
  round should target M38 freeze 549d27ab explicitly. See F5.)
- Leak method SOUND, Darwin substitution HONEST. ASan detect_leaks=1
  PLATFORM-ABORT quoted verbatim (exit 134, "not supported on this
  platform"); LSan-absent-on-Darwin stated; Apple `leaks --atExit`
  substituted as primary with plain -O1 -g tree (ASan allocator
  untracked by leaks — correct call). Unit leg 33/34 absolute zero +
  test_roundtrip 20 leaks/60128B all harness-main exit-without-free, 0/20
  lib frames (grep over STACK = 0). Smoke-input leg (1232 files / 4928
  encs / 10318 decs / 4928 rt, exact battery-smoke bytes): 2 driver-
  scratch leaks -> freed -> 0 leaks/0B; ASan+UBSan twin exit 0 identical
  counts. CLI leg 6+4 paths zero (+ DECODE_SIZE NONE ROOT LEAK; stdout-
  footer verdict disclosure). ASan unit re-confirm 933/0/21/6 EXACT vs
  M36 freeze + R1. Grouper self-correction (inline grouper over-
  normalized -> counts re-derived from raw logs via uniq; script kept
  for repro, doc counts rule): honest. First-3-traces rule vacuous
  correctly (no LIB leak exists; 22 raw = 20 harness + 2 freed driver).
- Soak counts EXACT. 5 x 120s = 600s wall. Iters 17862656 + 18843648 +
  18846720 + 11159552 + 9748480 = 76461056 stated 76,461,056 EXACT.
  Roundtrips 279104+294432+294480+174368+152320 = 1194704 stated
  1,194,704 EXACT. R1+R2 combined 116.6M / 1.82M consistent with R1
  40.1M/626K (#50-carried). 0 crash/hang/sanitizer-hits/RT-mismatch
  with grep predicate stated per leg. Leg 4-5 throughput dip attributed
  host load (same driver/mix) — plausible, disclosed.
- Grammar counts EXACT. 63120 x2 seeds = 126,240 vectors; 252480 x2 =
  504,960 decodes (4 cap/scratch shapes each: 63120x4=252480 EXACT).
  Leaks twin 0 leaks/0B. Grammar PORT-SIDE ONLY (test_framing.c pins +
  lzmesh.h) — wall-correct. Throwaway -Wunused disclosed, 0 errors.
  Reachability-blind-spot note (leaks = unreachable-at-exit; driver-
  global reachable vs main-local reported; lib stateless per M9 => no
  lib blind spot) reasonable; M9-stateless is inherited second-hand —
  see F4 (low risk: enc 0-malloc grep + dec 1-site + free-path
  inspection + CLI legs).
- Oracle-smoke leg CLOSES R1 gap #1 at smoke tier: FULL smoke 77 seeds/
  1232 cells e05 vendored oracle_probe live, PORT=port_cli_asan,
  3 chunks 26/26/25 PASS/PASS/PASS (82/66/70s), findings 0 lines, zero
  sanitizer strings. Full-tier explicitly still open. Honest scoping.
- F1-note UPHELD: EMPTY set -> F1 NO-NEW-EVIDENCE, record stands;
  gapf1 NOT re-read (wall) disclosed.
- Verdict CLEAN (M36) SUPPORTED as scoped. Gaps (7) complete + honest:
  full tier; per-invocation CLI (6000+ procs, wrap-exit breaks verdicts;
  refusal-path exit-10 frees inspection-only — disclosed); grammar
  bounded; LSan/Darwin; time-bounded (R1 ~200s + R2 600s + spots);
  M36-scope/HEAD-owed; portrepo untouched (all in r2work/, battery
  --out redirected, oracle read-only, no commits).
- Single-vendor caveat carries (Apple clang 21 arm64; Linux LSan +
  quiet-rig still owed in triage post-R11). Not a finding — recorded.

## 3 — Pack6f (solver DONE, emission LIVE, residue, gaps)

- S3.3-VERIFY UPHELD both directions. Decode 17/17 (ib 1..23, topib
  echo, region>index; pack6d L-vectors replicated 5/5: h1/h2/i1/i2/l1
  spot-sums verify, e.g. h1 sums 370, h2 368 EXACT) + encode round-trip
  17/17 (re-encode L0..6 + ib-top5 reproduces index EXACTLY incl h6 ib1
  and j3 ib8) + middle-bits-zero 17/17. ib1-trunc (L0=2) stays OPEN
  (h6 has L0=1) per L242-244 — honest. Margins bounded stable, nowhere
  near flip (pack6e proxy confirmed, min SAVE j1 38B); h4/h5 MIXED-
  stream lower-bound-only + h6-MEANINGLESS disclosures honest; exact
  bit-margins ride solver (gap 1). Correct.
- h6 FULL DECODE verified in-allow. pre 59B = 51+1+6+1 EXACT; lits
  1-7 x2 + 8-44 x1 = 51 EXACT (u=44); lit_run 50+1=51 EXACT; mc
  31+426=457 ml=459; d=(8<<2)+2+8*3-7=51 EXACT; totals 1+50+459=510=ds
  EXACT; tc1 lc6 litc51 dc1. Lane0 C=2 m=2 k=6 fb=0x07 data=0x3 pad=0x1
  padbit0=1 hi-5b-zero — all 8 bits accounted. Arithmetic holds.
- Residue REFUTED-on-h6 CREDIBLE as scoped. Region 1B lane0 + 4B index
  every bit explained; pre-data fully parsed; no stale window;
  consistent with pack5 T5-pads precedent. S5.5.b residue-in-pads
  UNOBSERVED in Q11 with n=1-rollback-sample caveat; spec claim stands
  on own evidence. Scoping correct — never cite beyond h6/n=1.
- PAD1 SPLIT correct: h6 lane0 CONFIRMED (padbit0=1); dc=0 vecs need
  per-lane C -> solver/emission (gap 8); L00-hi gate U3 unresolved,
  Q11 L00 status unknown in-wall — disclosed.
- SOLVER DONE CREDIBLE. Two-method: package-merge + slot-DP exact-
  minimum + 300/300 random PM-vs-DP cost-agree (n 2..30, L 2..8). T5 h6
  (freqs verbatim RAW): 20x5+24x6 ONLY Kraft-exact 44-mix at 5/6
  (20*2048+24*1024=65536=0x10000 EXACT verified); PM 279 = DP-min;
  meta cost 72 = DP-min Kraft exact; lit-C 33+32+72+279=416 EXACT vs
  8*51=408 -> TAKEN by 8b. Falsifier RESOLVED for spec; near-tie
  CONFIRMED; pack6e ~395 explained 21b low (payload 275->279, table
  ~120->137). Tie-break == Apple 2/2 byte-checkable (uniform44 len5 =
  25-44; h1-meta 0->2,5->2,6->1) + h-shape match; h-shape byte-check
  rides next T5-shape vector (gap 5) — disclosed. q=8 vs q=10 both
  non-binding same result; nSym-interp HELD; per-vector TOTAL C (16 HUF)
  HELD on parse/counts (only h6 freqs observable); overflow double+
  rebuild untested (lengths <=6 << q) — all honest.
- EMISSION LIVE CREDIBLE as scoped (header seam only). Gate met:
  CLEAN (single-region stub->PM ~150 lines + comment header; zero-
  regression argument sound: stub declined ALL multi-symbol, port only
  ADDS acceptances, 257+ still declines) + COMPILE zero warnings +
  oracle-re-green selftest 0 fails. C vectors exact (H6/U44/META ==
  Python == Apple/pack6d where checkable); edges (used0/used1/nsym300/
  33-syms-L5) covered; FUZZ 400/400 C-vs-Python EXACT (seeds 7+99,
  N 8..128, n 2..64) — tie-break port bit-faithful. Header seam:
  `lzmesh_pack1_header(h1 lens)` 0->1 (THE unblock); 8/8 lanes ==
  Python theory EXACTLY (lane0 74b + 7x9b); 8/8 oracle-prefix masked-
  last-byte (lane0 shared 2b=3; lanes1-7 `e3`+1 payload bit); past-
  frontier bytes = payload out of scope — correctly bounded. Byte
  budget 74+63=137b = 17.125B == 33+32+72 EXACT. "First emission" /
  "oracle-confirmed bytes" claims hold at header-seam scope; payload
  (symbol order, batch-40 deal, suffix, pads, index, footer) rides
  parse (gap 4). Shim disclosure (stdint/stddef/string only, build-
  only, never committed) good.
- Gaps 1-8 honest + ordered (per-vector C; nSym-interp w/ sharp L=10-
  unreachable side note; overflow path; payload; 2nd T5-shape; Q11
  errata to queryprobe BODY-1B + 17/18->16/18 — converges Q14 CONFIRMED;
  ib1-trunc; U3/GATE + dc=0 PAD1). VERDICT-line matches body. Wall
  posture (reads listed, S3.3 GRANTED, enc-tail L5737-6356 only, 0
  encodes, throwaway-first, no commits) clean in-allow.
- 0 flags on pack6f substance. Fold owed: pack6f-DIRECT at R43 into
  Q11-CONSUME (g2 DONE modulo binding cases; g1 DONE modulo trunc;
  H3 still owed; emission header-LIVE payload-owed).

## 4 — NEW findings (5 INFO, 0 faults, 0 refutes)

- A46-F1 (INFO, triage-window staleness): R42 "pack6f? no such vehicle
  (rides Q11-CONSUME)" + "sanitizer-r2? no such filing (residuals ride
  post-R11)" are IN-WINDOW-TRUE (neither in triage allow at R42) but
  GLOBALLY STALE at audit time — both files exist and are graded SOUND
  HERE. Never cite R42 "none" as current. Folds owed at R43: pack6f-
  DIRECT (S3.3 + solver + header-seam + falsifier + gaps 1-8) +
  sanitizer-R2-DIRECT (M36 CLEAN + residuals). No fault to R42.
- A46-F2 (INFO, N5-tension carry): R30-verdict "N5 SATISFIED-
  demonstrated" (adopted R42) vs A44-audit "corroboration, not
  acceptance" (per #69). No-fault (A44 out of R42 window). Adjudicate
  at R43: verdict reading governs gate impact (none — N5 never gated
  color); formal scorer-acceptance ceremony rides regrind intake
  either way. Never cite N5-formally-accepted.
- A46-F3 (INFO, audit-numbering carry): R42 rerun-6 "A44-AUDIT owns
  R30/R42 + R23-tail + PUBLISH-R5..." overtaken by A44-filed-as-R23-
  close (per #69). Next audit needs FRESH number (A45 per #69; coord
  confirms). A44 stays closed on its scope, never re-open. R43 to
  re-point the rerun line.
- A46-F4 (INFO, assumption note): R2 no-lib-blind-spot rests on "lib
  holds no global allocs (stateless per M9)" — M9 out-of-audit-wall,
  inherited. Low risk (enc 0-malloc, dec 1-site, free-path inspection,
  CLI legs, grammar twin all zero). Next round: cite-or-re-verify M9
  rather than inherit. Not a downgrade.
- A46-F5 (INFO, DUT-targeting note): R2 HEAD dec 70901B == M38-freeze
  dec 70901B (per R23). Next sanitizer round should name M38 freeze
  549d27ab explicitly (dec+enc+cli pins) + cover refusal-path exit-10
  frees by execution (currently inspection-only) + full battery tier +
  per-invocation CLI sample + Linux LSan. G19 re-grade (R1-DIRECT +
  R2-DIRECT + residuals) rides R31/R25 whichever owns next.

## 5 — Carry-overs (consolidated, none are rows)

- TAIL-REGRIND TOP (parent long run ONLY): 59752 DEC=0 + ENC==16794 +
  COMP==45.2% EXACT under 549d27ab + RAW-89 exact redrive + N4 CC-60-
  vs-64 reconcile + N5 acceptance + N8/F2 re-confirm + fresh unit +
  twobuild. Closes P0. Gates G6 + G5-decode-leg + dec98->99. Sole P0.
- R31-grade (owns next): P0-close post-GREEN + Q11-grade incl Q14
  (g4/g5/errata/estimator) + R7-DIRECT first-hand correct-path + 77-pin
  DIRECT + F3 enumerate-or-soften + F4-exhibit-or-STANDS + R1/PINSET-
  DIRECT + A38-INFO-2 + R39-F5 R20-spot + #67/PUBLISH-R5/R23 folds +
  ~98% re-derive. Grants: Q11/Q14-ANSWERS + pack6e + DIVERGENCE-R7 +
  RUN-R7 (tmp/fullbattery/round7/) + R26 + R20 + R1/PINSET.
- PUBLISH-R5 DIRECT owed (second-hand via #67); publish NO (THREE
  hard-blockers: P0-tail-substantial + emission ZERO + H2/H3 parent-
  side; B1+B5 gate; two-build absent one-vendor leg).
- Q11-CONSUME remainder (pack6f-updated): g2 solver DONE (nSym/overflow
  binding cases owed) + g1 lane-split DONE (ib1-trunc OPEN) + margins
  bounded (exact ride parse) + residue REFUTED-on-h6 n=1 + PAD1 h6-
  CONFIRMED (dc=0 owed) + H3 payload-decode owed + header-seam LIVE
  (payload rides parse) + 2nd-HUF + meta/maxlen + tie-break + bo-fold +
  Test4-T-HUF + T6-enc + enc-reverify + rig HUF rows + Q11-F1/F2 + d17 +
  pack6d gaps 1-5 parent-side + Q11 errata fixes queryprobe-owned.
- Post-R11 confirmatory: T4 ZERO + T5-FROZEN-hygiene + q1-gate + pre-
  gates L0[6]/Pass0/R16 + sanitizer residuals (HEAD/M38 round + full
  tier + CLI sample + LSan/Linux) + (floor,cap) sweep + triple-arm +
  small-cap INFO.
- Q15-ROUND fresh number AFTER REGRIND-GREEN (gap-i + F4 + F3 + Q13-1B
  + tc14 1-probe). Q14-number CONSUMED. Never Q13-cite, never before-
  regrind.
- #53/#58 tension STANDS (credit ONLY M23 T6 7/7; compverify 7/7 +
  oracle cross-legs owed). M38-commit PARENT-OWED (freeze staged, not
  git repo). M38 gaps CLOSED (remove from carried-not-failed). H41
  extends R23-tail-decode + PUBLISH-R5 + R30-grade + A44 rows. R22-
  direct + COMP-R10 + S5.2/T5-EXTENDED + pins + G21 H38-H41 queue +
  budget-cap + cleanup-HELD + e00-LANE-OUT all carry.

## VERDICT-line

- R42: SOUND. R30/R23 DIRECT folds faithful (second-hand convergence
  via #69 R30/A44 rows strong); #67 intake-grade correct; 2+1+0 exact;
  open 30 HOLDS; P0 refuse-side tail-substantial regrind-gated; zero
  new rows. "R42 none" lines for pack6f/sanitizer-r2 are windowed
  truths, globally stale — folds owed R43 (F1).
- R2: SOUND, CLEAN (M36). Leak method sound; Darwin substitution
  honest; soak 76,461,056 + 1,194,704 exact; grammar 126,240/504,960
  exact; oracle-smoke closed at smoke tier; M36-scope explicit; HEAD
  round owed (name M38). Gaps complete. Verdict stands M36-scoped.
- Pack6f: SOUND as scoped. S3.3 verified both directions; solver DONE
  (PM+DP+fuzz+tie-break 2/2); lit-C 416>=408 TAKEN 8b near-tie,
  S5.5 HOLDS, falsifier resolved; header seam LIVE 8/8 theory-exact
  8/8 oracle-prefix (payload rides parse); residue REFUTED-on-h6
  (all-bits-accounted, n=1 caveat kept); PAD1 h6-CONFIRMED; gaps 1-8
  honest. Emission = header bytes only; never cite payload-green.
- Findings: A46-F1..F5 INFO (staleness x1, tension x1, numbering x1,
  assumption x1, DUT-target x1). 0 flags, 0 refutes, 0 re-opens.
- AUDIT-R46 COMPLETE. No commits.

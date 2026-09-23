# AUDIT-R40 — R37 P0-fold audit (P0-R7R1 row + R36-stack + A39-carry)

Date: 2026-09-17. Scope: (1) P0-R7R1 row (basis-29? direction? P0-dead narrowing? u7-watch?);
(2) R36-stack reconcile (fork? counts?); (3) A39-carry; (4) NEW findings + carry-overs.
Read-allow ONLY: REFRESH37-NOTES + OPEN-FIXES (x37 stack) + AUDIT-R39 + REFRESH28-NOTES +
DIVERGENCE-R7 (R7 record) + MAILBOX tail (#60 filed; #57–#59 context). No .c. No commits.

Fallbacks (disclosed): DIVERGENCE-R7.md ENOENT at 4 wall-permitted guesses (tmp/verdict/,
tmp/triage/, tmp/testlane/, tmp/) — same class as R28 (8 ENOENT) + A39 (4 ENOENT). R7R1 basis
graded mailbox-first-hand via #57 (RUN-R7 + DIVERGENCE-R7 read FULL direct by mailbox author)
+ #58/#59/A39 corroboration. OPEN-FIXES read x37 stack + R37/R36 sections (R36-direct cross-check
via #58's 653-line FULL read, stronger than stack body). Wall held, no search.

## Verdict: CHAIN SOUND. R37 P0-fold MOSTLY UPHELD — 1 FLAG (direction inverted) + 5 INFO.

## (1) P0-R7R1 row — ROW+COUNT UPHELD, direction FLAGGED, narrowing UPHELD, repro UPHELD

- Basis R7R1-29 CORRECT: UPHELD. R37 "29 DEC_A e00" matches #57 first-hand EXACTLY
  (29 rows, olen-51/tag-01/n=50..100, 29/29 redrive CONFIRMED, 470-stream boundary 29/441,
  same-12B-header splits, F9c 59/75 holds, zero misdecode). A39 §(2) concurs. Count stands.
- Direction INVERTED: FLAGGED (R40-F1, load-bearing record error). R37: "decoder-ACCEPT vs
  oracle-REFUSE" + "u6x over-fire (hunks widen ACCEPT past oracle)". #57 first-hand: "oracle-ok-
  exact + port-refused-empty rc10 fail-closed". A39 corroborates (#57 direction). R28 (same
  brief-second-hand grade as R37) wisely states NO direction. Correct form: decoder-REFUSE vs
  oracle-ACCEPT — port-side residual refuse gate (u6x UNDER-narrowed/residual, NOT over-fired).
  R38 must reword + never-cite inverted form. Fix lane unaffected mechanically (works from
  round7/ files), but record + downstream cites (R38/R29/publish-R3 B-row) inherit the error.
  R37's L0-COMP "DECODER over-fire / accept-side rows" wording inherits the same inversion —
  reword to decoder-axis/decoder-refuse-side (substance "not emission path" CORRECT, upheld).
- P0-dead narrowing SOUND: UPHELD. "Dead survives ONLY inside probed classes (Q8 30/30 +
  Q12 14/14 + Q13 3/3)" converges EXACTLY with R28's B2-only scope ruling + A39-F3 bare-vs-B2
  (R37 predates both — independent convergence, strong signal). Never-cites carried correctly.
- Repro SAVED: UPHELD (#57 confirms r7r1-e00-n50-olen51.bin + dec_triage.log 29-row list).
- Proof bar SOUND: UPHELD. "29/29 agree + 0-new + no-growth REV-8-style + lineage, same
  pools/seeds" is direction-neutral and stands unmodified post-F1-reword.
- u7-fix RUNNING: UNVERIFIED-brief-grade, u7-watch (R40-F4). #57 (direct R7 read) has NO u7
  row ("NOT in read lanes, parent maps"); #58–#60 carry as next-round item, never confirm
  running state. R37 honestly brief-carries it + "never cite u7-fixed" — correct discipline,
  no fault. Carry as watch.

## (2) R36-stack reconcile — UPHELD (no fork; counts continuous 29→30)

- No fork: R37's x36-stack carry VERIFIED vs R36-direct (#58 FULL 653-line read): split 4+1+0,
  open-29 third-hit (R33→R35→R36), 0P0/1P1, composition all MATCH EXACTLY.
- Counts continuous: 29 +1 P0-R7R1 −0 = 30 EXACT. Every fold accounted (A37 net-0, T5-R1 net-0
  rerun-item, R7 net-0 stall, #56 net-0). P1 1→1 ZA-415 ✓. "29 HOLDS third-hit SUPERSEDED by
  P0-spawn" ✓ sequencing, no fault.
- R36-notes-absent now STALE (R40-F2, INFO, no fault): R37 "file never written/absent" was
  correct-at-read; file EXISTS now (653 lines, #58 + A39 read FULL). Same landing-lag class as
  R37-notes-absent-at-A39 (present now). Stack carry verified, harmless. Optional R38 direct-fold
  for hygiene (low value — two downstream verifications already). Grade split 2+2+1 stands as-read.
- Open-30↔28 TENSION: CONCUR #60 (R40-F3, INFO, not fault). R28-predicted/A39-carried 28 rests
  on rerun-items-as-rows (−1 T4 −1 R7/R7R1); R37-formal 30 applies standing never-a-row convention
  (bundle/rollover items aren't rows — else open would be ~50+, not 29/30). R37 predates R28
  (couldn't see the prediction); R28's own caveat "verdict-tracked, triage owns". Audit opinion:
  30 is the continuous count; R38 owns formal adjudication + adopt never-a-row for record/bundle
  closes going forward.

## (3) A39-carry — ALL DISPOSED (open-28 expectation SUPERSEDED by R37-formal 30)

- A39 read R37 as ABSENT→R36-fallback; R37 NOW PRESENT. A39-carried "open-28 R37-formal"
  SUPERSEDED (convention, not fault — see R40-F3). A39 arithmetic 29−1−1+1 EXACT-as-arithmetic,
  premise (bundle-items-are-rows) rejected by counts-owner.
- F1 (F4 exhibit): R37 takes no F4 position — carries clean to R29/next-audit. ✓
- F2 (R36b label): R37 text F2-clean (never adopts R36b; its "R33b remainder" is pre-existing
  distinct). Satisfied-by-absence. ✓
- F3 (bare-P0-dead): R37 "never cite P0-dead unqualified" MATCHES EXACTLY (predates F3). ✓
- F4 (77/77 pin + R7-DIRECT): R37 cites 59752/59752 only, never 77/77 (correct avoidance of
  unverified count) + carries R7-DIRECT as SOLE direct debt. ✓ Position correct; pin still owed.
- F5 (R20 provisional): R37 defers to R28 ("469-note + R20 quals standing notes, R28
  adjudicates") — correct-as-predated. R20-direct spot-check still owed (any granted lane). ✓
- F6 (mailbox advanced): sequencing, no action. ✓
- Never-cites: R37 converges on ~full A39 set independently (bare-P0-dead, P0-vacant,
  12/12-accepts, predicted-diverge, floors-unprobed, Q13-unseen, gap-i/F3/F4-via-Q13, 17/18,
  framing-beyond, T4-split-open flip correct). Strong consistency. UPHELD.

## (4) Fold-fidelity spot-checks (supporting) — ALL UPHELD

- A37 FULL: Q13-upheld + R27-absent-STALE-x2 (filed #56 + R36-direct ✓) + R35-upheld +
  #55-faithful + F1-numbering/Q14 + F2-record-only + F3-Q11 — FAITHFUL vs #57 A37 rows. ✓
- T5-R1 DIRECT: R1–R4 split + UNREPRODUCIBLE-rest + HYGIENE + sole-gate-satisfied — matches
  #57/#59/R28/A39 triple convergence. R36 "never cite T4-closed" flip correct. ✓
- #56 intake VERIFIED vs R36-direct: R27/A36/Q13/Q11 rows all R36-covered per #58 ✓
  (intake-grade, honestly graded). Hex-triangulation note consistent w/ A38 R3 first-hand.
- ENC-937/E2a-0/COMP-45.2% INFO-no-rows: UPHELD (R28 disposes ENC as pool-measure; A39
  confirms EXACT; no rows warranted; "never cite as parity/defect" guards sound).

## NEW findings (1 FLAG + 5 INFO) + carry-overs

- R40-F1 (FLAG — P0 direction inverted, reword owed R38): "decoder-ACCEPT vs oracle-REFUSE" +
  "u6x over-fire / widen ACCEPT past oracle" → "decoder-REFUSE vs oracle-ACCEPT" + "u6x
  residual/under-narrowed refuse gate". Evidence: #57 first-hand redrive (oracle-ok-exact +
  port-refused-empty rc10 fail-closed, zero misdecode) + A39 + R28 non-commitment. Also reword
  R37 L0-COMP "DECODER over-fire / accept-side rows" → decoder-axis/refuse-side. Proof bar
  (29/29 + 0-new + no-growth + lineage) STANDS direction-neutral. Never-cite inverted form.
- R40-F2 (INFO — R36-notes-absent STALE): file exists (653L, #58/A39 FULL reads). Correct-at-read
  landing lag, no fault. Optional R38 direct-fold (low value).
- R40-F3 (INFO — 30↔28 convention, concur #60): R37-formal 30 continuous under never-a-row;
  R28-predicted 28 mispredicts triage convention. R38 adjudicates formally; audit: adopt 30.
- R40-F4 (INFO — u7-RUNNING unconfirmed): brief-grade only, no in-wall corroboration (#57: not
  in lanes). Carry u7-watch; "never cite u7-fixed" discipline correct.
- R40-F5 (INFO — sequencing bundle, concur #60-next): R37 rerun-2 (R28) + rerun-6 (A38) NOW FILED
  → close at R38. Q11-consume PARTIALLY satisfied by pack6d (len44 + H1-symbolic DONE; H2/Test4-T/
  T6-enc/re-verify/rig/F1-F2/d17 still owed). Grammar-grant MOOT (pack6d FOUND in-wall). No fault.
- CARRIES (no new rows): P0-fix + R7-tail-reverify TOP (proof bar stands); R7-DIRECT first-hand
  (sole direct debt; R39-F4 77/77 pin rides); R38 adjudications (F1 reword + 30↔28 formal +
  rerun-2/6 closes); R29 verdict (#60-next-3 unchanged: Q11-grade w/ H1-symbolic, R7-DIRECT, F3 +
  R39-F1, R1/PINSET-DIRECT, A38-INFO-2, R39-F5 R20-spot); Q14-round (gap-i + F4 + F3, fresh number);
  Q11-consume remainder; L0-COMP + v2 (e00 LANE-OUT); wrap #53/#58 + M12; pins batch; post-R11
  confirmatory; packer/solver → VERDICT; two-build + perf/docs/license; cleanup HELD (0 freed).

## Never-cites (extend: R40-F1 forms)
- Never cite decoder-ACCEPT-vs-oracle-REFUSE / u6x-over-fire-accept / P0-R7R1-accept-side (use
  decoder-REFUSE-vs-oracle-ACCEPT / u6x-residual-refuse / P0-R7R1-refuse-side). All prior
  never-cites carry (bare-P0-dead, R7-stalled, pool-artifact-open, G16-qualified, T4-gate-open,
  12/12-accepts, decode-wide-99, B2-P0-open, R7R1-as-G16, Q11-graded, H1-pinned→now-symbolic-pinned
  per pack6d, HUF-emitted, enc-reverified, R7-DIRECT-graded, F4-satisfied-till-F1-exhibit,
  R36-P0/R7/T4-current, H38-only, gap-i/F3/F4-via-Q13, R36b, 17/18-lit-HUF, EXPECTED-DIVERGE).

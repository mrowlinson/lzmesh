# LANE-R28-PARENT (land: collect + verify-all-first-hand + FF lane-4 + export/push)

lane: r28-land | branch: lanes/r28-r28-land | base: fdd6327ba
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-land
window: LAND-WINDOW fused (tiers + merged-verify, NOTE-r28-LAND-GO).
criterion: R28 SHIPS >=1 narrowed-gate variant (>=5 SEP flagship + 0 slower +
layout-perturb PASS + FULL/HOLD/FRESH/d77 NEW=0 + TRUE-scalar units + both
conventions). RESULT: HELD — 0 R28 ships. NO-PROGRESS vs ship bar (changed
approach mandatory R29), measures wave (17 DONEs banked, gates GREEN).

## 1. verdicts (numbers first)

- V1 merges: 16 owner DONEs merged (flex1 V7 741f049a9+e8588479d, flex2
  b428422f7, flex3 046cf4ec6, flex4 eea1c61e8+79e156c7d, flex5 4d04fe181+
  266fdc295, flex6 6411ce887+f59fbb2d4, flex7 8b8379d24+27d4af62e, flex8
  c432cb184+fd6535eb1, flex9 b2c6612cf, flex10 a8c4866d1) + matrix aca5a287c
  + mL9 TIP 55da99622 + tL5d 516edca69 + memo 41fa6009d + closer. TIPS not
  GO-snapshots (NOTE-r28-land-tips2). Tails applied on owner branches first.
- V2 tiers (matrix turnkey, pid 41445 exit 0): units 1083/1076/0/0 x2 both
  modes TRUE-scalar (flaglines 51, streams 12/12 IDENT) + smoke 1232/0 x2 +
  gate 0 NEW (HOLD 3008 / FRESH 3008 / FULL 12784 / d77 57904) + forensics
  R26-identical (FULL 0 / HOLD 3 md5 28e88582 / FRESH 8 md5 c67cba34 /
  d77 BYTE-IDENTICAL). pins enc 3fec8aa3 / dec 5a147a81 PINS-OK.
- V3 merged-verify (pid 65787 exit 0): pins PINS-OK + smoke 1232/0 + gates
  77936 cells fail 0 (FULL 12784 / HOLD 3008 / FRESH 3008 / d77 57904).
  forensics transfer from tiers (same pins, same sources). evidence:
  port/results/r28land-verify/.
- V4 sources: merged tree enc/dec md5 == ship tip (3fec8aa3 / 5a147a81).
  3 SHIPs in tip unchanged (tL9d D1P4+PGO +23.8%, tL5d pure-PGO +8.2%,
  tL5d-d1 L0 +20.1/+17.9 rel). no R28 source ship (no narrowed-gate
  variant ran ship timing).
- V5 recomputes: matrix 24/24 EXACT + PGO 24/24 EXACT (cmp-compare.py v2:
  medians/bands/n/verdict-side + own-medians uplift).
- V6 kills/banks: stack EVER-dead (unconditional math) + SFX op-cut EVER
  (S46) + B-v2d EVER-subsumed (S47) + T3 pos-hoist + F2 + mask-table +
  drain-BP/BP-primary. banked: H1N1 compiled-priced bytes-GREEN +
  B-canon O(n) + B-hist N-gates + layenc PINNED pack + mL5e watch +
  tL0e-veto hunt (NEW) + PGO streak ENDS 18.
- V7 comms: Q/A 24/24 CLOSED (land Q1+Q2 via ANSWERs; 9 FORMALs consumed) +
  drops 31/31+ cited + mailbox snapshot 149 files committed + mL9 adopted
  claimless per ORDER (T1 6/6 PASS, units x4, oracle 24/24 1e627ce5,
  profdata EXACT, HALT0) + memo tail adopted (sec5 close-out 41fa6009d).
- V8 land artifacts: FF lane-4 -> land tip (see sec2) + export.sh
  twice-identical + public push + clone-verify TREES-IDENTICAL (see sec2) +
  SKIPPED S44-close/S45/S46/S47 + README/WAVES R28 finalize (0 [LAND:]).

## 2. merges + landing record

- merge order (all --no-ff): flex1..flex10 (tails on owner branches first:
  flex1 V7, flex4 concur JOIN, flex5 SPEC BINDING, flex6 N-gate measured,
  flex7 pins+SKIP, flex8 rulebook v2) + matrix (tiers evidence) + mL9 TIP
  55da99622 (adopted claimless per ORDER-r28-land-mL9adopt: STEPS 1-6,
  T1 6/6 PASS cells-exact fail0 findings-empty, units x4 rc0 1083/1076
  scalar-47, oracle 24/24 1e627ce5, profdata b9059d59+ab47e992 EXACT,
  HALT0, commit 6695fb79d) + tL5d 516edca69 (4th arm SKIPPED dead per
  ANSWER-2) + memo 41fa6009d (sec5 close-out, adopted claimless per
  ORDER-memoadpot) + closer.
- mailbox snapshot 149 files force-added (tmp/NOTE-r28-* + PARTIALs +
  Q/A + drops consumed). recomputes 24/24 EXACT x2 committed.
- fold: README R28 tables + HELD sentence + sources/paths,
  WAVES R28 entry, SKIPPED S44-close/S45/S46/S47 (commit 74f935c64).
- verify evidence: port/results/r28land-verify/ (13 summaries + logs).
- FF: lanes/lane-4 fdd6327ba -> land tip (FF-OK, base==lane4).
  export.sh twice-identical, public push + clone-verify: see
  NOTE-r28-DONE-land for SHAs (run after this note commits).

## 3. verify-all-first-hand (land-observed)

- tiers pid 41445 exit 0: pulled + asserted units 1083/1076/0/0 x2 both
  modes TRUE-scalar + smoke 1232/0 x2 + gate cells exact + forensics
  md5s 28e88582/c67cba34 + d77 BYTE-IDENT. remote tiers-ev cleaned.
- merged pid 65787 exit 0: pulled + asserted pins PINS-OK + smoke
  1232/0 + 77936 cells fail 0 (FULL 12784 / HOLD 3008 / FRESH 3008 /
  d77 57904). remote verify-ev + r28mL9-H1N1 re-push cleaned, 0 left.
- slot: CLAIM-air-slot LAND-WINDOW filed 15:14Z, released post-clean.
  caps honored (--mem 4G --cpus 2, batch only, oracle-gate 24/24 green).
- comparator: cmp-compare.py v2 fixed v1 false MISMATCH (uplift sign +
  verdict parse); PGO shim orientation port=bbase apple=bnew.

## 4. comms + Q/A

- Q1 (poll contract) CLOSED via ANSWER-r28-land-1: NOTEs first, then
  claims, then branches; claim-absence = AMBIGUOUS never DONE.
- Q2 (adoptions) CLOSED via ANSWER-r28-land-2 + ORDER-mL9adopt: fused
  LAND-WINDOW, LAYENC SKIP (no ship variant gates nothing), tL5d-4th
  SKIP (dead). memo dark 2.5h flagged -> ORDER-memoadpot executed.
- 9 FORMALs 14:48-14:56Z consumed (Q/A 24/24 diff 0). drops 31/31 cited.
  send->ack bar: WINDOW-CLOSED ack pending at note time; triples in
  dispatcher record. inbox drained every turn (waitmsg 0), hb ~33+.
- clock skew noted: 2 drops future-dated 13:45/14:00Z vs 13:26Z.

## 5. banked vs killed (R28 ledger)

- BANKED (bytes/code, no timing): H1N1 micro COMPILED-priced + T1
  bytes-GREEN (BANK-bytes-only) + B-canon O(n) + B-hist 2/8-lane
  (N-gates 2048/4096 measured skewed, TIMING-WORTHY) + layenc PINNED
  pack (E2a+E2b REQUIRED, n=35, bounds, ab47e992 gate) + mL5e T3 watch
  (2/3+1/3 converging, +5.3 STANDS) + V0-warmed HOLD + H2 ephemeral +
  mL1e SEP reprice WATCH (+5.1) + tL0e-veto HUNT (NEW lead: PGO-slower
  deepening -1.0 -> -2.3, mechanism UNKNOWN).
- KILLED EVER: union+E2+H1N1 stack (unconditional +0.011-0.355% <<
  +0.6) + SFX op-cut (S46, T1 floor no-vehicle) + B-v2d cut (S47,
  compiler-subsumed) + T3 pos-hoist (0 savings) + F2 (slower) +
  mask-table (do-not-burn) + drain-BP/BP-primary (warmed lottery:
  put EXONERATED, BP KILLED, solve-D sole lead).
- PGO streak ENDS at 18 (tL0e -2.3 PRIMARY-veto BINDING; bars ALL
  PGO-stack ships with tL0e SEP-slower).

## 6. criterion verdict

- ship bar: NOT MET (0 narrowed-gate variants reached ship timing).
  wave = NO-PROGRESS vs bar. R29 MUST change approach (no same-briefs
  rerun): L1 tL0e-veto HUNT first, L2 region-bed timing verdicts,
  L3 phase-split + PMU, L4 H2 coverage-diff, L5 mL1e confirm-or-revert,
  L6 union prescreen kill-or-pass.
- measures delivered: 17 DONEs, gates GREEN, forensics clean,
  3 EVER-kills, 9 banks, S45 frontier pinned. HELD with full record.

## 7. frontier handoff (S45 detail)

- ships in tip: 3 (tL9d D1P4+PGO +23.8%, tL5d pure-PGO +8.2%,
  tL5d-d1 L0 +20.1/+17.9 rel, +31.8/+21.4pp gap-share, dec 5a147a81).
- next-slot order: (1) tL0e-veto mechanism hunt (blocks PGO-stack
  ships), (2) canon/hist bed timing verdicts, (3) H1N1-bank timing
  (micro only; stack dead), (4) phase-split solve-D, (5) mL1e reprice.
- layenc: staged gate PINNED+BINDING for R29 (run SKIPPED no-ship R28).
- reopen rules: S46 needs new algo-op class + price-before-burn +
  bytes-gate-then-slot; S47 needs new backend shape with in-loop sts.
- src paths: port/results/r28land-verify/ + r28matrix-*/ + LANE-R28-*
  + NOTE-r28-DONE-* + tmp/hints/drops/ (31) + SKIPPED S45/S46/S47.

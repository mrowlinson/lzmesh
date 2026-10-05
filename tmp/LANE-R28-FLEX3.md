# LANE-R28-FLEX3 (p1-locus: region census + rank + beds, static/counts-only)

lane: r28-flex3 | branch: lanes/r28-r28-flex3 | base: fdd6327ba
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-flex3
adopt: CLAIM-r28-flex3-p1-locus (pool first-claim-wins; h1n1-solo CLAIMED,
stack-math DONE, p1-locus stalest + static-only + unblocks mL9-Q3/memo-FORMAL).
toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), -O2 -std=c11 -Wall -Wextra.

## 1. verdicts (numbers first)

- V1 R28==R27 IDENT 9/9: r2 8/12, put_l0 262144/524288, fast 2144/816,
  flush 64/96, lengths 8/12, m8 32774/65546, stock 0/0, huff/slow 0/0.
  enc 3fec8aa3, corpus 2d678b3f/348be8c7 EXACT. cov warn0, runs rc0/rc0.
- V2 RANK (PRELIM(c) >=10K/flavor, by min): R1 hist.4lane.m4 65542/131082
  + R2 V2d.m8 32774/65546 + R3 r2.m8-overhead 32774/65546 + R4 canon.symM
  21040/31560. all symmetric (2.00x S / 1.50x B). vehicles NAMED for R1
  (lane-dial 1/2/4/8, sums-commute-exact) + R4 (O(n) single-pass canon);
  R2 needs -S-read; R3 compiler-lean, no bed.
- V3 CUT: R5 rank-sort (~50K vs ~3K, radix 16/0 vs msort 0/12) + R6
  s3.depthWhile (21382 vs 1848, 11.6x). alphabet-driven algorithm
  divergence => P1-definition-FAIL (same-sign-required). P3-class pointer.
- V4 PATH: V2-stream u36m_try x2 runs (top double-dispatch), k=4/6 blocks,
  1-build-1-emit/block/run; emit_inner/emit/want/m_emit ALL 0. TRY-capture
  SHIPPED => walk-elimination DEAD. per-byte 2x corpus both flavors
  (rank-invariant). solve 0/0 (skip-solve 100%), scalar/stock arms 0/0.
- V5 Q/A 2/1 (Q1 PRELIM in, Q2 filed; FORMALs memo-owned at exit).

## 2. method (reproducible)

- rig: banked dual-l0-census.sh + cov-parse.py (lanes/r27-r27-memo via
  git-show, never checkout) + coverage steps per duall01; base-arm ONLY
  (P2 CLOSED-EVER). extended parser: 20 fns + 100 region lines @R28 base.
- run: port/bench/flex3-r28/ (cov build + -n 1 -l 0 mixed/text + profdata
  merge + llvm-cov export). wall 62s (memo-authorized static/counts per
  PRELIM(b); slot HELD matrix entire run => ZERO Air submits, claim-polled).
- committed: tmp/flex3/ (census.sh + regions.py + census-mixed/text.tsv +
  mixed/text-run.log + DROP copy + web-hist1) + this LANE. NOT committed:
  bench-cov bins + *-cov.json (~20MB) + profraw (regen: one script run).

## 3. Q/A (2/2 filed; 1 PRELIM in, 1 PRELIM + 2 FORMAL owed)

- Q1 (region scope + bed ownership + threshold): PRELIM IN — wedge ACCEPTED,
  u35-cold AMENDED, region = source loop + both-flavor trips (both>0 req),
  owner = flex3 SELF-SERVE (this census), entry >=10K/flavor rank-by-min,
  same-sign REQUIRED pre-vehicle. FORMAL owes BINDING + mL9-2(c)-amendment.
- Q2 (census concur + shared-rig Q2-solve + B-auth): FILED, PRELIM owed.
  B-hist/B-canon builds owner + order (bytes-gate local-oracle THEN slot)
  await memo. FORMALs memo-owned at exit (diff-0: re-checked answers/ at wrap).

## 4. comms (bus live 13:19Z; BUSUP-late lane-9 logged; inbox drained 2/2)

- in: BUSUP-r28-late-r28-flex3 (Q1 acked 0.00s) + m1791207868-eb5c (memo Q1
  PRELIM notice).
- out: m1791207708-1407 (memo Q1) + m1791207708-5889 (dispatch adopt) +
  m1791208351-c09e (memo Q2+DROP) + m1791208351-7868 (mL9 Q-2c pointer) +
  m1791208351-6551 (tL5d t2solve1-consume). all post-BUS-UP; ack triples
  dispatcher-reported at land.
- claim: canonical CLAIM-r28-flex3-p1-locus.md (ENV-verbatim; no dup per
  lane-id ruling + flex1 precedent). removed at DONE. no PARTIAL (delivered).

## 5. reads ledger (every drop/answer read: used/ignored + reason)

USED: mL9-1-PRELIM/FORMAL (P1 existence -1.6/-4.0, locus table, Q1b bed) +
mL9-2-PRELIM (fn-exhausted HOLD + next-wave lever = this bed) +
tL5d-1/2-PRELIM (F1 VALID-flip noted; solve-audit method; shared-rig
precedent) + t2solve1 (radix-msort lead CONFIRMED; W+k1 ACK) +
duall01/decleg1 (census template + counts) + sfxf11 (decode-SFX pointer
read, no encode claim) + r28road1 (hunt map H4/R1-R3 fit) + stackmath1
(base-IDENT + recompute + KILL stands) + p1valid1 (P1 = drain-split proof)
+ P1-ANSWERS skimmmed (decode-spec P1, different P1 — ignored after
identify) + flex1-LANE (split-ruling + claim-hygiene precedent).
IGNORED: HINT-h1n1-solo-1/2 (H1N1 solo screen; no locus bearing) +
rigvalid1/f1valid1 (decode/F1 validity; no P1 bearing) + dirty28 drops
(other lane family).

## 6. land

- land merges: this LANE + DROP-r28-flex3-p1locus1 + Q1/Q2 (+PRELIMs/FORMALs
  when filed) + tmp/flex3/ scripts/TSVs/logs. claim removed at DONE.
- next: memo Q2-PRELIM (concur/rig/auth) -> B-hist/B-canon builds + B-v2d -S.

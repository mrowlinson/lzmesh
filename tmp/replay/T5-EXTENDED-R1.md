# T5-EXTENDED-R1 — T5-EXTENDED core execution on M39 DUT (replay lane)

Date: 2026-09-17. Lane: replay (extended-exec runner). DUT: M39 merged
tree (tmp/portrepo working tree, M39-LOG MERGED state). No riders run
(per brief). No commits. Zero source edits (freeze re-verified post-run).

Reads (4, per brief): T5-EXTENDED-PLAN + T5-REPLAY-R1 + M39-LOG (M39 DUT)
+ MAILBOX tail (#100). FORBID honored: no main LZMESH/ contact of any
kind. No sealed-lane reads (queryprobe/testlane/compverify vectors NOT
accessed — legs needing them are recorded HOLD, never substituted or
invented, per plan §2 "missing = HOLD".

## 0. DUT pins (verified first-hand, pre AND post run)

- tmp/portrepo/src/lzmesh_dec.c 70901B/1928L sha256
  549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
  = M38 freeze EXACT = M39-LOG FREEZE EXACT (pre + post identical).
- tmp/portrepo/src/lzmesh_enc.c 262577B/7413L sha256
  0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  = M39 R14-FULL pin EXACT (pre + post identical).
- Freeze-identity leg: GREEN (cmp-silent pre-vs-post on both files;
  sole writer this run = none to portrepo sources).

Wall-lift gates (plan §3, as-observed here): W1 HOLD-as-REENCODED —
M39 DUT is the M38 dec freeze + as-pinned enc (dec untouched, verified),
NOT the bare M38 tree; decoder legs unaffected per plan §2-4. W2
PARTIAL — oracle live proven first-hand (below); pin 60080c8a no-drift
HOLD (pin vector sealed); budget-cap ruling absent (oracle calls kept
minimal outside sanctioned smoke runs). W3 HOLD — sealed corpus/vectors
ungranted. W4 NOT-MET — storm-runner session (plan wants LONG-run);
all legs below are short-horizon; no resume needed. W5 v2 — no v3 legs
attempted, v2 FROZEN honored (no S3.10-affected claims).

## 1. Leg group 1 — TC1 ~72 accept legs: HOLD (0 run)

Gap: TC1 corpus bytes live in the sealed queryprobe lane; no read grant
in this brief. 0 legs executed, 0 IDENT, 0 flips. NOT run, NOT claimed.
Staging requirement for a granted runner: TC1 bytes + oracle goldens,
expect port ret==n + bytes==oracle byte-exact per leg.

## 2. Leg group 2 — TC2/B2/over-long <200 class legs: HOLD (0 run)

Gap: Q8 30-shape census + replicas.json, Q12 CC-14 + FZ-3, Q13 floors
F1/F2/F3 + C1/C2 all sealed; no read grant. 0 legs executed.
Expectations carried (never cited as results): frozen-count both-refuse
(Q8 30/30 rule), CC accept-where-counts-match (Q12 14/14 rule), floors
both-refuse (Q13 3/3 rule), B2 both-refuse post-Q8.

## 3. Leg group 3 — freeze/o79 + escape-31/tag-11 ext: SPLIT

- Freeze cmp-silent (identity): GREEN — see §0 (pre==post EXACT).
- o79 6/6: HOLD (vectors sealed; 62880B TRUE-79B vector gap carried
  from plan §5 — oldest gap, still open).
- Escape-31 / tag-11 / 12-cell extension: HOLD (filed expectations
  stand unrun; tag-11 r2 ACCEPT EXISTS per Q7 NOT re-proven here).
- 0 flips, 0 asym on executed subset (identity only).

## 4. Leg group 4 — guards: SPLIT (runnable subset GREEN)

- Unit (M38 933/0 re-pinned to M39 934/0/20/6 per M39-LOG C5b):
  GREEN EXACT. `make unit` exit-0, 34/34 bins fail=0, pass=934
  (summed per-binary), xfail=20, xpass=6, 0 warnings.
  Log: tmp/replay/extended/unit_r1.log. The single M38→M39 delta
  (test_comp_roundtrip nonrun-emit Le01 n=2048 XFAIL→PASS) is the
  M39-designed pack9 improvement, re-observed, never silent.
- Smoke (superset guard, portrepo-harness oracle legs): GREEN.
  `make smoke` ×2 plain: PASS 1232 cells / 0 fail_cells both runs
  (logs smoke_r1.log, smoke_r1b.log). Plus 1 wrapper-instrumented
  smoke: PASS 1232/0 in 543.4s (log battwrap_stdout.log + battwrap/
  summary.json/findings.jsonl/vectors) — validates the §5 protocol
  end-to-end under observation.
- REV-8 8/8 both-refuse: HOLD (vectors sealed).
- PINSET-R12 124 (90/90 scorer): HOLD (score_r12.py + pins sealed in
  testlane).
- Oracle-live cross legs (NON-T5 support, synthetic 71B vector, no
  sealed input): 2/2 IDENTICAL, 0 asym. port-enc→oracle-dec and
  oracle-enc→port-dec both rc=0, both outputs cmp-IDENTICAL to raw,
  sha256 8ed0698e…f0836c1 all three. Vectors + empty stderrs kept as
  live_*.bin/err. Proves live oracle + cross-tree agreement on M39
  DUT; does NOT satisfy any T5 leg (non-filed vector, labeled support
  only).
- Oracle pin 60080c8a no-drift: HOLD (pin vector sealed; liveness is
  not a pin check — never conflated).

## 5. Oracle/port CLI protocol (learned black-box, first-hand)

No binary inspection performed (no strings/objdump/otool-dependents;
`file` identity + argv/env observation via a logging exec-wrapper on MY
OWN battery run only). Observed argv (smoke tier = e05 only):

- Encode: `./oracle_probe enc eXX` / `./port_cli enc eXX`,
  stdin raw → stdout compressed, no extra env. rc=0 accept.
- Decode: `./oracle_probe dec eXX` / `./port_cli dec eXX` with
  `DECODE_SIZE=<dstlen>` env, stdin compressed → stdout raw.
  rc=0 accept w/ bytes; rc=10 refuse w/ zero bytes (both trees);
  rc=2 = usage error (bare argv or missing op+selector).
- Early rc=2 failures in this run were bare/`dec`-only argv (usage),
  resolved by the e05 two-arg form; corrected with no code involved.
- Protocol summaries: probe_protocol_oracle.txt / _port.txt / _env.txt;
  wrapper: bin/wrap.sh. Raw env dumps (transient, contained one process
  secret via env inheritance) were scrubbed post-run; final secret
  sweep of extended/ = CLEAN.

## 6. Core GREEN bar (plan §4) — as-graded HERE

- G1 TC1 all IDENT: HOLD (0 legs run; §1 gap).
- G2 over-long <200 per class rules: HOLD (0 legs run; §2 gap).
  Never a flip — caveat-close only, and no close claimed.
- G3 freeze cmp-silent + unit same-freeze: GREEN on runnable subset
  (identity EXACT + unit 934/0/20/6 EXACT).
- G4 REV-8 + PINSET + o79: HOLD (all three vector-sealed); smoke
  3×PASS 1232/0 is support, never a substitute.
- G5 0 asymmetric legs: HOLDS on executed legs (2/2 live IDENTICAL,
  3696 smoke cells all agree; 0 asym observed anywhere).
- G6 pin no-drift + complete log: PARTIAL (oracle live proven; pin
  HOLD; per-leg rc/len/sha logged for every executed leg).
- Core verdict: NOT-GREEN (sealed-vector legs unrun). No RED either:
  every executed leg passed; every unrun leg is an owed gap, never a
  failure. Riders untouched per brief (R-T5FULL/R-WRAP/R-S52/R-COMP/
  R-Q15R/R-U18S all explicitly NOT run).

## 7. Gaps + confinement notes (owed, not divergences)

- Sealed-vector gaps (§1/§2/§3/§4-HOLDs) need a granted runner with
  queryprobe + testlane reads; budget-cap ruling owed before any
  ~200-leg staging (coordinator).
- 62880B TRUE-79B vector still absent (plan §5 oldest gap, carried).
- W4 LONG-run not satisfiable from a storm session; T5-EXTENDED proper
  still wants the R23-FLUSH4-pattern sanctioned run.
- Confinement: no LZMESH/ contact; no .c reads; no commits; writes =
  this file + extended/ logs ONLY, with ONE noted exception:
  sanctioned `make smoke` ×2 wrote portrepo/results/smoke via the
  harness default --out (third run redirected to extended/battwrap).
  No portrepo sources touched (freeze re-verified §0).
- Foreign fullbattery round9 run observed (read-only ps during
  sampling) and left untouched; no interference either direction.

READS: 4/4 brief-allowed (plan, replay-R1, M39-LOG, mailbox tail).
Writes: this file + extended/ (unit_r1.log, smoke_r1.log,
smoke_r1b.log, battwrap_stdout.log, battwrap/, live_* proof legs,
probe_protocol_*.txt, bin/wrap.sh). No LZMESH/ contact. No commits.

# LANE-P12-W8 (Tue Sep 29 2026) — STYLE caveman

## Verdicts (numbers first)

- SHIP: skip-solve via in-tree s3_huff at both H5DEEP q-floor sites
  (u35_tryq + h3sym twin). 2 call sites + 1 fwd decl, 0 algorithm
  changes: Huffman first, PM fallback on decline (exact).
- BYTE-IDENTITY (Air, oracle-gated): FULL 57904 base=91/new=91
  ENC_DIFF NEW=0 FIXED=0 (row-level cmp-batt.py). Holdout 3008 3=3
  NEW=0. Unit 1073/0 base, 1075/0 new default (+2 new test), 1075/0
  new scalar. Local 612/612 vecs IDENT. Gate PASSED.
- TIMING (Air slot 1, gated A/B, 0 refusals): n=35 8 SEP/16 OVERLAP;
  n=70 7 SEP/17 OVERLAP, 0 slower anywhere. CONFIRMED FASTER:
  mixed-enc L0/L1/L5/L9 +60.2/+26.7/+21.0/+8.0%,
  text-enc L0/L1/L5 +4.7/+5.1/+4.0%. text-L9 +1.6% OVERLAP (NOISE,
  unclaimed). All dec + zeros OVERLAP (no regressions).
- SPAN-FUSE: cross-call KILLED (W20 0.5% cap + store order
  load-bearing); within-call load-fuse ROUTED (1-3% L9-only ceil,
  needs own lane for clean attribution).

## Re-profile (Air, base e89f3a11, sample(1), enc self%)

| func | tx-e00 | mx-e00 | tx-e05 | mx-e05 | tx-e09 | mx-e09 |
| pack1_solve | 4.4 | 41.6 | 4.1 | 18.8 | 0.5* | 7.7 |
| u35_lengths | 63.7 | 38.4 | — | — | — | — |
| acc_put | 26.4 | 11.0 | 1.5 | — | — | — |
| rank_assign | 0.3 | 6.8 | — | 2.4 | — | 1.5 |
| parse/catchup/slot/k2 | — | — | 29/—/19/19 | 20/—/23/16 | 38/29/8 | 33/25/11 |
| i5_direct | — | — | — | — | 6.1 | 4.2 |

(*tx-e09 n=379 thin, early exit; mx-e09 n=11221 solid.)
W8 ALIVE on mixed (41.6/18.8/7.7%), near-dead on text-e00 (4.4%,
lengths-hist 63.7% = W10's item, out of brief).

## Beds (census rig, Air, bench corpus x 1 encode; bytes IDENT)

- 336/336 solves limit=10, hfit=100% (unconstrained-Huffman maxlen
  <= 10 every solve; hmax 2..10). tryq 1.0 solves/call (no double
  on L0); h3sym 1.0-1.1 (tx-L1 doubles 8/80).
- lim5=0 everywhere (meta path cold on bench corpus).
- L9: direct 515K/221K, span 1.84M/865K, loadn 13.4M/6.8M,
  heq 11K/402K (tx/mx). Span fully inlined (no frame).
- Sample: prof/*.sample (6 cells). Injector: census_w8_inject.py.

## Proof (w8_diff; s3 == V0 lens exactly, multiset == PM when fits)

- 660,488 cases: 488 harvested real + 60k limit-5 stress + 600k
  fuzz (3 seeds x 200k). V2 (ship rule) MM=0, DANGER=0, CONS=0.
- Sensitivity: V1 (package-first ties) MM=66k -> test bites.
- Ship rule sound at q-floor sites ONLY: rank_assign reassigns
  every length by orig-freq rank (per-symbol placement dead);
  mx-scan uses multiset max (equal multisets -> equal max);
  qq-doubling decisions identical; s3-decline/overflow/degenerate
  run PM verbatim. Direct-lens callers (lit_huff_bits, header)
  untouched (keep PM).
- Record: w8diff-record.txt. Tool: tmp/p12-w8/w8_diff.c.
  Unit: port/tests/unit/test_p12_w8_skip.c (4005 cases, in-suite).

## Code (1 commit on lanes/p12-w8)

- bd76c0a4: fwd decl + 2 q-floor sites (s3 first, PM fallback) +
  test_p12_w8_skip.c (auto-wired, +2 PASS).
- Local: 612/612 vecs IDENT (150 synth x 4 lv + 3 corpus x 4 lv).

## Timing (Air slot 1, taskpolicy-t0l0, load1 1.4-1.7, thr 16)

- n=35 (RUNS=5): 8 SEP (text-enc 4 + mixed-enc 4), 0 refusals.
- n=70 (RUNS=10): 7 SEP (text-L9 falls to OVERLAP -> NOISE per
  protocol; n35 SEP does not stand), same magnitudes, 0 refusals.
- cmp.py verdicts only. Local re-run of both TSV pairs EXACT.

## Span-fuse beds (why not implemented here)

- Cross-call (share hashes direct<->span): KILLED. W20 (slot
  head-value memo, same redundancy class) bedded ~0.5% ceil;
  store ORDER load-bearing (last-writer-wins, D3-shadow) so any
  cross-call fuse risks bytes for <1%.
- Within-call (fuse 3B+5B+7B loads at same pos in direct/span):
  open, C2-precedented, safe — but ceil ~1-3% on L9-enc only
  (direct self 4-6%; span share of parse-self unknown, bounded
  by loadn volume). ROUTED to follow-up: needs own prototype +
  battery + slot for clean attribution; bundling here would muddy
  the W8 A/B.

## Air protocol

- Oracle gate: REAL oracle (port/tests/battery/oracle_probe.c)
  24/24 pinned IDENT sha 1e627ce5 (== P11-merge's gate: x-wave
  corroboration). NOTE: first gate attempt used stale
  tmp/apifuzz/oracle_probe.c (availability stub, "NOT defined"
  both venues -> vacuous IDENT); caught by battery CRASH side=
  oracle, rebuilt, re-gated, relaunched. Batteries valid.
- Base e89f3a11 + new bd76c0a4 via git-archive tarballs; Air
  checkout ed9443a8 verified clean BEFORE and AFTER, never
  switched. /tmp/p12-w8 + /tmp/p12w8-*.tar.gz removed at end.
- Sibling p12stores ran batteries concurrently mid-wave (load
  16-22, shards ~36min vs P11 7.5min); correctness unaffected
  (load-insensitive). Timing slot ran AFTER sibling finished
  (0 battery procs, load1 ~1.5, verified quiet).
- Scalar unit note: first scalar run 1066 PASS (9 cli tests skip
  when make clean removes port_cli — known P11 artifact).
  Rebuilt port_cli + re-ran: 1075/0 rc=0.

## Consumed / mailbox

- Consumed: WINS-BACKLOG W8 + LANE-P11-MERGE hold note (W8 +
  direct/span-fuse follow-up), HINT-P11-STORES (W20 decline cited
  for cross-call kill), P11 census/inject + oraclegate + batt +
  cmp-batt scripts (patterns reused).
- Mailbox: polled at open/+30m/+60m/pre-commit; 207 answers, all
  RE-track (Sep 27-28), none perf-relevant. 0 p12 QUESTIONs.
  No QUESTION filed (nothing abandoned; span-fuse routed, W8 run
  to completion).
- Claim tmp/CLAIM-p12-w8.md filed, removed at end. No push.

## Provenance

- Base e89f3a11 (lanes/lane-4); new = lanes/p12-w8 @ bd76c0a4.
- This dir: ab-n35/ ab-n70/ TSVs + GATE.log, cmp-n35/70.txt
  (+ local EXACT repro), ev/ (summary+findings per shard;
  vectors excluded, repro via --seed-offset), batt-compare via
  cmp-batt.py (TOTAL NEW=0 FIXED=0), unit-{base,new}-1.log,
  unit-new-scalar.log, oracle-{local,air}.pinned (cmp-identical),
  oraclegate.py, batt-air.sh, census_w8_inject.py, prof/*.sample,
  w8diff-record.txt. Tools: tmp/p12-w8/{census_w8_inject.py,
  w8_diff.c}.

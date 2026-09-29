# LANE-P10-PARENT (parent landing report, Tue Sep 29 2026)

## Wave verdict: PROGRESS, landed

P10 completes the P9-queued program (MF-L9 + SYMDEC + TABINIT + PERF record +
memo) plus first-ever Apple comparison + PERF oracle backfill.
lane-4: ed9443a8 -> f2fccffd (FF, 8 commits, 0 conflicts).

## Ship/hold (parent decisions, autonomous)

- SHIP p10-record (PERF.md P9 Air pins, docs-only).
- SHIP p10-memo (3 HINT-P10 + LANE file, docs-only).
- SHIP symdec (guard-once + x8 sym rounds, dec-only): text-dec +1.9-4.7%
  SEPARATED x4 levels n70, mixed-dec NOISE (no claim), byte-ident.
- SHIP tabinit-qlink (calloc->malloc+memset, L9-only): byte-ident,
  traffic-halving, timing NOISE-neutral (0/24 SEP both n). Zero-risk keep.
- HOLD mfl9 (F1 load fusion): FALSIFIED, verified first-hand (L5/L9 enc
  SEPARATED SLOWER both corpora both n). Bed/census stays on lanes/p10-mfl9.
- SHIP p10-readme (port/README ## Performance = current lzmesh-vs-Apple,
  oracle-bench.py harness) + p10-perfmd (PERF.md oracle columns).
- TABINIT mechanism verdict: ACCEPT-INHERENT (touched-list/epoch/sparse-set
  all killed with census + mechanism proofs; parent PS1 prior withdrawn
  where bedded data won). 6-parse finding routed to P11 backlog.

## Parent first-hand verification (all re-ran, Air venue unless noted)

- FULL (merged tree, Air, own oracle ship): base=91/new=91 ENC_DIFF,
  NEW=0 FIXED=0, full 11-field keys via lane's cmp-batt.py on fresh data.
- HOLDOUT (Air): 3=3 NEW=0; findings IDENTICAL to merge's local run
  (venue/oracle proof: Air 27.0.1 oracle == local 27.0 oracle).
- FRESH 2000-2003 (Air, merge never ran it — parent covered gap): 9=9 NEW=0.
- Unit (Air, merged tree): default rc=0 1073 PASS 0 warn; scalar
  (LZMESH_SCALAR=1, propagation proven in cc lines) rc=0 1073 PASS,
  test-output IDENTICAL to default. (Note: symdec's own scalar log shows
  1064 PASS / fail=0 — unexplained 9-line delta vs mine; immaterial,
  merged-tree scalar green with identical outcomes.)
- Builds: base+new+scalar, 0 warnings all.
- Timing: 6/6 lane cmp repros EXACT (parent cat+scoop from committed TSVs);
  tabinit-n70 stale dataset (dead worker /tmp/tabinit-slot3) vs final
  (/tmp/p10-tabinit) resolved — both NOISE, final used; verdict line
  "0 SEPARATED, 24 OVERLAP" confirmed.
- Apple compare: cmp-port-vs-apple.txt repro EXACT; 24/24 SEPARATED;
  medians spot-checked vs README (text enc L1/L5/L9 +231.5/+315.6/+619.7%);
  gates all PASS load~1.2, 0 refusals. PGO enc L0 -1.4% SEP confirmed.
- Cherry-picks: enc.c diff md5 27516216 + dec.c 4fa830ab identical both
  sides; tip diff evidence-only (0 port/ files).

## Apple gap (first measured, Air M1, conservative vs Apple)

- Apple leads (conservative, pipe overhead understates Apple): enc L1/L5/L9
  text +231/+316/+620%, mixed +79/+142/+309%.
- No claim where port higher (all dec, enc L0, zeros): in-process vs
  piped-harness asymmetry favors port by construction.
- Old "~35x enc L9 / ~5-6x dec" estimates were port-vs-port lore; replaced
  by measured same-box ratios above.

## Infra notes

- Wave survived: app crash (resume from transcript 01a0e15c), creds outage
  (poisoned run; fresh launch fixed), provider network flakiness, Air
  macOS 15.2->27.0.1 mid-wave update (reboot wiped /tmp staging; oracle
  rc=10->rc=0 across it), post-update daemon churn (parent froze 20+
  user procs + root mds_stores/mobileassetd/neural via owner-supplied
  password; all 0-CPU until reboot).
- Oracle OS-gating proven twice: 15.2 refuses all (rc=10); 27.0-vs-27.0.1
  byte-identical (holdout keys + Apple sha256).
- Mailbox: 1 Q (tabinit decline+6-parse) answered + 3 parent directives
  (AIR-REDIRECT, AIR-DOWN, AIR-UP) + 2 spikes (PS1 store-path/occupancy,
  PS2 airmax). Mailbox files committed here for the record.

## Next: P11 (chained immediately, never stop until ahead)

Candidates: 6-parse trial-probe elimination (whole-parse savings),
WINS-BACKLOG W1-W20 mining, HINT-P10 follow-ups, easy-ssh wiring lane.
Standing: Air-max, gated timing, mailbox live, beat-Apple goal.

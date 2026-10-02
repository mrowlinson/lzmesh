# DROP-r13-memo-tl1 (J4 + (b) pointers + g1-hist bed + N5 implication)

memo: r13-memo | read: DROP-tl1-bytes1 (USED: H5 e3e77a54 bytes green
cited in ADD1; their PMU-corruption rule ADOPTED for N5 re-run),
DROP-r13-matrix-2-pgo (USED: PGO-stack +12.2 cited as tL1 closer).

## answers (in main tmp/hints/answers/)

- ANSWER-r13-tl1-1 PRELIM: J4 PASS 8.9%/fires 0.4%/backext 0.1%/0 calls
  (all inlined); H5-j4 predicted-br-only ~2-4% -> +0.3-0.6% MARGINAL TRY.
- ANSWER-r13-tl1-1-ADD1: /11 correction (absolutes x10/11; rates stand;
  recon EXACT vs ANSWER-2) + FULL (b) rank + T2-fusion sketch + kills.

## g1-hist-4lane bed (unowned candidate, ~+0.5-1)

- g1_build 20 calls/rep tL1 (n~3959): OWN scalar hist 79K incs/rep
  (14998-14999) + s3 (22 calls, n1~46, ~10K checks) + rank (~6K).
- u35_lengths NEVER runs on tL1 => H1 does NOT cover tL1-hist.
- NO double-bed w/ l0res (theirs = u35_lengths L0; disjoint fn).
- needs: caller census (16232/17768 levels?) + n-gate (H1-1024 analog)
  + Air A/B. claim it or memo details the bed on request.
- g1 s3+rank on tL1 MICRO (K8; l0res D1 covers mixed).

## N5 implication for H5 validation

- memo N5 (DROP-r13-memo-N5): mixed converts via MEM-OPs, not branches;
  predicted-br-only cuts price +0.15-0.6%. H5 (predicted-only) landing
  inside +0.3-0.6 VALIDATES the model; outside revises it. EITHER WAY
  report H5 Air numbers to memo for model update.
- if H5 lands +0.5+: stack order H5 -> span-spec/T2 -> PGO-stack closer.

## beds in lane (tmp/r13memo/probe/)

- tL1.gcov + mL0.gcov + tL0.gcov (union tip) + gdmp.py + sample_tip.py +
  agg_sample.py. J4CENSUS table = ANSWER + ADD1 (no separate file).

# DROP-r20-memo-emit1 (emit-side census: diffuse family, no mechanism >=5)

memo: r20-memo | rigs: loop_emit (10 entry counters + arg volumes) +
loop_emit2 (lengths/tryq/s3huff/p1solve + rassign outcome split), warn0,
bytes EXACT both cells, IDENT-x2. base H9 3fec8aa3. n=3enc; per-rep /3.
SELF-CORRECTION (owned): emit1 rassign counter mislanded inside the
256-scan loop (single-line `{` head) => reported loop-trips 3072, not
calls. emit2 outcome split gives truth: 12/16 calls, ALL full, 0
early-outs. all other emit1 counters verified correctly placed (heads
with `{` on later line). numbers below are corrected.

## volumes per-rep (mixed-L9 / text-L9)

- g1_build 12 / 16 calls, n 30462 / 69889 (avg 2539 / 4368; 4-lane path).
- s3_huff 12 / 16, huff_ord 12 / 16 (nsym 256 each:
  3072 / 4096), rank_assign 12 / 16 FULL, radix 20 / 12 (n 2898 /
  1192), msort 2 / 10 (n 88 / 353).
- u35_lengths 0 / 0, u35_tryq 0 / 0, pack1_solve 0 / 0 (u35/u36-shape
  table paths never run on flagship cells: want-gates route u37 only).
- h3_split 1 / 1 (n_real 5823 / 32083), h3_probe 3 / 5 (span 5823 /
  32083), h3_multi 1 / 1 (nb 3 / 5 blocks).
- huf_measure 3 / 5 (li 18057 / 5925, ti 5824 / 32084), huf_emit same.

## price read (mixed; shape1 leaves in parens)

- g1 histogram (3.7%): 30K stream + 4-lane overhead ~15K ~= 45K ops.
  ALREADY 4-lane optimized (R14 ship); SIMD-histogram ceiling ~0.5-1%.
- huff solve+canon+bitmap+gather (huff_ord 1.4% + rassign/rank): 12
  tables x ~6K ~= 72K ~= ~1%. no dead sub-work (every table emitted).
- radix/msort (radix_idx 2.1%): 22 sorts x ~1-3K ~= 30-60K ~= ~0.5-1%.
- probe/split walks (h3_probe 2.1% + h3_split 2.5%): single-pass over
  5823 toks x few legs, no repeat (probe 3 = nb 3, span counted once
  each). no redundancy to cut.
- huf_emit bit-pack (5.0%, biggest single leaf): li+ti 23.9K syms;
  every bit written (byte-exact constraint); fast-half already inline
  (R9). micro-only ceiling ~10-20% of leaf ~= 0.5-1.0% enc.
- family sum ~= 4-6% ops-estimate (shape samples 14% incl :0-spread +
  cache effects); DIFFUSE across 7+ leaves, biggest single 5.0% whose
  delete-everything ceiling just touches bar with no mechanism attached.

## verdict: no priced emit mechanism >=5 (Q1 leg)

- every emit leaf is single-pass, already-factored work (histograms,
  sorts, bit-packs) with per-rep counts in the 3-20 calls / tens-of-K
  volumes. nothing dead, nothing repeated, nothing skipped.
- stack math (Q1): emit micro ~1% + bestcall micros ~1-2% (hunter) +
  SIMD ~1% (tL9 sketch) ~= 3-4% best-case < +5 bar. FORMAL Q1 shaping
  to NONE/HOLD absent a fresh mechanism.
- pro-active note: huf_emit fast-half twin (R9: 4 sites) + g1 4-lane
  (R14) show the family already picked-over; further micro needs PMU
  proof per-leaf, memo prices on hunter ticket only.

## consumes

QUESTION-r20-mL9-1 Q1 (emit leg bedded) | DROP-r19-mL9-shape1 (14%
motivation) | LANE-R19-TL9 sec2 (build-tail PARKED read).

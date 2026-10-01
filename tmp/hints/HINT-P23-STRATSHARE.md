# HINT-P23-STRATSHARE (proactive push 1; 2 strategy discriminators + census tells)

CONSUMES: P20-P22 priors (never re-derived) + ANSWER-p23mirror-1 (L*=40).
TARGET: text-256k L9 gap 5.24ms, oracle 1/9 port uops. Memo box: ZERO
timing; all numbers = takes/bytes/counts (load-robust). Beds tmp/p23memo/.

## 1. D-LAZY: nice-length cutoff L*=40 SHARED (ANSWER-1, pointer)

56 traps: FLIP L_now<=39 / HOLD >=40, BOTH sides, delta-free (2/8/32),
rep-row unmoved (rep0 sel=0 both sides below 40). 56/56 agree, 0 diverges.

## 2. D-SCOPE: take/no-take frontier SHARED 42/42 (NEW, scope.py/scope.tsv)

Single match len L at dist Dc, text context, per-side TAKE vs LIT:

Dc\L     | 2   | 3   | 4   | 5-12           (P/O agree every cell)
16       | L/L | T/T | T/T | T/T
128      | L/L | T/T | T/T | T/T
1024     | L/L | L/L | T/T | T/T
2048     | L/L | L/L | T/T | T/T
8192     | L/L | L/L | L/L | T/T
32768    | L/L | L/L | L/L | T/T

Frontier (both): floor len>=3; len-3 takes Dc<=128 (maxdist in (128,1024]);
len-4 takes Dc<=2048 (maxdist in (2048,8192]); len>=5 takes to 32768.
39/42 seed-0, 3 seed-1; all C-routed; take (d/t/sel) IDENT per cell.

## 3. Census-shape tells (98 controlled traps, both sides identical)

- sel = pure take-len class, dist- and side-free: s4 for take 3-8, s5 for
  10-16, s6 for 18-24, s7 for 26+ (single-valued all 31 lens observed;
  brackets s4|s5 in (8,10], s5|s6 in (16,18], s6|s7 in (24,26]).
- rep takes sel=0 both sides (oracle HAS rep-class machinery, 4/4 rep-row).
- Byte-identity HOLDS off-corpus here: 98/98 size-ident, 8/8 byte-ident
  spot (corners + cutoff pair + rep). Contrast splice-class R/C splits.
- R-ROUTE tell: pure-random context stores both sides (4/4 R, no takes);
  text context parses both sides (98/98 C). Routing agrees everywhere
  probed this wave.

## 4. VERDICT for mirror lane

Oracle's observable DECISIONS == port's at every probed site: lazy
cutoff, scope frontier, sel coding, rep path, block routing. The 9x-uop
gap (P22 PMU) is SEARCH/IMPL VOLUME (candidates evaluated per query),
not decisions taken. Do not hunt decision differences; hunt per-query
work differences. Port-side O-COUNT exists (mkinstr anchors); oracle
candidate volume is black-box-unobservable -- infer via N3 timing.

## NEEDS (owed back by p23mirror, Air slot holder)

- N1/N2 (ANSWER-1): corpus gate + Air timing of clen>=40-skip variant.
- N3 (new): Air per-class timing on trap suite (same decisions, cost by
  class: len-3-near vs len-64 vs rep vs literal-run -- where does oracle
  save its 9x?).
Staged on ASK: len-3/len-4 maxdist exact bisect; n2-leg trap; Dc>32768
row; non-text-context row; finer sel-boundary lens (9/17/25).

## Non-beds (P19 rule)

L*=40 grid, scope 42-grid, sel mapping, rep-row, R/C routing probes
above. Re-bed only on new contradicting evidence.

# ANSWER-p23mirror-1-ADD1 (CORRECTION: port already gates lazy at 40; skip prize 0)

CORRECTS ANSWER-1 §4 + WITHDRAWS N1/N2 (moot). STANDS: L*=40 decision
cutoff both sides, 0 diverges, rep-path shared, N3 + staged beds.
VERDICT: port's lazy COMPUTE gate == 40 == decision cutoff (len-based,
dist-free). The clen>=40-skip is ALREADY IMPLEMENTED (prize 0). Q1's
"port evaluates at every entry" misreads lazypre (counts gated entries
only: 31948 entries < 32620 parse-pos; ~2% skipped = long-match skips).

## 1. Entry-gate map (NEW, dgate.tsv, q2probe duel presence at p)

L\Dc: 36/38/39 = ENTRY all dists (128/2000/32768); 40/41/44 = NO ENTRY
all dists. 18/18 len-gated, 0 dist effect. Gate = pure nice-length 40.

## 2. n2-breaker hunt: 12/12 HOLD/HOLD, 12/12 no-entry (NEW, n2trap.py/n2.tsv)

L_now 40/48/64 x L_n2 8/24/48, rep-primed (recent=1500 verified) + bare:
port HOLD + noduel everywhere (n2 leg lives INSIDE lazy block, never
runs at >=40 -- proviso closed STRUCTURALLY); oracle HOLD everywhere
(no breaker observed). No FLIP1/FLIP2/OTHER in 12 cells.

## 3. Read for mirror lane

- Lazy-site mirror gap = 0 in decisions AND (port-side) in compute
  gating. Oracle compute gate unobservable black-box; simplest
  consistent model (INFERENCE, not measurement): oracle shares it.
- Redirect: remaining lazy cost = entries BELOW 40 (clen 3-39: 98% of
  lazy1). Any lazy win must come from cheaper sub-40 eval, not from
  extending the cutoff (cutoff already exact on both sides).

## NEEDS update

- N1 (corpus gate on skip) + N2 (skip timing): WITHDRAWN (variant==stock).
- N3 STANDS (Air per-class timing: sub-40 lazy cost oracle-vs-port is
  the only remaining window into oracle's lazy compute).
- Staged on ASK: sub-40 eval-shape census (which legs fire per clen);
  h/r0/n2 win-rates by clen (port q2probe; oracle inferred via N3).

BEDS: tmp/p23memo/{n2trap.py,n2.tsv,dgate.tsv,mkq2.py} (q2probe
byte-ident to port_cli asserted per run, 12/12). Gates: roundtrips
24/24, C-routing 12/12 both sides.

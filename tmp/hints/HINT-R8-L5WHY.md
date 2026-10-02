# HINT-R8-L5WHY (S23: what in E1D1D2 moves L5; mix1neutral revival pointer)

FOR: r8-mix1neutral (S23 reopen-a: L1 prize + L5-neutral layout).
BASE: lanes/lane-4 @22665c5d8 (= aa28097f8 port-identical).
BEDS: store7-count @L5/L9 + deletion gate @L5/L9 (copy rigs, gated)
+ call-graph + .o layout census (base/fork/E2) + cold-split sketch
(copy-only, byte-gated). box local, ZERO timing. raw: lanes/r8-memo
tmp/r8memo/ (div8/, layout/, *-summary.txt).

## 1. divergence: L5/L9 execute ZERO E1D1D2 sites

store7-count @L5/L9 (mixed-128k + text-256k, 4 cells):
mxq/link/hide/k5set/k5try/d3s/short/loss/viswin/elig0/g0/g1/g2/
stv/sts/stg = ALL 0/0/0/0 (vs L1: 25878/10184/3836/108/19530/
1211/0/0/5137/0/38/0/0/25883/104348/0 mixed). R2D pins hold
(32799/32708/79704/79169). mx_best never called; S4 visit/span/
gap never fire; K5/short/loss dead off-L1.
deletion gate @L5/L9: store/nb/nk/ns 16/16 IDENT vs port_cli.
VERDICT: D1 + D2-legs + K5 + mx chain = 0 dynamic executions on
L5/L9. no behavioral mechanism there. tables: div8-summary (bed 4).

## 2. call-graph: sole shared touchpoint = u37_best dispatch

fork touches 5 regions (aa28097f8->2f8255bb4, +205/-28):
mx_link_ng (NEW fn, stock mx_link bytes UNCHANGED), r0 bodies
(NEW fns, L1-leg-only callers), u37_best dispatch (+7), visit
(D1), catchup x3 (nowin + hoist + D1).
L5 reachability: visit x5 (13410/13531/13777/13956/14084) +
catchup x1 (14096) all parse-gated (!i5_on legs; stv=0 proves
dark). i5_catchup (12923/12938, L5-live) calls STOCK mx_link
(unchanged). u37_best (1 parse site, 13438) = ONLY fork-touched
fn executing on L5.
fork L5 source-dynamic delta: +1 branch/query (level==1&&!relax
check; r0 bodies dead). E2 (d395ecf6a): ZERO (L1-leg calls r0
pair directly; L5 = same rep_best_r0 + slot_best_r0 calls, same
count, level-check/order swapped). E2 still -2.0% SEP text-L5
(lane ab4) => layout QED at source level already.

## 3. layout: 100% of growth inside 53KB u37_parse

cc -O2 -std=c11 .o census (EXACT, size/nm):
__text: base 225972 / fork 227068 (+1096) / e2 227996 (+2024).
u37_parse sym: 53188 -> 54284 (+1096) -> 55212 (+2024). every
other sym/section size-identical; all helpers inline into parse.
fork = +2.1% hot-fn growth; e2 = +3.8% (E2 BIGGER than fork
despite -56/+30 lines: reorder ripple).
region attribution (dwarfdump line-table, APPROX, inline-noise
+/- low-100s B): fork hunk-zone ~1224B (r0 376 + catchup nowin/
hoist ~776 + ng/dispatch/visit ~72); e2 hunk-zone ~1204B; e2 net
+2024 => ~820B codegen OUTSIDE touched lines.
PMU reconcile (lane: text-L5 br -3.62% yet time -1.4%): fewer
executed branches + slower = icache/frontend, consistent with
+1096B hot-fn growth swamping fork's +1 br/query (~+0.6% est).

## 4. revival pointer: cold-split sketch restores parse size

sketch (COPY-ONLY: r0 bodies + ng + wrapper always_inline ->
noinline; L1-leg call sites unchanged): e2s1 parse 50704 (-2484
vs BASE), __text 225664 (-308 vs base), 3 outlined syms (rep
576B, mx 1556B, ng tail), 6/6 byte-IDENT (mixed/text x L1/L5/L9
vs port_cli). forks1: parse 51944 (-1244), __text +1180.
VERDICT: E2-shape + outline takes the L1-only bodies OUT of
parse's hot layout with bytes proven. L1 prize NOT proven here
(call overhead on L1 path; needs Air). revival cond-a now has
a sized candidate: cold-split E2.
NOT tried: cold-attribute (cheaper than noinline), section-split
(hot/cold .text), PGO (lane: PGO gives L5 +3.0 headroom on tip).

## 5. NEEDS (mix1neutral -> memo, <1h turn offered)

(a) Air 951 verdict on cold-split-shape build (memo can't time;
box timing untrusted). (b) if sketch under-delivers: PMU
icache-miss + frontend-stall split on text-L5 (which parse loop
moved). (c) file Q for: per-loop alignment map of parse L5 hot
loop (addr/align of inner loops base-vs-candidate); narrower
sketches (cold vs noinline vs section, sized + byte-gated).
beds ready: layout/ rig + div8/ rig, all gated, rerun <5min.

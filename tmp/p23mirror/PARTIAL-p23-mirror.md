# PARTIAL-p23-mirror (01:33 EDT; Air FULL-gate job23b running; V5b in port/)

lane: p23-mirror | base lanes/lane-4 @33bc3daf (tip verified, drift 0)
branch: lanes/p23-mirror | worktree: tmp/wt-p23-mirror | port/ UNTOUCHED (V5
copies in scratch only until smoke signals)

## Headline: strategy-class ANSWERED + ship candidate V5
1. Lazy strategy: SAME both sides (cutoff 39|40 EXACT, 199 own + 56 memo
   traps, 0 splits; oracle compute-gate inferred same). Lazy-site mirror
   gap = 0. (Memo ANSWER-p23mirror-1 + ADD1 consumed; N1/N2 withdrawn moot,
   N3 CLOSED by job23a below.)
2. Air cliff (job23a, gated n=35, TRANSFER-IDENT, oracle-gate PASS):
   NO 39|40 cliff either side (port 3398->3277us, orc 332->320us; per-take
   port 509->502ns, orc 50->49ns). Duel ~7ns/take (~1.4%) — duels NOT whale.
3. THE WHALE = length slope: port 10.7ns/B-take vs oracle 0.93ns/B (11.5x).
   Model: port ~82ns fixed + 28ns duel + 10.7ns/B; oracle ~12ns + ~0 + 0.93.
   Slope on text = ~2.7ms = 52% of the 5.24ms gap. O-COUNT: extends cover
   only ~1-3ns/B => span-store bodies dominate the slope.
4. Span ladder (local, e09): no-span DIV everywhere (stores ARE read);
   nos3/nos2 IDENT on dense but DIV text/mixed; nos1 DIV everywhere
   (h1-mirror span stores carry tiling chains); window W=512 IDENT 5/5
   but prize ~0 (spans <512 mostly) => KILLED as ship.
5. V5 UNCONDITIONAL-SPAN (drop skip rules kd/f3/ns/tc + legAB/end1/U9/r1-4/
   p0 + f3skip redirects; V5a keeps cur-read+w9, V5b drops them too):
   IDENT 10/10 sniff (7 e09 + text e00/e01/e05). W9-on caveat noted
   (bedding tool, falsified wave-W; default-0 unaffected).
   Ungated timing too noisy (box loaded) — Air decides magnitude.

## In flight
- Air job23b (pid 81080, submitted 01:32, box quiet 1.71): FULL battery
  base vs V5b (8 shards/side -P8) + holdout + fresh + units x2x2 + SINGLE
  n=70 text-256k L9 + n=70 dense-60 + n=70 full-matrix 0-slower sweep.
- Mailbox 2/2 CLOSED (A1+ADD1, A2); HINT-P23-STRATSHARE consumed (D-SCOPE
  frontier shared 42/42; sel=len-class; verdict aligns: hunt per-query
  work, not decisions). N1/N2 withdrawn (ADD1); N3 CLOSED by job23a.

## Closed since last PARTIAL
- Smoke battery: base 4928 cells 0 fail / V5b 4928 cells 0 fail, NEW=0.
- V5b applied to port/ (+28/-168, 1 file): 0 warnings, units RC=0 both
  modes (local), port_cli == validated v5b copy bytes.

## Next
- Pull job23b (~02:15-02:45) => SHIP (NEW=0 + target SEP faster + 0 slower)
  or KILL/narrow (examine NEW cells; keep firing rule) or fallback q5probe.
- N3 numbers for memo (job23a medians, n=35, MiB/s higher=faster):
  dense-20 port 65.0/orc 625; dense-39 73.6/753; dense-40 76.3/781;
  dense-60 79.5/843; text 39.7/227.7 (SEPARATED all; load1 1.48, pin t0l0).

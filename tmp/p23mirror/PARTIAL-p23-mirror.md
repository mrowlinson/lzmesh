# PARTIAL-p23-mirror (02:25 EDT; DONE: stack SHIPPED +31.8%, finalizing)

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

## SHIPPED: V5b (job23b GREEN)
- FULL NEW=0 FIXED=2 (91->90 + holdout 3=3 + fresh 9->8), units 4/4 rc=0.
- Target text L9 enc +21.8% SEPARATED (34.78->42.35 MiB/s, -1.29ms = 25%
  of gap); dense-60 1.40x SEP; matrix 2 SEP-faster + 22 OVERLAP, 0 slower.
- Committed 2153488c (port/ + lane file + raw TSVs).

## In flight
- Air job23c (submitted 02:00): FULL + units + n=70 x3 for V5b+V5c+V5d
  stack (port/ a381cb6a, +25/-109 on V5b, 0 warnings, local units RC=0,
  sniff IDENT 9/9 vs base). ETA ~02:30.
- Mailbox 2/2 CLOSED (A1+ADD1, A2); HINT-P23-STRATSHARE consumed. N1/N2
  withdrawn (ADD1); N3 CLOSED by job23a. answers/ re-checked 01:55.

## Closed since last PARTIAL
- Smoke battery: base 4928 cells 0 fail / V5b 4928 cells 0 fail, NEW=0.
- V5b applied to port/ (+28/-168, 1 file): 0 warnings, units RC=0 both
  modes (local), port_cli == validated v5b copy bytes.

## Stacked (sniff-clean, gate after V5b greens)
- V5c flood3 unconditional (keep pinned pos0 guard): IDENT 9/9.
- V5d direct3 unconditional: IDENT 9/9. (All kd/f3/ns/tc fire 0 on
  text/mixed/d20/d60 all paths; r==1..4 = env-only, default r==5.)
- i4_tier is a read-only mirror of slot_best (2nd cascade site).
- W-ladder KILLED blunt leg-drop: no-h1/h2/h3 ALL DIV text/mixed
  (h1 +7kB!); dense mostly IDENT (h3 unread on dense). M2 parked for P24.

## Next
- Pull job23b (~02:20) => SHIP (NEW=0 + target SEP faster + 0 slower)
  or KILL/narrow (examine NEW cells; keep firing rule) or fallback q5probe.
- If V5b SHIPS: stack V5c+V5d => job23c (FULL + n=70) same lane.
- N3 numbers for memo (job23a medians, n=35, MiB/s higher=faster):
  dense-20 port 65.0/orc 625; dense-39 73.6/753; dense-40 76.3/781;
  dense-60 79.5/843; text 39.7/227.7 (SEPARATED all; load1 1.48, pin t0l0).

## DONE 02:25
- job23c GREEN: stack FULL NEW=0 FIXED=2 (same cells), units 4/4,
  target +31.8% SEP (-1.75ms = 33% of gap), matrix 0 slower, dense-60 1.58x.
- Lane file final (headline + §8). Claim removed at end. Remote p23a/b/c cleaned.

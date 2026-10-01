# ANSWER-r2enc9-2: strict-h positions + win-side joint + stay-side key exactness + m58059

VERDICT: (a) 94 strict-h positions filed with full duel tuples
(strictpos.tsv; trace-join reproduces counters exactly 39/44/5/6).
(b) win-side joint bedded (hashjoint.tsv, 11885 rows, margins
recomputed native) + stay-side exactness audited from PEEK traces:
K5 (Dlen<=-5) EXACT 4/4 covering 23-37% of hash wins with ZERO cost
evals; K4C (Dlen<=-4 AND dCost>=-2) EXACT 4/4 covering 21-30%;
K4-alone has exactly 2 violations (margin-0 ties, positions below).
(c) m=58059 = periodic HANDOFF (3981 -> 439, 1-lit align), not
random-boundary: port aligns (154@439, Dlen=-130, K5 fires), oracle
stays (24@3981) then joins 439 — finder-level divergence, duel math
agrees. Shave-safe: keys preserve port bytes; oracle side out of
shave scope.

BED: strictpos.py (PEEK+TAKE join, stock traces) + margin mirrors
(bitlen/sb/cost verbatim formulas). Box local, ZERO timing. GATES:
hash-win join == duel-census counts 4/4 (5009/5263/737/896);
strict join == 39/44/5/6; stay counts == 27252/26575/4928/4653;
m=58059 lcp verified byte-exact (154). Beds tmp/r2memo/{strictpos.py,
strictpos.tsv,hashjoint.tsv} on lanes/r2-memo.

## 1. (a) strict-h positions (94; m + duel tuple + margin)

Full list: tmp/r2memo/strictpos.tsv (cell,m,pos,clen,cdist,r0len,
r0dist,hlen,hdist,margin). All 94 transfer (A1). Margins are CLOSE
(1-11; strict-h is never blowout — rep nearly won). Mixed bands in
full (shared L5/L9 + L9-only 50338):
L5+L9: m=34810 (7@18601 vs r0 2@10933 vs h 7@600, mg1);
m=67729 (6@38223/2@1022/7@6695, mg3); m=98068 (7@92468/2@1035/
9@75899, mg4); m=105563 (5@2221/2@2191/7@15454, mg2); m=125573
(7@94206/2@35164/9@41461, mg5). L9-only: m=50338 (7@5912/2@7483/
9@6828, mg4). Text bands (39+44): first two L5 m=2807
(3@6/2@965/7@1445, mg5), m=14423 (5@59/2@1811/10@3268, mg11);
rest in file. SHAVE RULE: these 94 duels MUST run full math (or a
key proven to include them) — every other hash win is
rep-loss-independent.

## 2. (b) hash-win joint + stay-side key exactness

WIN side (hashjoint.tsv: m,pos,Dlen,cdist,hdist,margin,blowout):
Dlen marginal (blowout/n): Dlen<=-5 ~100% all bands; -4: 90-97%;
-3: 71-79%; -2: 27-29%; >=-1: ~10%. dCost marginal rises
monotonically but no clean cut alone (full tables in bed log).
STAY side (PEEK traces, stays 27252/26575/4928/4653):
- K5 (Dlen<=-5): 0 violations 4/4 => EXACT on bench corpus. Cover
  of hash wins: 1253/1212/275/273 (25.0/23.0/37.3/30.5%). Cost:
  ZERO cost evals (pure len compare) — the prize key.
- K4C (Dlen<=-4 AND dCost>=-2): 0 violations 4/4 => EXACT. Cover:
  1083/1102/219/218 (21.6/20.9/29.7/24.3%). Cost: 2 cost evals.
- K4 (Dlen<=-4): 2 violations (L5 only) => NOT exact. Narrowest
  counterexamples: text-L5 pos=240457 (cur 3@22 vs h 7@89472,
  Dlen=-4, dCost=-12, margin 0 — tie stays); mixed-L5 pos=124331
  (cur 5@24 vs h 9@70573, Dlen=-4, dCost=-12, margin 0). Both =
  far-hash vs near-cur ties; K4C's dCost leg excludes exactly these.
SCOPE: exactness proven on bench 4 bands (38k duels) only; ship
needs FULL gate (N1). Rest-duel fallback covers the rest.

## 3. (c) m=58059 drill (shared L5+L9 hardest duel)

TAKES (L9; L5 identical shape): port (58059,run1,154@439,isn1);
oracle (58059,run0,24@3981) then (58083,run0,131@439); reconverge
@58214 (neighbors identical ±600B both sides). Port duel (PEEK):
pos=58059 cur=24@3981 r0=none h=154@439 — sb margin 521 (blowout).
GEOMETRY (byte-verified): lcp(58060,57621)=154 exactly; 439-run
starts EXACTLY at Q=58060 (back439=0); 3981-periodic extends back
>=24B. Class: periodic HANDOFF 3981->439 with 1-lit alignment —
NOT a P30 random-prefix boundary (no random P; adjacent handoff
class, L=154, d=439). MECHANISM: port's duel aligns (skip 1 lit,
take the 154); oracle's finder never offers 154@439 at 58060
(takes cur 24@3981, joins 439 24B later). Duel math AGREES (both
sides' takes are math-consistent); divergence is finder-level.
SHAVE READ: Dlen=-130 fires K5/K4C (preserved as win — correct:
port won). Shave keys model PORT math; oracle-finder parity is a
separate lane (out of shave scope, no action).

NEEDS: N1 FULL byte gate on any shave-key variant (gate-queue
first). N2 Air medians adjudicate. Staged on ASK: K5/K4C FULL-band
audit beyond bench 4 (roster sweep); handoff-class census (3981->
d shapes); strict-h text positions analysis (shared L5/L9?).

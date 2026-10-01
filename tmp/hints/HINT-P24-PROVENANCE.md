# HINT-P24-PROVENANCE (hit-provenance census + store-discipline tells + LWW 40/40)

CONSUMES: P20-P23 priors + dirty LAZY/SEARCH (never re-derived) + P23 NEXT
(fixed-cost gap 82->12ns/take; slope 11.5x is the whale). TARGET: text-256k
L9 enc. Box local, ZERO timing; all numbers = counts/joins (load-robust).
BEDS: tmp/p24memo/{mkprov.py,prov.py,lwwbed.py} on lanes/p24-memo.

## 0. Gates (closed books, every number reconciles)

p24probe (writer-class tags x16, per-slot S/R log, win log, duel census,
DUMP take-join; port/ untouched, copies only) == port_cli bytes 5/5 IDENT
(text/mixed/zeros x e09/e05 arms). Cross-checks EXACT vs priors: h1/h2/h3
wins 48807/11869/2907 (P21 ocount); direct calls 64472x3 slot-writes
(q4probe 64475 - 3 tail); lazypre/peek/n2lit/drainpm/takem slot triples
match q4 counts; span 229509x3 (V5 unconditional, no M3 skip); flood
262135x3. Duel->take accounting closes to the unit (text-e09): lazy 31948
= r0w 96 + hw 5263 + n2w 14 + curwin 26575; takes 32083 = cur 26575 +
peek 5263 (= hw, challenger-no-reprobe 5263/5263) + rep 113 (= 96+14+3)
+ noslot-slot 132 (J4-backtrack class suspected, 0.4%, staged).
Join self-checks: log S/R == counter sums all 5 arms; live+dead == stores.

## 1. Stores by class (text-e09: 1668348 slot-writes, 52/take)

D_POS0 3 | D_LAZYPRE 95844 | D_N2LIT 42 | D_PEEK 95520 | D_SKIP 1602 |
D_TAKEM 3 | D_DRAINPM 402 | SPAN 688527 | FLOOD 786405. (Small-table 556116
+ big 1112232.) zeros: 0 (owned path). mixed-e09 adds SKIPBACK 1670 +
WIN2 830. e05 (no flood): G6DIR 98862 + G6SPAN 687108 + G6PM 465.

## 2. Takes by provenance (who feeds takes; rep sel=0 excluded)

text-e09 (31970 slot-takes): FLOOD 24502 (76.6%) | SPAN 5419 (17.0%) |
LAZYPRE 1878 (5.9%) | PEEK 17 | SKIP 12 | DRAINPM 8 | POS0 2.
Writes per take-served: PEEK 5618x | SPAN 127x | LAZYPRE 51x | FLOOD 32x.
mixed-e09: FLOOD 5218/5732 = 91.0%; SPAN 299; rest ~0. e05: G6SPAN 72.9%,
G6DIR 26.5% (direct matters 4x more without flood overwrite pressure).

## 3. EXACT liveness (per-store: read before overwrite? text-e09)

FLOOD 49225/737180 = 6.3% live | SPAN 12367/676160 = 1.8% |
LAZYPRE 2938/92906 = 3.1% | PEEK 19/95501 = 0.02% | SKIP 1.3% |
DRAINPM 3.2% | TAKEM 0/3 | N2LIT 2.4%. Overall 64586/1668348 = 3.9% live:
96.1% of slot-writes die unread. Structural: ZERO repeat-reads on text
(every read examines a fresh value; mixed arms 17-52 repeats) --
streaming stores overwrite every slot before any second read. Miss-reads
included (leg-read hooks; i4_tier re-reads provably subset, unhooked).
e05 leaner: G6DIR 14.2% / G6SPAN 8.1% live (less coverage overlap).

## 4. Discriminators (for diet rules)

- Span take-offset FLAT on text (off0 1.7%, off1 2.6%, off2-3 1.8%,
  off4-7 1.8%, off8-15 1.1%, off16+ 2.8%): offset does NOT discriminate.
  Kills "store span head only" (all offsets equally ~2%).
- Mixed long-take interiors deader: SPAN off16+ 39/207642 = 0.02% vs
  off1 1.0%. Candidate "skip span@off>=16": saves 26% of MIXED stores,
  ~0% of text (180 stores). Mixed-only; FULL gate decides.
- mixed-e09 WIN2 0/830 live, SKIPBACK 1/1669: gap-window paths fully dead
  on mixed (text: never run). Candidate with pins check.
- PEEK 19 live/95520: standby for pin-cell provenance (which FULL cells
  read peek stores? p24probe sweeps FULL on ASK -- counts-only, no Air).
- sfail h3 = 215 (strict-fail miss, no fallthrough); h1/h2 sfail 0. w9 0.

## 5. LWW order-swap (oracle vs port, e09, black-box both)

20 pairs x 2 arms, text carrier: arm A (LONG-old/SHORT-new) both sides
take short-NEW 20/20 (len8@d1500); arm B (control) both take long-NEW
20/20 (len20@d1500). 40/40 agree, 0 INVALID at close (2 k-retries).
VERDICT: oracle shares last-writer-wins EXACTLY -- the diet safety
invariant holds cross-side. Downstream-visibility discipline
discriminators remain VOID (backfill equalizes, cf. B-SHADOW40): the
1x/pos-vs-6x/pos volume gap is timing-only (N3' to fix lane).

## 6. VERDICT for p24fixed (ranked diet prizes, text-e09)

1. PEEK: 95.5K writes / 17 takes -- steepest ratio; needs pin-cell
   provenance before touching (T4 mechanism load-bearing somewhere).
2. SPAN: 688K writes / 5439 takes, 98.2% dead, offset-flat -- prize is
   coverage discipline (oracle backfills 1x/pos), not offset rules.
3. LAZYPRE: 95.8K / 1880 takes, 96.9% dead.
4. FLOOD: biggest volume but most load-bearing per write (32x) and feeds
   76.6% of takes -- trim LAST; per-pos/single-coverage reframe only.
5. Duel staging: prize ~0 (see HINT-P24-SHORTCUT). Fixed-cost gap lives in
   store volume (52 writes/take, 96% dead) + finder volume (P22 9x uops).

## NEEDS (owed back by p24fixed, Air + gate holder)

- N1: FULL byte gate on any diet variant (byte-identity decides; pins in
  q4 verdict may kill PEEK/SPAN trims -- gate is the adjudicator).
- N2: Air timing of gated diet variants + N3' sub-40 per-class timing
  (only window into oracle eval cost; memo holds no Air slot).
- N3: text-256k anchor per session (memo arithmetic references filed
  medians only).
Staged on ASK: FULL-corpus p24probe provenance sweep (pin-cell liveness);
J4-backtrack join for the 132 noslot takes; peek-live 19-case drill.

## Non-beds (P19 rule)

Stores/hits/reads/live by class (5 arms), takes-by-class (sel-split),
span-offset buckets, duel census, LWW 40-grid, shortcut 10-arm (companion
HINT). Re-bed only on new contradicting evidence.

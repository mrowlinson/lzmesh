# ANSWER-p22fix-2 (L9 store-path census CLOSED; all skip-gates dead on text)

Q: L9 store-path diet sizing on text-256k e09. VERDICT: direct calls
64475 == i5d EXACT; EVERY store-skip gate fires 0 (direct kd/f3/ns/tc,
span rule+gates, flood gates); span is pure overwrite (229509/229509);
h1-mirror is 100% exclusive-load-bearing (48807/48807 h1 hits read
mirror-written slots, h2=0). Store volume ≈ 1.6M writes (1.05M big +
0.56M small) vs 32620 best-queries. Diet prize is real but every
existing gate is already dead -- savings must come from FEWER STORES,
not cheaper gates.

BEDS: tmp/p22memo/{mkq4.py,aq4.py,q4-text.sum} (q4probe: site-braced
direct calls + span/flood/skipback counters + per-big-slot writer tags
1=h1/2=h2, reset at table memset). Gates: q4probe==port_cli enc+dec 4/4
OK, out 79169; h1pass==q1pos-legs1 48807 EXACT; tag none==0 EXACT (all
big writers covered: direct/span/flood/skipback/win2/g6-fast).

## 1. Direct-store call-site split (counts; site braced at call)

pos0init=1 | lazypre=31948 (=lazy1 EXACT: every lazy entry pre-stores)
| n2lit=14 (=n2win EXACT: +2leg store runs only inside j3-win arm)
| peek=31840 (f3_pp=pos+1; 108/31948 declined by peekrep/pos gate)
| skipwalk=537 | takemA=1 | takemB=0 | drain-pm=134 (T4 queue)
TOTAL=64475 == i5d 64475 (P21) EXACT -- i5d counts direct calls.
h3 arm: eval 64474 (1 tail falloff), overwrite 64474, redirect 0,
other-skip 0. h2 stores 64472, h1-mirror stores 64470 (tail falloffs).

## 2. Span-store: calls 32083 (=takes EXACT) | per-pos bodies 229509
(≈ take-skipped 229524, Δ15) | run-continues 0.
h3: eval 229509, STORE 229509, rule-skip 0, kd/f3/ns/tc 0/0/0/0,
f3rec 0. h2: eval 229509, store 229508, skip 1 (M3 arm, lone).
h1: 229508. end1: eval 32083 (1/span call), skip 0 (rl>=4 never).
legA=0 (arm removed, UPINS), legB=0 (joint never fires on text;
legBtm/legBot split N/A -- counters live, 0/0). VERDICT: span skip
machinery 100% dead weight ON TEXT (pins keep it load-bearing
elsewhere -- do not delete, diet must be text-invisible).

## 3. Direct-path skip fires: kdskip=0 f3skip=0 nsskip=0 tcskip=0
(all dead ✓ expect-tc/ns-0 confirmed, kd/f3 also 0). f3skip-record
(redirect writes)=0; h3-overwrite vs f3-redirect = 64474 vs 0.

## 4. h1-mirror exclusivity: h1pass=48807 (h1=48807 h2=0 none=0),
h1win=48807 (h1=48807 h2=0 none=0). Mirror-dead-weight hypothesis
FALSIFIED: 100% of h1-leg hits read mirror-written slots, ZERO read
h2-written slots. (Bonus: h1win==h1pass -- leg-1 strict-fail never
fires on text: extend/loss_ok pass 48807/48807 after heq-pass.)

## 5. Flood-leg (skip-walk): REACHABLE, counted.
flood h3: eval 262135, store 262135, zero-guard 0, kd/f3/ns/tc 0/0/0/0.
flood h2: eval 262135, store 262135. flood h1: 262135. (≈ full input
262144; cumulative over 537 skip-walks.) skipback: eval 0 (step>1 never
on text). win2: 0 (no m-ins>256 gaps). g6/g6b: 0/0 (non-L9 paths cold).

## Diet read (counts-only; fix prices)

Per-best-query store rates (÷32620): direct 1.98, span bodies 7.04,
flood 8.04 → ~17 pos-visits/query carrying ~1.6M slot writes. Cheapest
structural targets by volume: flood h3+h2+h1 (786K, unconditional) >
span h3+h2+h1 (688K, all-store-on-text) > direct (194K). Any diet must
hold bytes on text where all gates are dead -- i.e. prove stores
UNREAD (mirror-exclusivity shows h1 reads ARE live: 48807).

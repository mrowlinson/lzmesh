# ANSWER-p22fix-1 (n2-gate joint margins CLOSED; sound gate EXISTS, prize ~4%)

Q: sound skip-gate for L9 +2 (n2) rep0 leg. VERDICT: gate `skip iff hh==0
OR r0h==1` is 0-error on BOTH arms (607+460/26589 = 4.0% text,
606+403/26466 = 3.8% hold, incl fragile m-arm); MAXm|n2win = 0 STABLE,
MINm = -42 STABLE; r0have rows carry ZERO n2wins both arms. Prize is ~4%
of the cheapest leg (1 rep-candidate + integer duel, no table loads) --
memo recommends NOT building (complexity >> prize). All rules below are
EMPIRICAL (2 arms); full-corpus validation required before any ship.

BEDS: tmp/p22memo/{aq1.py,mg-text.duel.tsv,q1-hold.duel.tsv,hold-text.bin}
(gen_text 262144 seed 12; bench seed is 11). Gates: q2probe==port_cli
enc+dec hold OK, out hold=79103; sbduel reconstructs h-rows 31526/31526
text + hold 0-mismatch (live rule = sbduel, cause-4; score-duel dead).

ARMS: text n=31948 (n2eval 26589, n2win 14) | hold n=31818 (n2eval 26466,
n2win 23). n2e ⟺ chal-lost EXACT both (win in {0,3}).

## 1. sb-loss-margin m over hhave&lost (hh==1, win in {0,3})

text hhave&lost=26277 (n2win 14 / n2lost 26263):
m|n2lost bins-4: [-44..-41]:1 [-40..-37]:1 [-36..-33]:3 [-32..-29]:4
[-28..-25]:17 [-24..-21]:31 [-20..-17]:51 [-16..-13]:118 [-12..-9]:1911
[-8..-5]:18498 [-4..-1]:4824 [0..3]:804
m|n2win exact: [-11,-8,-8,-6,-4,-3,-3,-3,-2,-2,-2,-1,0,0]
hold hhave&lost=26133 (n2win 23 / n2lost 26110):
m|n2lost bins-4: [-44..-41]:1 [-40..-37]:2 [-36..-33]:4 [-32..-29]:14
[-28..-25]:16 [-24..-21]:24 [-20..-17]:38 [-16..-13]:108 [-12..-9]:1858
[-8..-5]:18556 [-4..-1]:4745 [0..3]:744
m|n2win exact: [-10,-10,-8(x7),-7(x3),-6,-5,-5,-4,-4,-3(x3),-2,-1,0]
(m<=0 for ALL lost rows is tautological: m>0 ⟺ h-win by construction.)

## 2. Thresholds: MAXm|n2win = 0 (text) = 0 (hold) STABLE; MINm|all = -42
both; MAXm|all = 0 both. min|n2win = -11 text / -10 hold (1-step drift).

## 3. hh==0 & n2eval: text 312, hold 333; n2win among = 0 BOTH.

## 4. r0have & +1-lost (r0h==1, win in {0,2,3}), m4 = l2cost(cd)-4*(cl-r0l)-4

text 339 = n2win 0 / n2lost 295 / hwon 44. hold 315 = 0 / 273 / 42.
m4|n2lost text: [-32..-29]:2 [-28..-25]:11 [-24..-21]:19 [-20..-17]:16
[-16..-13]:41 [-12..-9]:52 [-8..-5]:84 [-4..-1]:56 [0..3]:14
m4|n2lost hold: [-36..-33]:1 [-32..-29]:2 [-28..-25]:7 [-24..-21]:18
[-20..-17]:26 [-16..-13]:32 [-12..-9]:41 [-8..-5]:82 [-4..-1]:52 [0..3]:12
m4|n2win: EMPTY both (MAXm4 undefined). m4|hwon text: [-28..-25]:1
[-16..-13]:1 [-12..-9]:8 [-8..-5]:13 [-4..-1]:13 [0..3]:8; hold:
[-16..-13]:1 [-12..-9]:5 [-8..-5]:16 [-4..-1]:16 [0..3]:4.
ALL n2wins (14/23) sit in r0h==0 rows (m4-rule never even evaluated
there); ALL n2wins sit in hh==1 rows. NOTE m4>0 rows exist among lost
([0..3]:14/12): m4-win is gated behind force-first ordering + r0-win
needs the full r0 duel, so m4>0 alone does not imply r0-win.

## Sound gate (empirical, 0-error both arms)

skip-n2 iff (hh==0) OR (r0h==1): text 607/26589 (2.28%), hold 606/26466
(2.29%), errors 0/0. + m-arm (m < -11, hh==1&r0h==0 rows): +460 text /
+403 hold, errors 0/0. COMBINED: 1067/26589 = 4.01% text,
1009/26466 = 3.81% hold, 0 errors. m-arm margin is 1 step (min -11/-10)
-- FRAGILE, re-validate per corpus if taken. hh0/r0h arms have no
construction proof (n2 = rep@pos+2, independent of +1 legs by code
reading) -- treat as fitted, validate corpus-wide.

## Prize sizing (why NOT to build)

n2-leg = rep_best nrep=1 (1 recent candidate, first-byte-miss dominated)
+ j3 integer duel. No table loads, no extends on miss path. 4% of it is
~1060 skipped rep-evals ≈ noise against 91157 rep + 64434 slot queries.
If fix wants the 2.3% anyway, take the (hh0|r0h) core WITHOUT the m-arm
(no margin compute, no fragility).

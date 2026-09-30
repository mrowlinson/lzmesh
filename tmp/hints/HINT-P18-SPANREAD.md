# HINT-P18-SPANREAD (p18-memo headline: LAZYIDX S1 arms never ran; run them FIRST)

BUILDS ON: port/README ## Performance @26dd545a (1 cell: text enc L9
Apple +7.0% SEP) + HINT-P17-L9TAX/LAZYIDX (theses open, beds unrun) +
LANE-P17-FINDER2 (flood-delete KILLED div=360, SVSKIP KILLED -17.6%,
duel CLOSED) + PARTIAL-p17-close (e09tx profile) + PARTIAL-p18-finder/
pack (both ACTIVE 17:05Z, no overlap: finder=re-profile+ceilings,
pack=pack-side remainder). Refs enc.c @26dd545a (md5 bd69720e,
this worktree, first-hand). Wall: own bench + own source. No Air, no port/.

## S0. WAVE MATH (numbers first)

Need port 38.57 -> Apple 41.28 MiB/s = +7.03% tput = -6.57% port time.
In ms (0.25 MiB): 6.48 -> 6.06, delta 0.43ms. L9-only ~= 3.2ms (~50%
per L9TAX S0) ~= 7.5x the delta. P17 closed ~51% (+14.4 -> +7.0);
remainder needs ONE green whale, not a stack.
P17-close profile (e09tx, first-hand Air): parse 31.3 / catchup 25.3 /
slot 10.4 / split 7.4 / memset 4.8 / u27 3.8 / i5dir 3.5 / probe 2.5
(MEMO halved) / acc 2.4. Catchup 25.3% is L9-ONLY span sweep
(:12402-12409 -> :12113-12283). LAZYIDX S1 ceiling ~15-19 ~= 2.5x need.
P17 never bedded SPANREAD (finder died 12:08Z; finder2 did flood-only).
This bed is THE P18 headline: biggest unbedded whale, one build, no slot.

## S1. B-SPANREAD2 (ONE bed build, counters only, bed==base IDENT gate)

Mark every span store (:12113-12283) per class (h3 :12121-12219 /
h2 :12220-12270 / h1-mirror :12271-12277 / skip-class per rss limb);
per query (:12916 cur, :13021 n1) record which class served the win
(h1win/h1strictmiss/h2../h3../miss trajectories). Live fraction per
class over bench-2 + FULL (counters only => FULL IDENT cheap).
RIDES (same build, same inputs, zero extra runs):
- H1CENSUS (LAZYIDX S1, subsumed): h1win + h1-strictmiss (:11215-11216
  winner-fail=miss; h1 leg :11206-11221) rates text+FULL.
- B-L9DELTA (L9TAX S2, still unrun): L5-vs-L9 counters same input:
  span/flood/direct/T4/query-fanout timer+count split. Names top-2
  L9-only blocks with counts (GREEN bar).
- QFAN (rides L9DELTA): cur/n1 query counts L5-vs-L9.
- T4CENSUS: append (:13494) depth histogram + drain (:13002/:13207/
  :13445) occupancy (n==0 rate) + queued-vs-immediate split.
- Step histogram (mean step text-L9; expect ~1 => query EVERY pos).
VERDICTS OWED: (1) span live fraction per class; (2) L9-only timer
split; (3) fanout delta; (4) T4 empty rate; (5) h1 trajectory.
Local OK + Air confirm (bed builds need no slot; run alongside
B-FLOODTAKE build). OWNER: finder (their "lazy-eager remainder").

## S2. VERDICT READING GUIDE (close-or-route each arm, no armchair)

- SPAN live <10% => selective-span (store live classes only) or
  single-pass span+flood. Ceiling ~15-19. THE wave, ships alone.
- SPAN live-high (reads spread, no pattern) => CLOSE eager-elision
  (cite numbers); wave falls to FLOODTAKE + stack (S4).
- H1: h1win+h1strictmiss ~= 0 FULL-WIDE => h1-leg elision bet (h1
  mirror :12271-12277 + flood h1 :12340-12348 + direct h1); else
  YELLOW (file veto-equivalent, DON'T chase; cell-conditional h1
  needs per-class byte-proof, encoder can't see corpus).
- QFAN delta ~= 0 => fanout NEVER the tax; kill S-trim ideas
  permanently. If large => challenger-alive rate is the lever
  (peek-gate byte-proof; hard; file, don't chase pre-S1).
- T4 empty >=99% + Q-op share material => S-T4INLINE bet (S3).
  Else CLOSE T4 (cite share).

## S3. S-T4INLINE SKETCH (gated on T4CENSUS; NO ceiling claimed)

Drain (:12572-12591) sets/clears flags + loops q->n (usually 0) at 3
call sites; append (:12558-12571) grows+copies a 64B struct per take.
ANSWER-2 census: appends at depth0 31952/32083, peek-drain every lazy
run 31948/31948 => queue ~always empty. IF census confirms >=99%
empty AND share material: depth0-inline path (skip flag churn + call
when q->n==0 AND <bedded predicate>). Branch ~always-taken =>
SVSKIP-safe (see FLOODTAKE S3). Byte-proof = drain-noop equivalence
when q empty (bedded). DO NOT implement before T4CENSUS numbers.

## S4. STACK (cite + route, no new bed here)

Close parks: chain whale 4.2% (finder width: flood/span/query/T4Q/
gap/ntok per close handoff) + split2 ~2-3% (pack: SPLITSKIP
follow-up, their plan). Stack ~= 6-7% IF both green ~= need; but
each needs own bed+gate+slot. Spanread-green or floodtake-green
alone wins; stack is fallback, not plan A.

## CONSUMED

README n70 table (ratios recomputed S0) + HINT-P17-L9TAX/LAZYIDX +
HINT-P16-SPAN/FLOOD/TRIAGE + ANSWER-p17-finder-1/2 + LANE-P17-FINDER2
+ PARTIAL-p17-close/finder2/pack/finish + PARTIAL-p18-finder/pack +
enc.c first-hand (span :12113-12283, flood :12289-12351, catchup
:12379-12429, T4 :12443-12453/:12558-12591, cascade :11188-11319,
queries :12916/:13021, drains :13002/:13207/:13445, append :13494,
shipped win256 :12391-12411, S-ESC :15878, SPLITSKIP
:15761/:16222/:17702/:17785, SBSTASH :16681/:16781/:16955/:17361).
Mailbox: ZERO open p18 Qs at poll 17:08Z (siblings filed 0;
watcher owns sidecars). 0 Q filed (no give-up: bets filed, not blocked).

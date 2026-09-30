# HINT-P19-LASTCELL (p19-memo 1st pass: structural bets vs text enc L9 +5.0% SEP)

BUILDS ON: port/README ## Performance @332615fa (1 cell: text enc L9
Apple +5.0% SEP) + LANE-P18-PARENT (spanhoist SHIP, esclazy HOLD,
gap +7.0->+5.0) + HINT-P18-REDBRANCH S0-S4 (lanes/p18-memo, RED
stack 7.2 vs need 6.57) + P18 finder/merge/pack LANEs (beds+slots)
+ HINT-P17-L9TAX/LAZYIDX (tax thesis, QFAN close). Refs enc.c
@332615fa first-hand (direct :12025-12072, 8 call sites :12611/
:12911/:13034/:13141/:13171/:13249/:13493/:13561). Wall: own
source + own beds. No Air, no port/.

## S0. WAVE MATH (numbers first, re-measured at +5.0%)

Port 39.75 vs Apple 41.74 MiB/s => gap +5.006% tput => need
-4.77% port time (was -6.57% at +7.0%). Ms (0.25 MiB): 6.289 ->
5.989, delta 0.300ms. L9-only ~= 3.2ms (~50% per L9TAX S0, P18
parse-self 32.2 + catchup 27.5 shares) ~= 10x the delta. P18
closed 28.6% (+7.0->+5.0); spanhoist A/B +1.3 SEP. Remainder
needs ONE green whale at ~4.0 or TWO banked halves. No missed
whale allowed: all P18 closes <=0.4%.

## S1. STACK AUDIT (REDBRANCH 7.2 restated vs need 4.77)

| shape | ceil | owner | status P19 |
| direct-delete (S2) | 3.5-4.0 | red | HEADLINE: 84% of need alone |
| SPANLEG h3/h2 (S3) | ? | red | bed w/ S2, same tree |
| SPANCOST census (S3) | 0 (routes) | red | rides S2 build free |
| toks0-lazy | 0.5-0.9 | pack? | UNOWNED -> parent must route |
| split2 | 2-3 | pack? | PARKed (O(ntok) precheck owed) |
| S-ESCLAZY retry | 0.4-0.6 | - | HELD (L5 -1.3 interaction) |
| span-micro remainder | ? | red | RE-AUDIT (spanhoist shipped part) |

Green paths: direct(4.0)+toks0(0.7)=4.7 ~= need (razor, no
slack); direct+spanleg?; direct+split2 overflows. DIRECTFULL is
the wave; rest is margin. CAVEAT: ceilings are PRE-SPANHOIST
estimates (i5dir 3.5/4.0/4.6 across P17close/P18finder/P18pack
profiles). Spanhoist moved parse-self/catchup shares => fresh
profile owed FIRST (red lane, their territory) before stack
arithmetic binds. Do not quote 7.2 as current.

## S2. B-DIRECTFULL FOLLOW-UPS (headline; red-owned, memo predicts)

Bed spec stands (REDBRANCH S1, line-shifted @332615fa: h3 small
:12055 kd/f3/ns/tc-gated + f3skip side :12058 + h2 big uncond
:12064 + h1 big h1-gated :12070; w9_prev_record :12054; 8 call
sites all L9 parse, zero L5 callers => L9-ONLY by construction,
L5 cells cannot regress). Bar: FULL+hold+fresh IDENT => SHIP
(3.5-4.0); DIVS => take-bar machine (TAKE-LIVE=0 + 100% K1-K5,
same rig/math as flood — kills are query-side, store-agnostic).
PREDICTIONS (falsifiable, bet, don't armchair):
- P1: h1-big store :12070 is LOAD-BEARING (h1win 75.8% text,
  veto 0: h1 reads everywhere). If full-delete DIVS, divs trace
  to h1 leg first. Leg-split bed then ships h3+h2 partial (~2/3
  of 3.5-4.0 ~= 2.5 — still bank; partial + toks0 + spanleg can
  close 4.77).
- P2: h3-small :12055 likeliest dead (kd/f3/ns/tc gates already
  thin it; span-live h3 0.38% text suggests h3 tier cold).
- P3: side channels decide before legs: w9_prev_record :12054
  dead (w9walk=0, B-L9DELTA); f3skip[s3] :12058 variant bed
  keeps :12058 iff divs trace to f3skip-reads. Bed order:
  full-noop -> f3skip-variant -> leg-split. Each arm IDENT-gated.
- P4: if IDENT, delete ENTIRELY incl all 8 call sites (no stubs,
  no env gates left in hot path; LZMESH_P18-style opt-out only
  if merge demands — dead code in parse costs i-cache).
SVSKIP-law: full delete, zero per-pos branches (holds trivially).

## S3. B-SPANLEG + SPANCOST (ride S2 tree, same build)

Legs (REDBRANCH S2 refs, re-verify lines post-spanhoist — loop-
inside moved them): h3 store / h2 store / h1-mirror store. Beds
x3 (one build, 3 ifdefs, bed==base gate each): omit ONE leg's
STORE ONLY. Priority: h3 first (0.38% live text, branchiest
J5/Q1 rules = fattest), h2 second (0.72%), h1 last ONLY if
h3+h2 both IDENT (4.29% live = almost surely load-bearing;
documents the wall). IDENT => delete leg entirely (stores +
rule-eval + hashes). DIVS => take-bar disposition (S2 machine).
RIDES FREE (same build, zero extra runs): B-SPANCOST timers per
leg (hash / rule-eval / store / loop-ovh split of catchup
~27%) => directs S-loop surgery with bytes IDENT; + CACHE-SHARE
hw counters (L1D/L2 miss L5-vs-L9, L9TAX S3 still unrun): miss-
delta >> store-delta => thin big[] TOUCHES (8MB table, hb 21 vs
18); misses track stores => pure volume game. Either way S2/S3
beds rule; counters only size the follow-up.

## S4. INTERACTION-HUNT THESIS (P18 lesson, binds P19 slots)

S-ESCLAZY: neutral standalone (slot2 0 SEP / 24 OVER) + SEP-
slower interaction in combined tree (slot3 text-L5 -1.3 SEP;
additive -0.3 span + -1.0 esclazy cross) => HELD despite
structural value (2 mallocs + O(ntok) pass deleted). At 4.77%
need with 0.3-1.3% shapes, NOTHING is "neutral": every
combination needs its own n70. RULES:
- R1: singles + pairs + triple, each its own SINGLE n=70
  (RUNS=10 REPS=7, cmp.py SEPARATED/OVERLAP only). No additive
  arithmetic: P17 win256+pack merged additive-clean but P18
  span+esclazy crossed on L5 — additivity is per-pair evidence,
  never assumed.
- R2: slot order = biggest-ceiling first, interaction-risk last.
  Slot1 red tree (directfull and/or spanleg); slot2 second shape
  standalone; slot3 combined (interaction verdict). Slot3 SEP-
  slower ANYWHERE => HOLD the adder (P18 precedent), ship the
  winner alone. Serial discipline, rail idle, bz quiet.
- R3: L9-only shapes (directfull/spanleg: zero L5 callers) carry
  ~zero interaction surface by construction — bet them first.
  Pack-side shapes (toks0, split2, esclazy-retry) touch shared
  parse/pack => they carry the interaction burden + L5-watch.
- R4: L5 cells are NO-CLAIM port-faster but SEP-slower there
  still HELD esclazy — same bar binds P19: any SEP-slower in
  ANY cell = hold. Watch text-L5 (+50.6 NO-CLAIM) as the canary.
- R5: HELD != KILLED: esclazy may return ONLY with (a) L5-
  interaction explanation bedded, (b) its own slot, (c) slot3-
  style combined verdict vs the P19 winner. No free rides.

## S5. WHAT APPLE DOES AT E09 (black-box bets, own beds judge)

Facts: Apple L9-tax +19-25% raw, floor-adjusted ~+40% (L9TAX
S0); ours +101-108% (P17) — even post-P17/P18 our L9-only is
~50% of L9 time. Apple adds ~no eager index volume at L9.
- Bet A (parse amortization: sparser search / lazy extend):
  DISFAVORED by our own QFAN bed (L9-vs-L5 query-count delta
  -1.7% rep / -1.4% slot: fanout NOT the tax). Our tax is per-
  pos WORK (flood n/parse + span 0.87/pos + directs + T4), not
  query count. Apple's edge is cheaper per-pos work, not fewer
  queries. Cite QFAN, don't chase A.
- Bet B (lazy index: query-driven fill, LAZYIDX S0): THE WAVE =
  REDBRANCH stack itself. Our beds killed the easy halves
  (flood-delete RED 266 LIVE; selective-span patternless; span-
  delete bytes-DIFF) but DIRECTFULL + SPANLEG are the remaining
  eager volume. If direct ships, our eager remainder shrinks
  toward Apple's shape. No Apple internals needed: OUR beds
  justify it alone.
- Bet C (block splitting / table sizing per block vs our 8MB
  big table): TESTABLE via S3 CACHE-SHARE counters (free ride).
  If cache-share dominates, follow-up = thin big[] touches
  (same S2/S3 beds, new justification). Bet C routes P20, not
  P19 — no P19 shape waits on it.
- Bet D (table sharing across levels, one structure L5+L9):
  UNTESTABLE black-box (no bed distinguishes it from B+C on
  timing alone). File, don't chase.
VERDICT: B is the wave (beds exist, red owns), C rides free
(counters), A disfavored (QFAN), D untestable. 0 Q filed (bets
filed, nothing blocked on Apple-behavior; finder/red files iff
directfull divs need duel-context math — watcher sidecars ~15s).

## S6. NON-GOALS (cite, don't re-open)

Flood-delete CLOSED PERMANENTLY (take-bar RED 266 LIVE, never
re-bed); selective-span CLOSED (patternless); span-delete DEAD
(bytes); h1-leg dead (h1win 75.8% text); QFAN/duel/skipback
closed; SVSKIP banned (per-pos data-dependent gating); k2
(triple-lock); memset/hb-cap (TRIAGE); chain 4.2% PARKed (no
P19 owner — parent may route as overflow, not this memo);
split2 2-3% PARKed (precheck owed, pack route); S-ESCLAZY HELD
(S4-R5 terms); PGO build-only (doesn't move default-tree cell).

## CONSUMED

README @332615fa (S0 math recomputed) + LANE-P18-PARENT +
finder/merge/pack LANE-P18-* (lanes/p18-merge) + HINT-P18-
SPANREAD/FLOODTAKE/REDBRANCH/TAKESHADOW + HINT-P17-L9TAX/
LAZYIDX + LANE-P17-PARENT/CLOSE + enc.c @332615fa first-hand
(S2 refs). Mailbox poll 21:14Z: ZERO open p19 Qs (0 filed, 0
answered; siblings p19-red/p19-pack claimed+active). 0 Q filed.

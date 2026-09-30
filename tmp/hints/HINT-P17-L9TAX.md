# HINT-P17-L9TAX (p17-memo headline: our L9-tax is 4-5x Apple's; gap lives in L9-only blocks)

BUILDS ON: port/README ## Performance @38c21888 (n70 table) +
HINT-P16-SPAN/FLOOD/TRIAGE (beds filed, unbedded) + LANE-P16-PARENT
(P17 queue). Refs port/src/lzmesh_enc.c @38c21888 (first-hand,
this worktree). Wall: own bench table + own source. No Air, no port/.

## S0. THE TAX (numbers first, README table)

Per-byte L9/L5 time ratio (same corpus, same side):
- port text: 72.78/36.16 = 2.01x (+101%). mixed: 91.24/43.94 = 2.08x (+108%).
- Apple text: 49.05/41.37 = 1.19x (+19%). mixed: 35.63/28.62 = 1.25x (+25%).
- L9-only share of L9 time: port ~50-52%, Apple ~16-20%.
- True Apple tax is HIGHER than +19-25% (pipe floor ~2-4ms/sample
  compresses its ratio toward 1; floor-adjusted ≈ +40%): still < HALF ours.

Gap math: text-L9 port 6.91ms vs Apple 6.04ms, delta 0.87ms = need
-12.6% port time. Our L9-only ≈ 3.48ms (4x the delta). Matching even
HALF Apple's L9-tax closes the cell. L5 work is SHARED (L5 cells all
NO-CLAIM port-faster): every P17 shape must cut L9-ONLY work, never
touch shared parse. That is the structural answer to "what does Apple
do at e09 scale": it adds ~no eager index volume at L9 (tax ≤ floor-
adjusted +40%); we add flood n/parse + span 0.87/pos + directs + T4.

## S1. L9-ONLY INVENTORY (first-hand @38c21888; L5 lacks ALL of these)

- i5_on() = (level==9) :11692-11694. Everything below is L9-only.
- SPAN loop :12384-12393 -> i5_span :12100-12275 (h3 leg + h2 leg +
  h1 MIRROR; ~2.5 hashes + heq + 2.5 stores/pos; 0.87 stores/pos).
- FLOOD :13194-13198 -> i5_flood :12276-12337 (h3+h2+h1 per pos,
  pos0-guarded; n/parse iters).
- DIRECT: pos0 :12862-12865, peek pre-store :12985-12988, walk
  landing :13200-13203.
- SKIPBACK :13207-13209 -> :12340-12362. DEAD iff step==1 (step =
  1+litrun>>8 :13164; text litruns short => mostly dead, bed it).
- T4 queue+drains: peek :12980-12983, skip-walk :13187-13190, take
  path :13454-13530.
- Lazy-leg deltas: m4 duel :12690-12698, t4 sbduel :12458-12490,
  zduel j4lit1 :12654-12679, u8 relax :12707-12717, YF svisg gate
  :11247-11259 + winpos/consumed marks.
- Footprint: hb cap 21 (L9) vs 18 (L5) :111-118 => big table 8MB vs
  1MB on text-256k. 8x. NOT a lever (hb is takes-load-bearing) but
  sizes the cache-share of the tax (bed S3).
- Query fanout per pos (L9 text): cur u37_best = rep_best(3) +
  slot_best :12893-12899; n1 peek rep_best(1)+slot_best(pos+1)
  :12993-13005 when challenger alive; step 1 => query EVERY pos.

## S2. B-L9DELTA (headline bed, FIRST: counters+timers, bed-only build)

Q: which S1 block burns? Same input (text-256k + mixed-128k bench),
L5 vs L9, ONE bed-only build, counters + coarse timers (NOT samples;
3-way spread rule stands): per-block increment/timer at each S1 site
+ query census (cur/n1/n2 counts, tier trajectories h1win/h1veto/
h1fall/h2.../miss — SUBSUMES filed B-H1CENSUS S2, same build) +
step histogram (mean step on text-L9; expect ~1) + T4 drain counts
(peek/skip/take) + skipback iters (dead-if-step-1 check).
VERDICTS: (1) L9-only timer split (span/flood/direct/T4/duels/query-
fanout-delta); (2) L5-vs-L9 query-count delta (fanout or same?);
(3) tier trajectories (h1 dead? vetoes?). GREEN = top-2 blocks named
with counts; routes the ONE implement. Local OK + Air confirm (bed
builds need no timing slot; run alongside SPANREAD/FLOODREAD builds).

## S3. CACHE-SHARE SPLIT (perf counters, rides S2)

hw counters (L1D miss, L2 miss) L5-vs-L9 same input. If L9 miss-count
delta >> store-count delta => 8MB-table random access amplifies the
tax => shapes must thin big[] TOUCHES (same S1/S1a/flood-selective
beds, new justification). If misses track stores => pure volume game.
Either way S2 stays first; S3 sizes the follow-up. NOT a timing claim.

## S4. WAVE MATH + ROUTES

Need -12.6%. Stack: B-SPANREAD-green selective-span (~15-19, SPAN S1)
OR B-FLOODREAD-green selective-flood (~11-13, FLOOD S1a) + win256
(~0.5-1, TRIAGE, STILL UNCLAIMED — finder 4th freebie or p17 slot) +
S2-directed shape. S1 or S1a green ALONE ≈ closes. FUSE HELD (never
re-bed); fusion/store-micro/mset-floor closes stand (cite TRIAGE).
B-FLOODREAD + B-SPANREAD + B-L9DELTA: 3 bed builds, no slot needed,
run FIRST (bed==base IDENT gate each), then ONE gated implement.

## CONSUMED

README n70 table (all 8 ratios recomputed above) + HINT-P16-SPAN/FLOOD/
TAIL/TRIAGE + ANSWER-p16-close-1/2/3 + LANE-P16-PARENT + enc.c
first-hand (S1 refs). Mailbox: ZERO open p17 Qs at poll (this run).

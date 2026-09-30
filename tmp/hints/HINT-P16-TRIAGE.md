# HINT-P16-TRIAGE (p16-memo: freebies with proofs + closes + PGO note)

Same wall/refs as HINT-P16-FLOOD (own source @ad7feace + committed
beds). Numbers-first ledger. Wave math: need -18.5% (text-L9
+22.8%). Stack: flood-S1a ~13-17 (bed-gated) + T1a ~2.5-6 + qlink
~1-1.5 + win256 ~0.5-1 + PGO 8.2 (opt-in, shipped). Without flood
the stack reaches only ~12-16%: B-FLOODREAD is THE wave.

## PROFILE-DISCREPANCY FLAG (both lanes, read first)

Same tree (ad7feace), same cell (text-e09), two Air profiles
DISAGREE on attribution: memset 12.6 (finder) vs 4.7 (close),
probe 10.0 vs 4.4, slot 7.8 vs 10.9, split 2.2 vs 5.8, u27 ~1-2
vs 3.8. Parse-self (27.6/32.0) + catchup (24.0/22.6) agree.
RULE: beds gate, samples don't. Every ceiling in this wave's
memos that rests on a disputed sample (T1a, memset splits) is
stated as a RANGE until a bed (timers/counters, not samples)
splits it. Flood/span bets rest on committed COUNTS (floodit =
n/parse, spans 0.87/pos, both 87.5%), robust to this.

## FREEBIE 1: qlink removal (PARK -> SHIP-READY, ~1-2%)

MECHANISM PROOF (own-source audit, no census needed):
- Readers of qlink/sprev: EXACTLY 2 sites, both in slot_best:
  W9 walk :11264-11287 (gated `w9_qpick_on()`, default 0 :11955-11969)
  + qtrace dump :11288-11310 (gated `(long)pos == w9_qtrace()`,
  default -1 :11970-11980, never true for pos >= 1).
- Under default env: ZERO reads (close corroborates: wprobes 0/6).
- Writers: w9_prev_record x3 (:12019 direct, :12189 span, :12296
  flood) + malloc :12811 + memset 1MB :12826. Record is ALREADY
  NULL-safe (:11983-11986: `if (qlink != NULL && ...)`).
Design: alloc+memset iff (w9_qpick_on() || w9_qtrace() >= 0),
else NULL. Env-on path = old code verbatim (correct by
construction); default path drops ~1M stores (close measured
0.43-0.99M e09) + 1MB memset + malloc. FULL battery (default env)
gates it. SHIP BAR: 0 NEW x3 + units. Routes: finder lane (free
alongside) or pack lane; NO dedicated slot (stacks into whoever
ships: ~1.5%).

## FREEBIE 2: win256 window-skip (~0.5-1%, mechanism-proven)

PROOF (own source): all three window paths share the thinning
formula `v += 1+((v-ins)>>8)` (h1 :11467-11470, i4 :11585-11588,
i5 :12374-12376). Gap (m-ins) <= 256 => step always 1 => EVERY
pos visited => backward walk (h1 :11488-11504, i4 :11590-11596,
i5 :12387-12402) stores NOTHING (every i visited => nextv = i).
vis[] readers exist ONLY inside those walks (:11490,:11592,:12389),
each preceded by clear of exactly [ins,m) (:11466,:11584,:12373):
vis is pure scratch, no cross-call persistence. So: wrap
clear+mark+walk in `if (m-ins > 256u)` — skipped calls are
observably identical (no stores + scratch-only scribble).
Volume: window-walks over gaps <= 256 with 0 stores (L5 precedent
win2 0-5%, Q-p15-parse-2 exhibits; L9 volume = B-GAP256).
Ceiling ~0.5-1% (gap bytes x ~3 ops). SHIP BAR: 0 NEW x3 + units.
Routes: finder lane freebie. (Q-p15-parse-2 answer holds the L5
twin + span-truncation bed design.)

## CLOSED (cite, never re-bed)

- Flood/span fusion: +1-2% (close B-OVERLAP math: 85% x 8% x 24%).
  KILL stands. (Selective-flood S1a is NOT fusion — different mech.)
- Store-side micro (V1/V2/V3, heq, over-read, cross-pos, SIMD):
  ANSWER-p14-f2sites-1 + ANSWER-p13-spanfuse-1 ledgers stand.
- D5a per-store branches: -17.7% SEP bankrupt (ANSWER-p12-stores-1).
  Constrains S1a shape (span-log bounds, NOT ycon-gate branches).
- Block splitting: split 2.2% O(ntok); h3n pinned by bytes;
  per-block fixed small. NO count lever. CLOSE for the whale.
- P1-fine for text-L9: OUT OF SCOPE (P0 fires on text: +63.4% SEP
  proves it). Q-p15-parse-1 answered for close/random follow-up.
- memset floor (except qlink): big 8MB hb21-capped (:110-116, width
  pinned by takes) + small + f3arr. Dirty-list alternative DEAD
  analytically: ~2M table-stores x ~4c mark = ~2.5ms > ~0.8ms
  memset. Touched-fraction bed unnecessary: EITHER branch
  (high-touch: no saving; low-touch: mark cost wins) loses.
- madvise/malloc 8MB mmap traffic 1.6%: PARK (allocator cache =
  thread-safety design, <bar, needs design not bed).
- S2 want-chain: e01-only <=10%, fuse realistic 5-7% single
  NO-CLAIM cell (close re-park stands).
- Query-count: CONDITIONAL close (finder B-QUERY confirms): duels
  need exact (hlen,hdist,r0len[,n2len]); rep_best 2B early-out +
  NEON extend already floors per-probe cost (:10928-10961,:10876).
- Span-lazy/inverted finder: p17+ (J5 verdict chains :12108-12150
  need intermediate-state replay; B-SPANREAD sizes it now).
- E1/E3/W7/W10/TC/W9-walk: 0 (close kills stand; TC 0 calls
  default, W9 walk default-OFF).

## PGO CAVEAT NOTE (secondary, free-only)

PGO trains on the FULL pinned corpus (Makefile: `bench-gen -n
$(PGO_TRAIN_REPS=3) $(CORPUS)`, CORPUS = bench/corpus/*.bin): the
5 slower cells (text enc L0/L1/L5 -1.6/-4.0/-7.6%, mixed enc
L1/L5 -6.4/-10.9%, all SEP) are a layout TRADEOFF, not a training
gap — hot L9/dec paths win profile weight. Makefile-only,
no-source experiment IF a free slot exists (pack lane, lowest
priority): duplicate slow-cell inputs on the train command line
to shift profile weight; risk = de-optimizing fast cells; bar =
caveats shrink with NO new slower cell + text-L9 +8.2% kept.
Else PARK (caveats documented, opt-in). NOT a wave goal.

## MAILBOX STATE (this run)

- ANSWERED: p15-parse-1 (P1 mechanism + event-log bed; OOS whale,
  routes close), p15-parse-2 (L5 span=take-interior rule +
  win-empty-256 rule + span-truncation bed; L9 twin = F-WIN256).
  Copies mirrored to main tmp/hints/answers/ for polling.
- Polled queries/ through the run (<=15min cadence): no p16 Qs at
  close; finder/pack briefed to file before give-up.
- Consumed: PARTIAL-p16-finder (post-P0 profile) + LANE-P15-CLOSE
  (B-OVERLAP/B-A/B-B2) + LANE-P15-PARSE (B0, P0 fire proof) +
  LANE-P15-PACK (m2n/lastLn streams) + ANSWER-p14-f2sites-1 +
  ANSWER-p13-spanfuse-1 + ANSWER-p12-stores-1 + HINT-P14-STRUCT +
  HINT-P15-FIXPT/TRIAGE + HINT-P10-MF-L9.

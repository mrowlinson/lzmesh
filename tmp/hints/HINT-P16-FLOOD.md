# HINT-P16-FLOOD (p16-memo headline: flood-read bet + finder bed specs)

BUILDS ON: PARTIAL-p16-finder (post-P0 profile, first-hand) +
LANE-P15-CLOSE B-OVERLAP (flood/span overlap numbers) +
HINT-P15-FIXPT/TRIAGE (P0 shipped-context). Refs enc.c @ad7feace
(read first-hand, this worktree). Wall: own source + committed
beds. No Air, no port/.

## S0. WHALE + THESIS (numbers first)

Gap: text enc L9 +22.8% SEP (port 33.65 / Apple 41.31) = need
-18.5% port time. Post-P0 anatomy (finder PARTIAL, Air ad7feace,
~9.5k samples, text-e09 self%): parse-self 27.6, catchup 24.0,
memset 12.6, h3_probe 10.0, slot_best 7.8 (close lane: probe 4.4 / memset 4.7 /
slot 10.9 on the same tree — attribution unstable across runs, see
TRIAGE; flood/span bets rest on COUNTS, not samples), i5_direct 3.4,
h3_multi 3.2, split 2.2, extend 1.7, madvise 1.6.

Thesis: the parse side (parse-self + catchup = 51.6%) is dominated
by EAGER index maintenance: flood stores EVERY input pos once per
parse (floodit 524270/2 parses = 262135 ~= n, close B-OVERLAP) at
~3 hashes+stores/pos (:12270-12332), span stores ~0.87/pos
(459018/2/262144) at ~2-3 hashes/pos (:12378-12385 via i5_span),
while queries (slot 7.8 + rep probes) are the minority. Apple does
the same takes with less index work. ONE discriminating bed sizes
the whale: which eager stores are ever READ.

## S1. FLOOD-READ CENSUS (headline bed, finder lane)

Facts (own source): flood[fup,ins) runs at every skip-walk
(:13175-13178); fup advances monotonically, so per parse every pos
is flooded ~once (262135 ~= n bedded). 87.5% of positions are
BOTH span- and flood-covered (close B-OVERLAP: both 229509/262144;
fonly 32626 = 12.5% true lit gaps). Flood re-stores take
interiors AFTER span stored them (take spans sit inside [fup,ins)
when takes abut between skips): same slot, same value, UNLESS an
intervening store collided. Flood skips init-0 slots (pos0-guard
:12293/:12315/:12324).

Classes per flood-store: (a) fresh-gap (fonly pos, genuinely new
info), (b) same-value (occupant == i already: pure no-op
observably), (c) clobber-newer (restores stale i over a newer
occupant: the ONLY behaviorally load-bearing redundant class),
(d) init-guarded skip (no store).

B-FLOODREAD (bed, counts-only, local OK + Air confirm): per
flood-store log (tier, class a/b/c/d); per slot_best hit log the
winning occupant's writer-class (shadow tag arrays: slot ->
last-writer-kind, ~6MB, bed-only). VERDICTS: (1) class histogram
(expect b dominant, c small, a ~= 12.5%); (2) read-before-
overwrite rate per class (which flood writes does ANY query read
before overwrite?); (3) reader distance (pos/time from flood-write
to first read) + tier split.

GREEN bar: reads SUBSET of fresh-gap (clobber-read-rate <2% on
FULL, not just bench) => selective-flood design (S1a). No
predictor (reads spread over b/c with no pattern) => CLOSE
(volumes minimal, cite numbers).

S1a sketch (ONLY if green): flood gaps only (~12.5% of iters =>
flood cost x0.125; flood est ~15-20% enc => saves ~13-17% ~=
CLOSES THE CELL alone). Shape: take-span log (append (m,end) per
take O(1); flood walks gaps between spans, NO per-pos branch —
D5a precedent bans per-iter ycon-gate branches; loop bounds ARE
the gaps). ycon already marks [m,end] (:13523-13528) but reusing
it as a gate needs the D5a mispredict bed; span-log bounds are
branch-clean by construction. Fail-safe: none (byte-proof via
FULL+holdout+fresh 0 NEW; any NEW = predictor bug, not a bed).

Ceiling (derived): flood ~= parse-self majority. If flood = 18%
enc and selective keeps 1/8: -15.75% ~= gap closed. Bed splits
parse-self FIRST (flood vs rep vs skipback vs loop), then the
read census decides. This bed is THE wave: without flood, the
stack (T1a ~5-6 + qlink ~1.5 + win256 ~0.7 + PGO 8.2) reaches only
~16% < 18.5% needed.

## S2. SPAN-READ CENSUS (second, same rig)

Span stores (~0.87/pos, catchup 24.0%) are READ (T4 gap0 HIT
31/31 prevNEW bedded) — but at what RATE per query? B-SPANREAD:
per-span-store read-before-overwrite + reader distance + tier,
same shadow-tag rig as S1. VERDICT: sizes the inverted-finder
follow-up (query-time span evaluation instead of eager span
stores). EXPECTATION: p17+ work (head-conditional J5 verdicts
:12108-12150 depend on intermediate table state; lazy replay must
reproduce verdict chains — complexity beyond p16). Bed now so the
follow-up is sized, do NOT design in p16.

## S3. CLOSING COUNTERS (cheap, same rig, finder lane)

- B-QUERY: cur/n1/n2 query counts + duel outcomes (cur-win /
  r0-win / h-win / +2-win rates) + chal_win + rep-take rate +
  m1_long_take rate, text-L9. EXPECT: query count PINNED (duels
  need exact (hlen,hdist,r0len); per-query cost is micro-CLOSED
  ledger). Closes query-count with numbers.
- B-T4Q: T4 queue-depth + drain-size distributions, text-L9. EXPECT:
  each entry replayed exactly once (drain at next lazy-peek
  :12962-12966 / skip :13168-13171 / NEW-store :13406-13409 sets
  n=0 :12563) => no multiplication. Verify + close.
- B-GAP256: gap-length histogram + L9 window-store counts. EXPECT:
  gaps <=256 store NOTHING (thin-formula proof, see TRIAGE F-WIN256)
  => sizes the win256 freebie. (L5 precedent: win2 0-5%,
  QUESTION-p15-parse-2 exhibits.)
- B-NTOK: ntok / rep-rate / take-len histogram, text-L9 post-P0.
  Ceiling-math inputs (span_lo = chal_win ? m : m+1 :13247, so
  span length = clen or clen-1: span volume IS take volume).

## ORDER (finder lane, FIRST slot)

1. Parse-self split (flood/rep/skipback/loop timers, text-L9).
2. B-FLOODREAD class histogram + read census => GREEN/CLOSE.
3. S3 counters (same rig, one run).
4. Iff GREEN: S1a selective-flood design + implement => 0 NEW x3
   + units => Air A/B per TIMING v2.
Expectation: S1a -13-17% iff green (closes cell); S2 sized for
p17; S3 closes (query/T4Q/gap/ntok).

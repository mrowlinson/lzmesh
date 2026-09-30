# HINT-P17-LAZYIDX (p17-memo: eager-vs-lazy index thesis + verdict reading guide)

BUILDS ON: HINT-P17-L9TAX S0 (L9-tax 4-5x Apple) + HINT-P16-FLOOD S1
(B-FLOODREAD) + HINT-P16-SPAN S1/S2 (B-SPANREAD/B-H1CENSUS). Refs
enc.c @38c21888 (this worktree). Wall: own source + own beds. No
Air, no port/.

## S0. THESIS (structural, falsifiable)

We maintain the L9 index EAGERLY: flood sweeps EVERY pos once/parse
(:12276-12337, n iters), span sweeps every take interior (:12384-
12393, 0.87/pos), 87.5% of pos covered by BOTH (B-OVERLAP), flood
re-storing AFTER span's same-slot stores. ~34.5% enc (span 21.8 +
flood ~12.7) is eager-index. Apple's L9-tax ≤ ~+40% (L9TAX S0) is
incompatible with L9-ADDED eager sweeps of this volume: the
structurally simplest Apple shape is QUERY-DRIVEN (lazy) fill —
tables populated on query/miss at the pos being coded, never swept.
We cannot observe Apple internals (wall); we CAN falsify OUR eager
half: B-SPANREAD + B-FLOODREAD measure which eager stores are ever
READ. If live fraction is small, eager volume is waste REGARDLESS of
what Apple does, and lazy/selective shapes are justified on OUR beds
alone. Beds gate, thesis motivates.

## S1. VERDICT READING GUIDE (for bed runners; close-or-route each arm)

- SPANREAD live <10% => selective-span (store only live classes) or
  single-pass span+flood (one verdict chain, not two). Ceiling ~15-
  19. THE wave with flood stacked.
- FLOODREAD reads SUBSET of fresh-gap (clobber-read <2% FULL) =>
  selective-flood (gaps only, ~12.5% iters). Ceiling ~11-13. STACKS.
- BOTH live-high (reads spread, no pattern) => CLOSE eager-elision
  (volumes minimal, cite numbers); wave falls back to L9TAX-S2-
  directed shape + win256 + duel-leg trims. EXPECTED-LESS-LIKELY:
  87.5% double-cover + unconditional flood re-store is a big waste
  prior; but beds rule, no armchair.
- H1CENSUS (rides SPANREAD build): h1win+h1veto ~= 0 => h1 leg
  (~1/3 span hash volume + flood h1 :12327-12335 + skipback h1
  :12353-12361 + direct h1) is text-dead => cell-conditional h1
  (byte-proof per cell class owed). STRICT-cascade veto (:11209-
  11210 h1 fail = HARD MISS, no fallback) means removal needs the
  veto arm at ~0 too, not just wins. YELLOW (vetoes exist, wins ~0)
  => file veto-equivalent check, DON'T chase this wave.
- QFAN (rides L9DELTA): if L9-vs-L5 query-count delta ≈ 0, fanout is
  NOT the tax (skip S-trim ideas permanently); if large, challenger-
  alive rate on text is the lever (peek-gate rule needs byte-proof;
  hard; file, don't chase before S1 verdicts).

## S2. LAZY-FILL SKETCH (ONLY if S1 arms green; design gated on beds)

Shape class (no code this memo): replace span-loop + flood-loop
stores with query-miss fill (slot_best miss path records pos, same
slot/value the eager sweep would have stored — byte-proof = occupant
equality per query, bedded as B-LAZYEQ: per query compare lazy
occupant vs eager occupant over FULL; 100% match bar, P0 class).
Writes move from O(n + takes) sweeps to O(queries); reads unchanged
by construction. Sub-cases: h1-fill on h1-miss only (if H1CENSUS
green, h1 fill ≈ never fires on text); window-walk stores stay
(win256-gated; separate mechanism, already proven). Env-gated
fallback to eager (fail-safe = current behavior). DO NOT implement
before SPANREAD+FLOODREAD verdicts (shape follows live-fraction).

## S3. NON-GOALS (cite, don't re-open)

FUSE HELD (-7.5/-11.7, never re-bed); store-fusion closed (saves the
8% double-write only); memset-floor/P1-oos/block-split closes stand
(TRIAGE); k2 CLOSED (close-3 triple-lock); qlink SHIPPED (QNULL);
T1/T2b/MEMO/close-A shipped (extend-don't-duplicate); win256 freebie
STILL UNCLAIMED (route finder, mechanism-proven, no bed needed).

## CONSUMED

HINT-P17-L9TAX + HINT-P16-FLOOD/SPAN/TRIAGE + ANSWER-p16-close-2/3 +
enc.c first-hand (span :12100-12275, flood :12276-12337, catchup
:12366-12403, cascade :11188-11290, T4 :12440-12570, take path
:13180-13530, hb :111-118, gates :11692/:12440/:12654/:12690/:12707).

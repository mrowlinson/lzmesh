# LANE-P16-MEMO (research-only; base ad7feace; no port/ code, no Air compute)

## SCOPE
Whale: text enc L9 +22.8% SEP, ONLY remaining Apple-lead cell
(port 33.65 / Apple 41.31, need -18.5% time). Structural bets only
(finder structures, parse amortization, pack amortization, block
splitting at e09 scale). No micro-shape memos.

## DELIVERABLES (this branch)
- tmp/hints/HINT-P16-FLOOD.md (headline: flood-read bet + finder
  bed specs B-FLOODREAD/B-SPANREAD/B-QUERY/B-T4Q/B-GAP256/B-NTOK).
- tmp/hints/HINT-P16-TAIL.md (T1a probe-output stash ~5-6% for pack
  lane + T1b huf duality; B-PROBEDET 100%-bar bed).
- tmp/hints/HINT-P16-TRIAGE.md (freebies w/ proofs: qlink SHIP-READY
  ~1.5%, win256 ~0.7%; closes: fusion/micro/D5a/split/P1-oos/
  memset-floor/madvise/S2/query-conditional/spanlazy-p17; PGO note).
- tmp/hints/answers/ANSWER-p15-parse-1.md (P1 = steering-inertness +
  unread-stores; B-P1EVT event-log bed; OOS whale, routes close).
- tmp/hints/answers/ANSWER-p15-parse-2.md (L5 span = take-interior
  by construction; win-empty-256 rule proven; B-SPANTUNC bed;
  L9 twin = win256 freebie).

## KEY NUMBERS (consumed, not re-bedded)
- Post-P0 text-e09 (PARTIAL-p16-finder, Air ad7feace): parse-self
  27.6 / catchup 24.0 / memset 12.6 / probe 10.0 / slot 7.8 /
  direct 3.4 / multi 3.2 / split 2.2 / extend 1.7 / madvise 1.6.
  CONFLICT: PARTIAL-p16-close same tree/cell: parse 32.0 /
  catchup 22.6 / slot 10.9 / split 5.8 / memset 4.7 / probe 4.4 /
  u27 3.8 / i5dir 3.7 / accput 2.1 / huf 2.0. Attribution unstable
  (memset/probe/split); parse+catchup agree. Memos use RANGES +
  count-based bets; beds gate. Flag filed in TRIAGE.
- Flood: 262135 iters/parse ~= n (every pos once); both 87.5%,
  fonly 12.5% (close B-OVERLAP). Span 230K/parse ~= 0.87/pos.
- qlink 0.43-0.99M writes e09, wprobes 0/6, tc 0/6 (close B-A/B2).
- P0 fired text (text-L9 +63.4% SEP, LANE-P15-PARSE); P-pack
  streams m2n 139778 B tx (LANE-P15-PACK).
- Wave math: flood-S1a ~13-17 (bed-gated) + T1a ~2.5-6 + qlink
  ~1-1.5 + win256 ~0.5-1 + PGO 8.2 (shipped opt-in). Without flood
  ~12-16% < 18.5%: B-FLOODREAD is THE wave.

## ANALYTICAL PROOFS (no bed spent; lane verifies)
- qlink zero-reader proof: readers gated default-off (W9 walk
  :11264 w9_qpick_on()=0; qtrace :11288 vs -1 dead); record
  NULL-safe :11983-11986; alloc-gate = byte-ident under default
  env, env-on path verbatim. Upgrades PARK to SHIP-READY.
- win256: gap<=256 => thinning visits all => window walks store
  nothing (h1/i4/i5 same formula); vis pure scratch (readers only
  in-walk post-clear). Skip observably identical.
- Probe determinism (T1a premise): :16273-16581 const-in,
  locals-only, no statics/getenv; callees pure; buf state reset
  (li=0 :16283). B-PROBEDET memcmp = 100%-bar proof.
- memset dirty-list dead: 2M stores x 4c mark = 2.5ms > 0.8ms
  memset (either touch-branch loses).
- P1 mechanism: globrun cut-immune (:12783,:13225,:13548) +
  steering-inert (steps/duels/J4) or unread-stores (random
  miss-dominance); P1-SUFF O(ntok)-checkable (globrun<256 + rep/
  long/challenger-free).

## CONSUMED
PARTIAL-p16-finder + PARTIAL-p16-close + LANE-P15-CLOSE/PARSE/PACK + HINT-P14-STRUCT +
HINT-P15-FIXPT/TRIAGE + ANSWER-p14-struct-1/f2sites-1 +
ANSWER-p13-spanfuse-1 + ANSWER-p12-stores-1 + HINT-P10-MF-L9 +
Q-p15-parse-1/2 exhibits.

## MAILBOX
Polled queries/ through the run (<=15min). Answered the 2 open
p15 Qs (pre-wave, routed onward); copies mirrored to main
tmp/hints/answers/ for polling (p15-memo precedent). No p16 Qs at
close. Q/A diff 0 at close.

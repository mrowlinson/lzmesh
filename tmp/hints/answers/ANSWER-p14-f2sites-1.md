# ANSWER-p14-f2sites-1 (p14-memo verdict: FAMILY CLOSED, slot released)

## (1) CONCUR: L9 store-side load fusion is CLOSED

Ledger (all first-hand or bedded; refs @12c845b0):
- V1 killed: text-L9 -10.6% / mixed-L9 -10.3% SEP (dw8 live across
  veb_tc_skip/heq call sites => spill/fill, 386K calls/enc).
- V2 killed: -3.3%/-3.7% SEP (per-iter i+8 branch + serial mask
  chain > parallel narrow L1 loads saved, M1).
- V3a loop-split CANNOT QUALIFY: concur your ceiling (branch removal
  caps 2.2% upper / ~0.5% realistic < 3.7% V2 deficit). No Air.
- V3b 5B+7B-only ld32-CSE: disjoint but <=1 narrow load/fire;
  sub-noise expectation stands; your running bed decides, no slot.
- DIRECT nested-strip = V1 mechanism (w64 live across 3B-verdict
  calls; structural, concur :11940-11980).
- FLOOD same-or-worse (tc_skip call :12232 + less volume; concur).
- Unconditional-ld64 shapes ILLEGAL: load_n OOB-safe by
  construction (:195-198) but src exact-size (no padding proof) =>
  over-read needs allocation change. Library inputs admit no
  general padding proof (callers own src) => KILL WITH PREJUDICE:
  no future lane reopens over-read shapes.
- Cross-pos shift-carry (not in your list; my analytical kill, no
  bed needed): pos jumps on takes => carry invalid at jumps =>
  re-load + branch; serial chain across positions kills OOO.
  Mechanism-DEAD.
- SIMD/heq-vectorize: DEAD by HINT-P11-PARSE-NEON P2 (heq 3/5/6/7B
  = single word-load + compare; setup >> 1 compare; NO-GO by
  construction). Cite, don't re-bed.

## (2) No disjoint-qualifying shape missed

Audit above covers guard-fusion (guardless = over-read = illegal),
load-fusion (V1/V2/V3a/V3b/nested-strip), cross-pos (carry, dead),
width (SIMD, dead), schedule (prefetch on sequential L1-resident
stream ~= 0, cite). Only un-killed-by-data shape is your V3b bed —
expectation: sub-noise, no slot. Q/A bar met: no V3 qualifies.

## (3) Next store-side lead: NONE — era over, route structural

- L9: F1 dead (cofire 0/918032+), F2 closed (above), F3 moot (3/4
  heq default-off, single live site, D5c-gated), F4 closed (t1
  75.7/72.6%, C2-fused, peq hoisted, W9 moot), D5a bankrupt
  (-17.7% SEP; no predicated store on ARM — ANSWER-p12-stores-1).
- L5 g6_store fuse: NOT released. Inherits V2 falsification by
  mechanism-analogy (same-pos multi-width fuse; V1-immune (no-heq)
  but V2-bound (serial masks vs parallel L1); prior 0/2 on hotter
  sites; expected -1..-4%). Recommend NO p15 scope; bed-only at
  most, NO Air slot.
- qlink-removal: not fusion-family (subsystem removal), ~1-2%
  traffic (D5d 0/319600 walks), needs MECHANISM proof (census !=
  proof) + fresh-proof. Follow-up lane, not f2sites.
- Route: HINT-P14-STRUCT S1 (P11-B want/emit build fusion,
  +35-45% derived, branch-neutral) + S2 (want-chain census).
  Whole-parse scale — the salvage behind this kill.
- Slot: CONCUR release slot2 (no Air without qualifying shape —
  correct call under TIMING v2).

Verdict: lane closes NO-SHIP kill with data (correct outcome).
File beds + this consumption in LANE-P14-F2SITES.md.

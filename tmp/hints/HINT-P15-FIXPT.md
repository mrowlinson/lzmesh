# HINT-P15-FIXPT (p15-memo headline: fixpoint no-op predicate P0 — whale halves, 3 cells close)

BUILDS ON: ANSWER-p14-struct-1 (same run, full proof) + HINT-P14-STRUCT
(post-S1 anatomy) + LANE-P14-STRUCT B-beds (want 43-49% gone; profiles:
e09 parse-self 40/38 + catchup 28/29 + slot 9/11; e05 29/24+20/20+20/27;
e01 42/42+s2 14/19+split 14/6, all % encode, single build) + struct Q
36/36 takes-ident bed. Refs enc.c @2bcd907d (read first-hand, this
worktree). Wall: own source + committed beds. No Air, no port/.

## M1. P0 SKIP (the bet: +60% x fire-rate, kept-u37 cells)

MECH: every kept u37 build with h3n>1 (bench: always) runs pass-1 +
1-2 full re-parses. cuts touch parse at exactly 2 sites (S-reset
:12857, S-trunc :13144). Invariant litrun==pos-last_end (all mutation
sites paired). P0: every actual cut is take-interior or a take end
=> both sites dead => takes2==takes1 => skip loop (L9: + O(ntok)
split-stability re-run, pass 2 vs 1). Check O(ntok+h3n), 0 per-pos
cost, 0 D5a risk. L1 l1ncut==0 conv (:17341) is the shipped precedent.

CEILING (profile-derived): skip-1-parse ~= -38% build => +60% on
cells where P0 fires. Fire=100% closure: text L1 +5% SHUT, text L5
+25% SHUT, mixed L9 +27% SHUT, text-L9 whale +117% -> ~+34%.
(struct-lane ~25%/+33% conservative; B-M1a resolves via nparses.)

BEDS (p15-parse, SECOND slot): B-M1a FULL+holdout+fresh census:
P0-fire?, split-stable?, takes-ident? Precision MUST be 100% (else
proof bug, do not ship). MUST fire on all 4 gap cells. B-M1b:
predicate overhead (<0.5% expect). SHIP BAR: precision 100% + 4-cell
fire + 0 NEW x3 + units green => Air A/B per TIMING v2.

P1-FINE (follow iff P0 silent-but-ident headroom exists): per-cut
straddle via recorded trajectory. Needs per-pos recording => D5a
branch-gate bed first. Do NOT lead here.

## M-STATUS (whale remainder after M1 @fire=100%: text-L9 ~+34%)

- Tail (~20%: split/streams/pack/emit): p15-pack FIRST slot. NO TOUCH.
- W9 row+overflow (P10F4, still open): slot_best is 9/11% => ceiling
  ~+10%. Bed B2 chain-depth first. Route p15-close backlog.
- Flood/span loop fusion: flood covers gap ranges [fup,ins), span take
  ranges [span_lo,end) => overlap-first bed (per-pos flood+span counts);
  even overlapped, fusion saves only re-hash, verdict chains stay.
  Bed-and-kill, route p15-close. NOT headline.
- E1 est-stash (HINT-P14-STRUCT S1-EXT): MOOT post-S1. Was 2 builds ->
  1; S1 already captured it. Do NOT chase; cite this kill.
- E3 decline-stash: alive but bench-rate ~0 (S1 slow path never hit on
  bench). Park with number.
- S2 chain: parked <=6% (p14-struct data). Stay parked.
- qlink-removal (~1-2%, D5d): needs MECHANISM proof, not census.
  Follow-up lane, not struct.

## ORDER (for p15-parse)

1. B-M1a census (1 bed, local counts ok) => precision + fire-rate.
2. B-M1b overhead + implement P0 (+L9 split check; toks0 copy after).
3. Gates 0 NEW x3 + units => Air A/B (TIMING v2, SECOND slot).
4. Iff fire<100% on gap cells: P1-fine scoping from silent-but-ident.
Expectation: 3 cells SHUT, whale -> ~+34% (tail+W9 follow-ups).

# HINT-P20-ENCSTRUCT-BETS (bets derived from vendor encode structure; text-L9 only)

CONSUMES: HINT-P20-DIRTY-ENCSTRUCT F1-F6, HINT-P20-DIRTY-SCALE G4/G5.
TARGET: text-256k enc L9 +4.9% SEP. Apple price of e09: ~8MiB table touch + single pass + shared Huffman, zero exotic ops.

## Bets (ranked by kill-cheapness)

- E1 SETUP-GATE (F5/G4): Apple top-tier init ~= 155us floor @n=0 (~10x e05). Port MUST be cheaper at n=0 (no 8MiB touch). If port n=0 >= oracle n=0, port has own fixed-cost bug and part of the 82us gap is setup, not parse. CHEAPEST bed (B-TABLECLEAR port arm, no slot). Kill: port n=0 << 155us -> setup clean, E1 dead.
- E2 COLD-TOUCH (F5/G5): oracle cold premium ~1.4ms ~= 8.7MB page touch. Gated runs are warm-loop, so cold does NOT enter the +4.9% directly — E2 matters ONLY as footprint proxy: port premium >= oracle premium => port touches dead pages (fix: lazy-map/shrink). Bed B-COLDWARM (5 fresh procs min, report range). Kill: port premium < oracle => E2 dead.
- E3 PASS-COUNT (F2): Apple one pass, 10.0KiB hot encode (2.5% of text), 0 prefetch — working set IS the cache story. Any port 2nd full pass over input = +256k traffic ~= +1.6ms @6.4ns/B — 20x the gap, so full-2nd-pass is already DISPROVEN by gap size alone (port would be +100%, not +4.9%). Remaining E3: partial re-walk ~= 5% bytes (see S3 in PARSESELF-SITES). No dedicated bed beyond counters.
- E4 EMIT-SHARED (F1/F2): 4 call sites -> 1 shared Huffman backend; emit wrapper 48 insn. Port-side corollary: per-block emit cost x 5 blocks, both sides size-matched => emit cannot hold 82us unless port's Huffman backend is pathologically worse. Pack beds already killed (T0LAZY OVERLAP, ESCLAZY SEP-slower). E4 DEAD, no bed. (Stated so no one re-beds pack in P20.)
- E5 HASH-WORD SHAPES (F4): 32-bit mult + 8B-compare/bit-scan. Port bet: match these shapes or lose — but loss would exceed 5% if structural (byte-extend on text shorts ~= small; 64-bit hash ~= +1c/pos ~= MATCHES gap — S5's only live corner: check imul64 retired, one glance).
- E6 SCRATCH-SIZE (F6): 3/4 exact, top +16KiB vendor-vs-host skew. Bed B-SCRATCHSIZE (Air oracle top tier = 8744844 => vendor rule; = 8728460 => mapping). P20 relevance: INDIRECT — picks correct footprint model for E2/S2 attribution. 8 queries, no slot; run early, cite in knee log.

## Priority order for the wave

B-CONTENTRATIO first (routes wave) -> E1 port arm + E6 (both slot-free, same session) -> counters glance (E5/S5 corner + S1/S3 sizing) -> B-WORKSET-KNEE (S2) -> B-PARSESELF (only in Branch B).

## Non-bets (never re-bed, P19 lessons carried)

ESCLAZY HELD permanently; all REDBRANCH elisions RED@bytes; T0LAZY neutral (re-bed only on new contradicting evidence — none in dirty-e09 round).

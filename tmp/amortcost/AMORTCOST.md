# AMORTCOST — marginal amortized multi-match cost (14 cells)

Style: terse fragments. Selector E05. Harness amortenc (linked libcompression, dlopen-capable via $TARGET_DYLIB/argv4) + amortparse (S2 walk/footer/byteregion/lane-index, RAW/REPEAT, dist-reconstruct; HUFFMAN counts only).
Layouts: (a) BG N runs (Bi 0x10+i%0x50, Li 12+(i*7)%30) + U1 L3/d (P A0A1A2 + CC*(d-3) + P + DD*200). (b) BG 16 sfx (Qi 9B 0x50+i+0x70..0x77, di 20+i, Fi 0x80+i) + U1 L3/d. (c2) chained P0+(Fk+P)*50+DD200, Fk distinct 0x10+k-1 (distinct prevents giant collapse; C same-filler collapsed, discarded). Controls flip last byte 2nd P (C2: sets {all,first,mid,last}). All encodes byte-verified match=1. Single COMP block every encode (even 205k C2). Logs A.log/B.log/C.log/C2.log.

## (a) shared-bitstream 8 cells — verdict + token BYTES + counts

N0/d4095 TAKE. tok RAW c7/21/4f (21=lit0 new len1). dsym 4e sb9 low3=6 suf0 dist4095. lit5 tok3 len7 dist1 modes 0,0,0,1. lanes 6B psz2 isz4 ib2 ll[2,0,0,0,0,0,0]. enc42v37 gain-5 (cost+5).
N0/d4096 SKIP. tok REP c7x2. dist0. lit8 tok2 len8 dist0 modes 0,1,0,0. EMPTY. enc37=37 gain0. lit holds 2nd P a0a1a2.
N1/d4095 TAKE. tok RAW 07/c7/21/4f. dsym 4e sb9 suf0 dist4095. lit6 tok4 len8 dist1 modes 0,0,0,1. lanes6B ib2. enc45v41 gain-4.
N1/d4096 SKIP. tok RAW 07/c7/c7. dist0 EMPTY. lit9 tok3 len9 dist0 modes 0,0,0,0. enc41=41 gain0.
N10/d4095 TAKE. tok RAW13 07+47x9+c7/21/4f. dsym 4e sb9 suf0 dist4095. lit15 tok13 len17 dist1 modes 0,0,0,1. lanes6B ib2. enc72v68 gain-4.
N10/d4096 SKIP. tok RAW12 07+47x9+c7/c7. dist0 EMPTY. lit18 tok12 len18 dist0 modes 0,0,0,0. enc68=68 gain0.
N100/d4095 TAKE. tok HUF103v102, len HUF107v108, lit RAW105v108, dist REP1v0 4e. modes 0,2,2,1v0,2,2,0. region125v121 ib5 ll[31,13,13,12,13,12,13]v[29,13,13,13,12,12,12]. enc251v249 gain-2 (cost+2). dist proves take (4e present v absent). token bytes HUF-coded (lanes hold bits; counts+dist+size prove verdict).
N100/d4096 SKIP. tok HUF102=102 len HUF108=108 lit RAW108=108 dist0=0 modes 0,2,2,0. region121=121 ib5. enc249=249 gain0. lit diff 1B (a2v5d) only. no flip despite 121B shared.

Marginal cost: +5->+4->+4->+2 (amortizes). Verdicts same all N. No flip.

## (b) suffix-lane sharing 4 cells

S0/d4095 TAKE. same as N0/d4095 (c7/21/4f, 4e, 6B, 42v37 gain-5).
S0/d4096 SKIP. same as N0/d4096 (c7 REP, EMPTY, 37=37).
S16/d4095 TAKE. tok HUF50v49, len RAW24v25, lit RAW45v48, dist RAW18v17 (probe ends 4e, ctrl ends 12). modes 0,2,0,0. region42v39 ib4 ll[12,5,3,3,3,3,4]v[12,3,3,3,3,3,3]. enc149=149 gain0 (cost 0, fully amortized). dist 4e present proves take.
S16/d4096 SKIP. tok HUF49=49 len RAW25=25 lit RAW48=48 dist RAW17=17. region39=39 ib4. enc149=149 gain0. dist identical, lit holds 2nd P. no flip despite 17 suffixes sharing + zero marginal.

Marginal 5->0. Decision same. Filter.

## (c) 50x identical 2 cells (C2 distinct; C collapsed, see unresolved)

d4095 x50 ALL TAKEN. probe tok101 HUF len252 HUF lit54 RAW dist50 REP 4e region178 enc253. all(49 taken) tok100 dist49 enc257. first(P1+P2 broken) tok99 dist48 enc260. mid(P25+P26) tok99 dist48 enc260. last(P50) tok100 dist49 enc259. first/mid/last all delta => all taken, no first-N, no budget. dist50 all 4e new (rep never used for L3/d4095 even when avail). P1 saves 4 (253v257 gain+4) vs isolated costs 5 (gain-5). sign flips, TAKE persists.
d4096 x50 ALL SKIPPED. probe tok51 REP c7 len302 HUF lit204 HUF dist0 region229 enc250. all/first/mid/last same counts 51/302/204/0 enc252/252/252/253 (+2/+3 HUF noise, counts identical). breaking any/none/all same counts => all skipped. token bytes c7 REP (51x). lit204 HUF holds 50x P as lits.

No partial. All-or-none by bound.

## Crossover? NO — all edges hard filter

Same-cost both sides persists shared: N100 hypothetical d4096 take cost +2 (same as d4095 +2) yet SKIP; S16 cost 0 yet SKIP; 50x P1 saves 4 yet d4096 still SKIP (would also save 4 if taken, same sb9/token/len). Verdict flips anyway.
Take-while-expands persists shared (N100 +2, S16 0, 50x -4 all TAKE). Skip-at-identical-cost persists shared.
Lane-index + HUF-header fixed overhead dominates isolated (+5); shared marginal +2/0/-4. Isolated delta overstates, but equality across edge stands regardless (same sb9 4e|4f, same tok/len/dist bytes, same lane container).

## Rule (3 lines)

Fresh L3: d<=4095 TAKE-capable, d>=4096 SKIP, independent of 0/1/10/100 other matches, 0/16 suffix-lane sharers, 50x multiplicity.
Bounds exact (4095|4096), same-sb both sides, content-independent (BG runs/sfx/distinct-fillers + controls each).
Filter precedes economics: passes-even-when-expands (+5/+4/+2/0) and passes-when-saves (-4) at bound; blocks-even-at-identical-cost (+2/0/-4 hypothetical) at bound+1. Not cost-crossover. Not positional (first=mid=last). Not budget (50/50 taken or 0/50, no partial).

## Verdict: cost model

Not per-match table only (marginal 5->4->2->0->-4, amortization real: lane-index 4B + HUF headers + suffix batching shared).
Amortized yes (cost shares bitstream/lanes), but decision ignores amortization (filter first, economics second or never at edge).
Not positional (C2 first=mid=last same verdict; no first-N).
Not budget (C2 50/50 or 0/50, tok101/dist50 fits single block 205k, no cap hit; S5.4 budget 0x4000->0xf3f0 not binding here? 205k single block exceeds S5.4 steady 53k — note: observed single COMP 205k, budget rule may be estimated-encoded not raw, or level-dependent; unresolved, see below).
Model: hard bound filter (per-length maxDistance, fresh) gates TAKE/SKIP; if passes, encoder takes even when expands isolated; if fails, skips even when marginal 0/saves. Cost affects size, not edge decision.
Rep anomaly: L3/d4095 never uses rep (50x all new 4e, even when 4095 in recent1). Fresh-only? Rep bound may differ or match-finder prefers new for L3. Needs probe (unresolved).

## Port-harness MUSTs

- MUST implement bound filter as hard cutoff (L3 dmax 4095 fresh), not cost comparison. Cost-crossover fails (would flip d4096 to TAKE when shared, observed SKIP).
- MUST test shared-bitstream cells (N100/S16/50x) in conformance: assert verdict stability (TAKE d4095, SKIP d4096) across 0/1/10/100 + suffix + multiplicity, not just isolated.
- MUST assert marginal amortization (gains -5/-4/-2/0/+4) but MUST NOT gate decision on it.
- MUST use counts+dist+size for verdict, not size alone (HUF noise +2/+3 with identical counts in d4096 C2; size-equal with different counts in S16 d4095 149=149 yet TAKE).
- MUST verify token bytes when RAW/REPEAT (c7/21/4f, c7 REP, 07/c7/..., 47 runs) and dist bytes (4e sb9 suf0) + lane index (ib/psZ/ll) per cell; when HUF, MUST verify counts + dist bytes + region/ib + size delta (full HUF decode for explicit token bytes unresolved, see below).
- MUST test 50x all-or-none (tok101/dist50 vs tok51/dist0, first/mid/last delta vs no-delta), not single-match only.
- MUST use distinct fillers for multi-match L3 tests (same-filler collapses to giant match, C invalid). Document collapse as negative control.
- MUST run linked + TARGET_DYLIB dlopen (harness supports both; here linked only, TARGET_DYLIB unset, single-build open per R3.41).

## Unresolved

- Explicit decoded token bytes for HUF cells (A N100 tok103/102, B S16 tok50/49, C2 d4095 tok101/100/99): need full HUF decoder (S3.7/S3.8/S3.5/S3.4 lane bit readers + meta/group/tables + round-robin). Verdicts proven via counts+dist+size, but token byte values not listed. Lane payload hex + counts logged; full decode future.
- Suffix values for HUF+shared lanes (A N100, B S16, C2): parser extracts suffixes only when no HUF (suffix-only lanes). Shared suffix bits in lanes need HUF decode to locate bit positions. Dist symbols (byte region) available (4e, 0b08..., etc.); suffix bit values not extracted when HUF present. For S16/B, dist RAW available, suffix bits in lanes (region42/39) not decoded. Same blocker as above.
- L3/d4095 rep never used (C2 50x all new): why new preferred over rep1 (cheaper)? Match-finder order? Rep bound? Needs rep-specific probe (force rep0/1/2/3 at edge, compare new vs rep decisions).
- 205k single COMP block in C2 (exceeds S5.4 steady 53k raw, budget 0xf3f0): budget is estimated-encoded not raw? Level E05 hash_bits? Prefix-causal? Needs block-budget probe (unresolved, out of scope here but observed).
- L4/L5 edges amortized? Here L3 only (FRESHFRAC3_B2 showed L4/L5 same filter isolated; amortized likely same, untested).
- L6+ bound (U1 unbounded to 2M; untested beyond).
- Single-build (host linked only). R3.41 open. Harness dlopen-ready for 2nd build (TARGET_DYLIB), not run.
- 1 P-variant per cell (A0A1A2; U1 had 4 at L3 edge). Content-independence assumed from U1 + BG variety (runs/sfx), not re-proven here.

## Files

amortenc.c/amortenc, amortparse.py, amortrun.py, amortA.py/B.py/C.py/C2.py, A.log/B.log/C.log/C2.log, CHECKPOINT0..4.md, AMORTCOST.md, a_*_p/c.bin/.lz (32+32), b_* (8+8), c_*/c2_* (20+20).

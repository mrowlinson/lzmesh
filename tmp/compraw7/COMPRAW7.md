# COMPRAW7 — miss-autopsy: 3-mer rule CHAOS (0/16 sufficiency dead, upstream flip kills necessity)

Style: terse fragments. 7 miss cells (4 S38-gate + 3 S41-trigger) autopsied, 10x determinism stable, 20 fresh seeds S41 spectrum 1 flip (upstream, down0). Rule R1 REFUTED both directions. Repro 32/32 sha-identical COMPRAW6.
Harness: compraw7_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch, own clean build, no compression.h).
Input: TOTAL 8192, P 2000, island A-run S. Seas random.Random(seed).getrandbits(8). Seeds 100-103 (repro) + 200-219 (spectrum blind fresh) + 0xC0FFEE (fire ref).
Rule under test (COMPRAW5/6): R1 take iff (downstream exact 3-mer pair cnt2 ml3 be0) AND (island_end%6==1); R2 +9B gate enc<=8193 else RAW; R3 S41 discard / S47 keep.

## (a) autopsy 7 misses vs hits

### S38-gate misses x4 (sharp discriminator SOLVED: S / T2 size vs gate)
Cells: s100/S38, s101/S38, s102/S38, s103/S38. Pred COMP T2, meas RAW 8198 both algos same sha.
T2 sizes sea-independent slope -1: S39 8193, S40 8192, S41 8191, S42 8190, S46 8186, S47 8185, S48 8184 (all 4 seeds identical sizes, shas differ; RUN32.log). Extrapolate S38 T2 8194 > gate 8193 -> RAW. All COMP cells T2 L11 lit81xx d0 fl0000 (foot parse). S38 RAW both algos (gate masks take).
Sharpest discriminator: S==38 (or T2enc>8193). Separates 4/4 misses from 28/28 hits (all S>=39 COMP except S41 takes? No takes in repro, all S>=39 COMP). Verdict: gate misprediction, not trigger. R2 gate CORROBORATED (8193 exact, T2-level, both algos).

### S41-trigger misses x3 vs hits + fire ref
Cells: s100/S41, s102/S41, s103/S41. Pred RAW (take+discard), meas COMP 8191 T2 e05==e01 same (no take). Hit s101/S41 pred COMP (down0) meas COMP correct.
Features S41 (iend2041 %6==1 all; AUTOPSY.log):
- s100 down3: 6c73e5 5292->5432 d140 sb4 lit3391; 47d57b 637->5448 d4811 sb9 lit3407; aceae3 409->6514 d6105 sb9 lit4473(%6==3). All ml3 be0.
- s101 down0.
- s102 down1: cfe942 5297->6558 d1261 sb7 lit4517. ml3 be0 globally unique.
- s103 down6: bf718a 1537->2800 d1263 sb7 lit759(%6==3); f690ea 1508->3648 d2140 sb8 lit1607; e55460 4227->4481 d254 sb5 lit2440; 1ff2b2 3901->5214 d1313 sb7 lit3173; a12092 6150->6392 d242 sb4 lit4351; 3a0b1e 2141->7938 d5797 sb9 lit5897. All ml3 be0.
- C0FFEE-FIRE down3: 45c366 2664->3442 d778 sb6 lit1401(%6==3) b4c7/b8 bb d0/f7 src%6==0 dst%6==4 src%8==0 dst%8==2 (FIRES); cb32d8 4225->4857 d632 sb6 lit2816 (silent sib); 5ba768 4685->7377 d2692 sb8 lit5336 (silent sib). All ml3 be0.
Discriminators tested (all FAIL as compact rule):
- seed: 100/102/103 miss, 101 hit, C0FFEE fires. No.
- size: all S41 same. No.
- trigger count: fire down3 (C0FFEE), miss down3/1/6, hit down0. s102 down1 == fire? No, fire down3. Count 1 fires? No (s102 miss). No.
- island_end%6: all 1. Necessary? Yes in sample, not sufficient (3 misses share it). Killed as sufficient. Upstream phase-independence (PHASE217.log 7/8 sizes fire all phases) kills necessity for upstream class.
- 4th-byte: fire c7/b8. Misses: a6/ea,38/d3,c8/03,73/30,c2/40,fe/69,f2/b1,a4/24,66/47,4f/65. No match in 10, but n=1 fire, overfit-risk. Spectrum sp217 fire b4 ec/77 (different), kills c7/b8 specificity.
- backext: all 0 (fire + 10 misses + sibs). No discrimination.
- lit1 / lit1%6==3: fire 1401%6==3. Misses with %6==3: s100 aceae3 lit4473, s103 bf718a lit759, yet no take. Killed.
- src%6==0&dst%6==4: fire matches. Misses: none of 10 match (s100 (0,2),(1,0),(1,4); s102 (5,0); s103 (1,4),(2,0),(3,5),(1,0),(0,2),(5,0)). Holds in repro sample BUT spectrum kill: sp219 91c632 6000->7480 d1480 matches yet no take (SPECTRUM.log). Killed.
- src%8==0: fire src2664%8==0. Misses: none src%8==0 (4,5,1,1,1,4,3,5,6,5). Holds in repro BUT spectrum kill: 6/20 cells have src%8==0, takes 0/6 (e.g. sp203 5e657c 2464->3721). Killed.
- sb6: fire d778 sb6. Misses: sb 4,9,9,7,7,8,5,7,4,9 (zero sb6). Holds in repro BUT spectrum kill: 4/20 cells have sb6 (sp200 d988, sp201 d850, sp215, sp219), takes 0/4. Killed. Also C0FFEE silent sib cb32d8 sb6 yet silent (within-sea kill).
- dist778: absent in 10 misses. Spectrum: 0/20 presence, yet sp217 flips without it (dist263). Necessity killed. Sufficiency already dead (no 778 to test, but sb6/dist-range kills cover).
- global uniqueness: s102 globally unique yet no take. Killed (COMPRAW6 carried).
- src side / short dists: d140/d242/d254 short yet no take. Killed.
Sharpest discriminator found:
- S38 class: S (T2 size vs gate). Perfect 4/4 vs 28/28. SOLVED.
- S41 class: NONE compact. Best repro-sample patterns (src0/dst4, src8==0, sb6) all killed by spectrum (1,6,4 counterexamples, zero takes among them). Within-C0FFEE sib comparison (fire 1 of 3, same sea/phase/shape) proves even fixed-sea+shape+phase insufficient to pick firing candidate without hash-state. Verdict: no single-feature discriminator survives; multi-feature conjunctions are single-case overfits (n=1 fire in repro, n=2 with spectrum incl upstream class).

## (b) determinism 10x (DETERM.log)
All 7 misses stable 10/10 both algos, verdict stable, sha stable:
s100/S38 e05 [8198]x10 e01 [8198]x10; s101/S38 same; s102/S38 same; s103/S38 same; s100/S41 e05 [8191]x10 e01 [8191]x10; s102/S41 same; s103/S41 same. Systematic misses, not flake.

## (c) seed spectrum 20 fresh S41 (SPECTRUM.log; seeds 200-219)
Rule pred: take iff down>0 (phase1 always S41); predV RAW if take else COMP (S41 discard).
Meas: flips (e05!=e01) 1/20 (5%). Rule verdict-hits 3/20 (15%), take-hits 3/20 (15%).
Breakdown: down0 cells 4 (202,204,217,218), flips 1/4 (217); down>0 cells 16, flips 0/16. Rule INVERTED (predicts 16 takes, gets 0; predicts 4 no-takes, gets 1 take).
Down-count dist: 0:4, 1:8, 2:4, 3:3, 7:1.
All no-take cells: e05 COMP 8191 T2 e05==e01 sha (T2 L11 lit8158 d0 fl0000 pattern; e.g. sp200 f5f47df2, sp201 7abde662...). Flip cell sp217: e05 RAW 8198 6762a815, e01 COMP 8191 fc2a7a19, take=1.
Pattern kills (present yet zero takes): src0/dst4 1/20 (sp219 91c632 6000->7480 d1480); src%8==0 6/20 (sp203,205,211,212,214,219); sb6 4/20 (sp200 d988, sp201 d850, sp215, sp219); lit1%6==3 3/20 (sp212,214,219); d778 0/20 (untested presence, but flip without it kills necessity).
sp217 flip autopsy (FLIP_AUTOPSY.log): downstream short-match census (dst>=2041, len>=3) ZERO. Only cnt2 3-mers: facb66 1067->1330 d263 ml3 be0 (both UPSTREAM <2000) + island AAA self. 4-mer pairs: only AAA. So take with NO downstream candidate. Necessity of R1 downstream condition DEAD.
Poison217 (POISON217.log): break any byte 1067/68/69 or 1330/31/32 -> e05 COMP 8191 e05==e01 take=0 (6/6 kill). Controls 1066/1070/1329/1333 retain take=1 (4/4). Proves upstream facb66 causality, exact 3-mer (same method as COMPRAW5 U1).
Phase217 (PHASE217.log): sp217 sea x S38-48 takes 7/8 (all except S38 gate-mask). S39 RAW vs COMP8193 take1; S40 RAW vs 8192 take1; S41 RAW vs 8191 take1; S42 COMP8193 vs 8190 take1 (+3); S46 8189 vs 8186 take1 (+3); S47 8188 vs 8185 take1 (+3); S48 8187 vs 8184 take1 (+3); S38 RAW vs RAW same take0 (both over gate, masks). Phases fired: 5,0,1,2,0,1,2 (all). Upstream trigger PHASE-INDEPENDENT. Cost +3B over T2 (vs downstream +9B), gate 8193 (S42 8190+3=8193 kept; S41 8191+3=8194>8193 RAW; S39 8193+3=8196 RAW).
UP census (UPCENSUS.log + UPDETAIL.log): UP pairs (dst<2000, ml3 be0 cnt2): 217 facb66 1067->1330 d263 sb5 (FIRES); 207 9d515b 405->1243 d838 sb6 (silent); 209 599cda 1111->1824 d713 sb6 (silent). UP→take 1/3. DOWN→take: C0FFEE 1/3 fires, all others 0 (COMPRAW6 0/10, spectrum 0/16+7? total DOWN no-take 26+? ). Position class neither necessary (217 UP fires, C0FFEE DOWN fires) nor sufficient (silent UP x2, silent DOWN x26+). 207/209 detail: silent UP b4 8c/70, b0/c9 vs fire ec/77; dists 838/713 vs 263; no sharp split.

## (d) domain verdict: CHAOS (hash-state sensitive, no compact rule)

Evidence: R1 fails both directions (0/16 sufficiency in spectrum down>0; 1 flip with zero downstream candidates kills necessity). Every single-feature rescue (phase, count, lit1, src/dst mod6/8, sb, dist value, 4th-byte, backext, global uniqueness, UP/DOWN class) killed by counterexample with zero takes among present (counts above) or by phase-independence (7/8) or by within-sea sib silence (C0FFEE 1/3, 207/209 UP silent). Determinism 7/7 stable proves systematic yet unpredictable from static bytes. Poison (C0FFEE downstream + 217 upstream) proves short-hash finder causality, so mechanism known but selection among identical-shape candidates depends on dynamic hash-table state (bucket overwrites/occupancy at parse time), not on static shape/position. Narrow VALID domain exists but useless: fixed-sea + fixed-candidate (C0FFEE 45c366 + phase1 predicts T3 attempt; 217 facb66 predicts +3B attempt any phase) — single-case, not a rule. Cross-sea general rule: NONE.
v3 hypothesis: e05 short-hash finder inserts every position into sized tables (hash_bits from total size per spec S5.7.d) and lazy takes the first short match whose bucket entry survives until parse reaches its dst; survival depends on intervening inserts (sea bytes) colliding in same bucket, hence sea-sensitive chaos with deterministic replay per input but no compact static predictor; upstream matches survive more often when fewer intervening inserts? No — 207/209 disprove earliness; survival is hash-value-specific (mer→bucket + collision chain), requiring exact hash functions + table sizes + insert/probe order to predict; phase %6 effect in C0FFEE is bucket-index phasing (island_end shifts parse offsets → shifts bucket occupancy at dst3442), sea-specific, not universal; upstream +3B vs downstream +9B cost difference reflects tok0 vs tok1 insertion point (upstream shortens tok0 literals, downstream splits tok1), both gated at 8193.

## Port-harness implication: MUST clone finder for byte-identity, MAY choose freely for correctness-only
MUST reproduce flips iff byte-identity claimed (S5.1/S5.2: heuristics+tie-breaks contract). How: exact finder clone — same short-hash widths/functions, same hash_bits(size) sizing, same insert/probe/evict order, same lazy costs (+5 dist? +4/+8 penalties? 7/39 thresholds per S5.8) and tie-breaks, same backward-extension (7B) and gate (enc<=8193 + per-block raw fallback + whole-input fallback). Any deviation changes which 3-mers survive → different takes → different bytes (still valid, but not Apple's). Upstream +3B and downstream +9B both must be costed byte-exact. MUST include vectors: C0FFEE S41R/S47C pair + diagonals, 217 UP S39-48 series (+3B kept/discarded), 207/209 silent UP+DOWN (no-take), S38 gate (8194>8193 RAW both algos), spectrum 20 (1 flip). Harness MUST gate on byte-compare vs Apple, never round-trip alone (all T2/T3/RAW decode match1; S5.2.b). MAY choose freely iff correctness-only (S5.9): any parse decodes (C13-C21 hold for T2/T3/RAW); label clearly, never as byte-identity ref. Decoder: no change (all forms valid per S3/S4).

## Artifacts
compraw7_enc.c, compraw7_enc, c7lib.py, scan_repro.py/log, run32.py/log/JSON, autopsy.py/log, determ.py/log, spectrum.py/log, flip_autopsy.py/log, poison217.py/log, phase217.py/log, upcensus.py/log, updetail.py/log, COMPRAW7.md, work/ (32+20+8+11+... .bin/.lz + det10x).

## Unresolved
1. Hash functions/widths/table sizes/insert order (need identifiers or brute-force finder clone search; short-hash widths still open from COMPRAW5 U2).
2. Lazy cost formula + tie-breaks for upstream (+3B) vs downstream (+9B) takes (token dumps exist for T2 baseline; T3 attempt bytes unobserved when discarded — need kept-T3 dumps for upstream class: sp217 S42/S46-48 e05 COMP8193/89/88/87 are kept upstream-T3? Dump toks/lens/dist to pin +3B breakdown).
3. Why C0FFEE fires earliest DOWN (3442) but 207/209 fire none (bucket survival model unproven; needs finder instrumentation or transplant: move facb66/45c366 contexts into silent seas @ same absolute positions to isolate mer-value vs position vs sea-state).
4. Gate exact form for +3B class (8190+3=8193 kept observed; 8191+3=8194 RAW inferred; no 8194 kept; same open as COMPRAW5 U3 but +3B variant).
5. Min9-fresh scope (COMPRAW5 U4 carried): len3 fresh taken both UP/DOWN, but tok0 m0>=? Needs initial-len3..8 test (not run here).

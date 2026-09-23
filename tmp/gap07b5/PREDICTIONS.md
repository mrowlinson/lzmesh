# B5 PREDICTIONS DECK — gap07b5-FRESH — committed BEFORE probes
Style: terse fragments. Depth max. All preds falsifiable via block walk + footer + MOK.
Date: 2026-09-16. Leg: host27 only (single-build; XBLD3 owns cross-build).
Selectors: E00=0xE00 L0 lit-only, E01=0xE01 L1 fast, E05=0xE05 L5 full-lazy, E09=0xE09 L9 full+1.
Harness: own ctypes dlopen /usr/lib/libcompression.dylib, NULL scratch, enc+dec+MOK per cell.
Parser: own S2.8 walk (00 raw 5+u32, 01 comp footer_off+10, FF end). Footer S2.5 counts.
MOK: dec_len==in_len AND dec_bytes==in_bytes. Pred MOK=PASS all cells (Apple round-trip).
Budget base (S5.4): B0=0x4000=16384, double, cap 0xf3f0=62448. Spend=lit+lenbytes+1+5*newdist.
Caps: TOK<0x4000, LEN<0x4000 gating stop-recompute; reject if (len+lit+tok+5*dist)/16>0xf40.
39-rule (S5.8.3): match>39 take-immediately. Backext≤7. 0x4000=16384 token/len caps.
Inputs programmatic only (no file reads). PRNG: xorshift64(seed) deterministic.
Constructors:
- RUN(n,ch): ch*n. PER8(n): (ABCDEFGH)*n truncated. PER3/4/16/64 similar.
- Ux(n,alpha,seed): xorshift bytes mod alpha (values 0..alpha-1). U3 alpha=3, U256 alpha=256.
- Sx(n,seed,skew): skewed: 90% 0x41 else xorshift%256 (S256-skew). SText: synthetic text frag.
- TEXT(n): repeat "the quick brown fox jumps over the lazy dog. " truncated. Own creation.
- PREFIX+TRAIL(p,t): prefix bytes + trail bytes. Trail types: U256-trail, RUN-trail, ZERO-trail.
- T1=raw size block0. T2=cumulative raw size block0+block1. Trail=tail bytes after last split.
- Spend measured via footer counts? No — spend needs per-token lit/len/newdist. Proxy: footer
  tok/len/lit/dist counts + block raw size. Exact spend needs tokdump (B2 tooling, not here).
  So spend±30 cells use count-proxy + raw-size fit, flagged PROXY. Full spend needs B2.
- T-formula: T(n) split predictor. Sparse-fit: few (prefix,total) points → linear/budget fit.
- C9SBE: L9 single-block-encode dynamic? Operational: rem=remaining bytes at decision, max=max
  match len seen. Pred rule: take-all iff rem>39 AND max>=0x4000? Test grid.
- T1SRCE: T1 source? Operational: first-split cause: budget-spent vs caps-FAIL vs 39-take.
  Caps-FAIL side: which cap (TOK vs LEN) fires first on noisy large inputs.
- L9-dynamic: L9 vs L5 divergence (full-search at +1, hash 2^21 vs 2^18).

## W1 trail bisection (61,70] — 12 cells — prefix fixed, trail len sweep
Carrier: PREFIX=TEXT(20000) E05. TRAIL=U256(trail,seed=0xB5). Total=20000+trail.
Rationale: tail-COMPRAW threshold suspected in (61,70]. Flip = last-block type or nblocks change.
Pred basis: S5.3 step4 whole-input-raw fallback + S5.4 budget tail. Guess flip at 64/65 (cache-line?
Huffman header 73 nearby, minus footer 10 ≈63). So ≤64 one way, ≥65 other.
- B5-001 trail=60: pred nblocks=2? last=COMP? T1≈9500? MOK PASS. Control low.
- B5-002 trail=61: pred same as 60. No flip yet. nblocks same, last COMP.
- B5-003 trail=62: pred same. No flip.
- B5-004 trail=63: pred same. No flip.
- B5-005 trail=64: pred same. Boundary low side. If flip at 64/65, this last low.
- B5-006 trail=65: pred FLIP vs 64: nblocks +1 OR last-block RAW vs COMP. T-tail changes >1B.
- B5-007 trail=66: pred same as 65 (high side stable).
- B5-008 trail=67: pred high side stable.
- B5-009 trail=68: pred high side stable.
- B5-010 trail=69: pred high side stable.
- B5-011 trail=70: pred high side stable. Interval top inclusive.
- B5-012 trail=71: pred same as 70. Control high (outside interval, no second flip).
All W1: pred MOK PASS. Pred T1 stable ±0 across 60..71 (prefix-causal S2.9b, same prefix+total-size?
Total-size varies 20060..20071, hash_bits same (S5.7d hb=floor(log2(size+1))+5, all <16K? No 20K>16K
hb=?? 20060→hb=? floor(log2(20061))=14 +5=19→clamp 18 L5. All same hb, so T1 stable). Pred T1≈9500±2000.

## W2 U3 census at T2 boundary — 8 cells
Carrier: U3(n,seed) E05. T2≈31500 (9500+22000 per S5.4e). Sweep n around T2.
Pred: avg-match puzzle: U3 avg match len? U3 alphabet 3, random, matches rare short. Guess avg
match len ≈10-12 (just above min-useful 9), tok count high, newdist frac high (~0.8?), lit/run?
Counts via footer. Census cells:
- B5-013 U3 n=28000 seed=1: pred nblocks=2? T1≈9500, T2=n (2nd block tail)? tok0≈? 800-1500?
  len0≈? lit0≈? dist0≈? MOK PASS. Avg-match proxy = (raw-lit)/tok ≈? 8-15.
- B5-014 U3 n=30000 seed=1: pred nblocks=2, T1 same as 013 ±0 (prefix-causal), T2=n. Counts scale.
- B5-015 U3 n=31500 seed=1: pred nblocks=2, boundary exact? Maybe 2 vs 3 flip near here.
- B5-016 U3 n=33000 seed=1: pred nblocks=2 or 3? Pred 2 (2nd block budget 32768 covers).
- B5-017 U3 n=35000 seed=1: pred nblocks=3? 2nd budget spent? Flip to 3.
- B5-018 U3 n=31500 seed=2: pred same nblocks as 015, different counts (seed varies matches).
- B5-019 U3 n=31500 seed=3: pred same nblocks, counts vary. Census variance.
- B5-020 U3 n=60000 seed=1: pred nblocks=3, T1/T2 stable vs 013-017 (prefix-causal). Avg-match
  stable across blocks ±20%.
All: pred MOK PASS. Pred U3 puzzle: avg-match ≈10-12, NOT large (no long runs in uniform).

## W3 cap-reachability — 8 cells — can TOK/LEN hit 0x4000?
Method: noisy large inputs, tight-budget carriers E00/E01 per B1 hint + E05/E09.
E00 lit-only: tok? Level0 no match finding (S5.7c). So tok count? Lit-only blocks: how cut?
Budget still applies? With no matches, tokens? Possibly 1 term token per block? So TOK cap
unreachable via E00. E01 fast path: single hash, no lazy. More tokens? E05 full. Largest tok
likely E05/E09 on noisy medium-compress data (many short matches).
Cells:
- B5-021 U256(200000,seed=7) E05: pred nblocks≥3, each tok<4000, len<4000. Caps NOT reached.
  Reason: incompressible → raw fallback, tok small (1 term?). MOK PASS.
- B5-022 U256(200000,seed=7) E00: pred all RAW? nblocks? tok=1? Caps NOT reached. MOK PASS.
- B5-023 U8(200000,seed=7) E05 (alpha=8, noisy but some matches): pred tok per block 2000-6000?
  Caps MAYBE reached? Pred NOT reached (still <16384). MOK PASS.
- B5-024 U4(200000,seed=7) E05: pred tok higher, 4000-8000? Still <16384. NOT reached. MOK PASS.
- B5-025 U3(200000,seed=7) E05: pred tok highest among U*, 6000-12000? Still <16384. NOT reached.
- B5-026 TEXT(200000) E05: pred tok 3000-8000? NOT reached. MOK PASS.
- B5-027 U3(1000000,seed=7) E05: pred nblocks≈? 1M/53K≈19 blocks. Max tok across blocks <16384?
  Pred NOT reached even at 1M. Caps unreachable in practice. MOK PASS.
- B5-028 U3(1000000,seed=7) E09: pred same as 027, tok similar ±10%? L9 finds more/longer matches,
  tok maybe fewer (longer matches cover more). Caps NOT reached. MOK PASS.
Overall W3 pred: caps UNREACHABLE via natural inputs; need crafted 0x4000-token blocks (B1 hunt).
If any cell hits tok≥16000 or len≥16000, pred FAIL → cap-reachable, record which.

## W4 T-formula sparse-fit + spend±30 — 10 cells
T-formula guess: T1 = f(prefix compressibility)? Sparse-fit: measure T1 on 5 carriers, fit
T1 ≈ budget / (1 - ratio)? Or T1 ≈ B0 / spend-per-raw-byte? Spend-per-raw-byte = total_spend /
raw_size. For random-alpha, spend/byte ≈? For TEXT ratio ~0.5, T1≈? For RUN ratio ~0.001, T1 huge.
Cells: fixed total 100000, vary carrier, measure T1 (block0 raw), footer counts block0.
- B5-029 RUN(100000,'A') E05: pred nblocks=1? T1=100000 (single block, budget covers). tok=1?
  lit=1? len=5? dist=0? (like S3.13 scaled). Spend proxy = lit+len+tok+5*dist =1+5+1+0=7.
  Spend/raw =7/100000≈0.00007. T-formula: T1=total (capped by input). MOK PASS.
- B5-030 PER8(100000) E05: pred nblocks=1, T1=100000. tok small (1-10?), lit=8? Spend small.
  MOK PASS.
- B5-031 TEXT(100000) E05: pred nblocks≥2, T1≈9500±3000. tok0≈500-1500? Spend proxy?
  spend±30: pred block0 spend-proxy = tok+lit+len+5*dist ≈ B0 ±2000? (budget 16384, but proxy
  ≠ true spend; true spend = sum per-token lit+lenbytes+1+5*newdist, proxy overcounts? Flag PROXY).
  For tighten: pred |proxy - 16384| < 4000? Loose. True spend±30 needs B2 tokdump. Record proxy.
- B5-032 U8(100000,seed=11) E05: pred T1≈8000-12000? nblocks≥3? MOK PASS.
- B5-033 U256(100000,seed=11) E05: pred mostly RAW? T1≈? Raw block size ≈? Budget? Or fallback?
  Pred nblocks≥2, block0 maybe COMP attempt then RAW? Type? Pred block0 RAW (incompressible).
  T1≈16384? (budget as raw size for lit-only? Guess). MOK PASS.
- B5-034 TEXT(100000) E05 seed-variant? TEXT deterministic, so use STEXT skewed: S256(100000,seed=11)
  E05: pred T1 between RUN and U256, ≈12000-20000? MOK PASS.
- B5-035 TEXT(50000) E05: pred T1 same as 031 ±0 (prefix-causal, same prefix 50K? 031 prefix 100K,
  first 50K same? Yes TEXT repeat deterministic, prefix same. So T1 identical). Tests prefix-causal.
- B5-036 TEXT(100000) E09: pred T1 same as 031 ±2000? L9 finds better matches, spend/byte lower,
  T1 maybe larger (+10-30%)? Pred T1_L9 ≥ T1_L5. MOK PASS.
- B5-037 U3(100000,seed=11) E05: pred T1≈9000-13000? MOK PASS.
- B5-038 U3(100000,seed=11) E09: pred T1 ≥ 037 T1 (L9 better). MOK PASS.
Spend±30 tighten: for 031/036 pair, pred |spend_L9 - spend_L5| < 500? (proxy). True ±30 deferred
to B2 tokdump. Record PROXY-ONLY, unresolved if proxy variance >1000.

## W5 RUN/PER8 T1-loc — 8 cells
Goal: locate T1 (first split) for highly compressible inputs. Pred single-block up to large n,
then splits at budget-exhaustion? Or at MAX? RUN example single-block 16M (S3.13). So T1 huge.
- B5-039 RUN(50000,'A') E05: pred nblocks=1, T1=50000. MOK PASS.
- B5-040 RUN(200000,'A') E05: pred nblocks=1, T1=200000. MOK PASS.
- B5-041 RUN(1000000,'A') E05: pred nblocks=1, T1=1000000. MOK PASS. (S3.13 proves 16M single.)
- B5-042 PER8(50000) E05: pred nblocks=1, T1=50000. MOK PASS.
- B5-043 PER8(200000) E05: pred nblocks=1, T1=200000. MOK PASS.
- B5-044 PER8(1000000) E05: pred nblocks=1, T1=1000000. MOK PASS.
- B5-045 PER3(200000) E05 (period 3 "ABC"*): pred nblocks=1? Or splits? Period 3 distance 3,
  matches len? Min-useful 9, period 3 still matches (distance 3, len long). Pred single-block.
- B5-046 RUN(50000,'A')+U256(5000) tail (mixed): pred nblocks≥2? T1? RUN prefix + random tail:
  does T1 stay in RUN region or extend? Pred T1≈50000+? Tail incompressible forces split near
  50000? Pred T1=50000±5000? Tests RUN T1-loc with tail. MOK PASS.

## W6 U256-bound — 6 cells — bound on U256 block handling
U256 incompressible. Pred: Apple emits RAW blocks (per-block fallback S5.3.3 + whole-input fallback
S5.3.4). Bound: raw block size? Budget? Or MAX? Or single whole-input raw?
S2.9c steady-state 53K is for random-alphabet COMPRESSED blocks. For incompressible, raw sizes?
Guess raw sizes follow budget too (parse until budget spent, attempt COMP, fail, emit RAW for same
region). So raw T1≈B0=16384? Or ≈9500 (like COMP)? Need cells.
- B5-047 U256(5000,seed=21) E05: pred nblocks=1 RAW? Total output =5000+6=5006 (S2.7b +6)?
  Or COMP attempt fails → single RAW + FF. Pred 1 RAW, T1=5000. MOK PASS.
- B5-048 U256(20000,seed=21) E05: pred nblocks=? If T1≈16384, then 2 blocks: RAW(16384)+RAW(3616)?
  Or single RAW(20000)? Whole-input fallback (step4) vs per-block? If per-block RAW, 2 blocks.
  Pred 2 RAW. T1≈16384±4000? MOK PASS.
- B5-049 U256(100000,seed=21) E05: pred nblocks≈100000/16384≈6-7 RAW? Or fewer larger RAWs (budget
  doubles: 16K,32K,62K...)? If budget doubles, raw sizes grow: 16K,32K,51K? nblocks≈3? Pred 3-7
  RAW, T1≈16384. MOK PASS. U256-bound = first-raw-size ≈B0.
- B5-050 U256(100000,seed=21) E00: pred same as 049? L0 lit-only, also RAW? Pred same nblocks ±1.
- B5-051 U256(1000,seed=21) E05: pred 1 RAW, T1=1000. Small control. MOK PASS.
- B5-052 U256(100000,seed=22) E05 (seed variant): pred same nblocks as 049, T1 same ±0? Or seed
  varies matches (none found, all RAW) so identical? Pred identical block sizes (deterministic,
  no matches, seed irrelevant). Tests U256-bound seed-invariance. MOK PASS.

## W7 S256-skew/text-cuts — 8 cells
S256 skewed (90% 'A'): compressible via Huffman (lit) + matches (runs of 'A'). Text-cuts: block
cuts on TEXT. Pred cuts at budget, T1≈9500-15000?
- B5-053 S256(50000,seed=31) E05: pred nblocks≥2, T1≈10000-18000? Block0 COMP (skew compresses).
  tok0≈? MOK PASS.
- B5-054 S256(50000,seed=32) E05: pred T1 same as 053 ±3000? Seed varies, T1 roughly stable?
  Tests skew variance. MOK PASS.
- B5-055 TEXT(50000) E05: pred nblocks≥2, T1≈9000-13000? COMP blocks. MOK PASS. Text-cut T1.
- B5-056 TEXT(100000) E05: pred T1 same as 055 ±0 (prefix-causal). T2≈T1+22000±5000? MOK PASS.
- B5-057 TEXT(200000) E05: pred T1/T2 same as 056 (prefix-causal). nblocks≈200000/53000≈4? MOK PASS.
- B5-058 TEXT(50000) E09: pred T1 ≥ 055 T1? L9 better compression, larger raw per budget? Pred
  +0-30%. MOK PASS.
- B5-059 S256(100000,seed=31) E05: pred T1 same as 053 ±0 (prefix-causal, same seed prefix).
  Tests S256 prefix-causal. MOK PASS.
- B5-060 TEXT(50000)+U256(1000) tail: pred T1 same as 055 (prefix-causal, prefix same 50K? No,
  total differs, but prefix 50K same, T1 determined by prefix only → same). Tests text-cut
  stability with tail. MOK PASS.

## W8 C9SBE-U4 dynamic rem>39 AND max>=0x4000 — 8 cells
Operational: at parse pos with rem bytes left in block-budget? Or in input? And max match len?
Rule guess: if rem>39 AND max>=0x4000 (16384), take long match / extend block? Else different?
Need crafts: inputs where max match length controllable (long repeat at distance D) and rem
controllable (input size - pos). Simplify: prefix TEXT(20000) + long RUN tail of len L at distance?
Actually max match = longest match found at pos. To get max≥0x4000, need 16K+ repeat. Craft:
A=RUN(20000,'X') + B=RUN(20000,'X')? At pos 20000, max match =20000 (≥0x4000). Rem = remaining.
Vary rem around 39 and max around 0x4000 via tail lengths.
Cells (E09, since C9 = level 9?):
- B5-061 prefix RUN(20000,'X') + tail RUN(30,'X'): total 20030. At split decision near end,
  rem≈30 (≤39), max≈20000 (≥0x4000). Pred: condition FALSE (rem≤39) → behavior A (e.g., terminate
  block normally, 1 block?). Pred nblocks=1. MOK PASS.
- B5-062 prefix RUN(20000,'X') + tail RUN(39,'X'): rem=39 (boundary, >39? No, =39 FALSE).
  Pred same as 061 (FALSE side). nblocks=1.
- B5-063 prefix RUN(20000,'X') + tail RUN(40,'X'): rem=40 (TRUE rem>39, max≥0x4000 TRUE) → TRUE.
  Pred behavior B (different? Maybe extra block? Or different tok? Pred nblocks still 1 but counts
  differ? Or T1 shifts? For RUN, hard to see. Alternative: use TEXT prefix to force splits.
  Flag: RUN may mask effect. Record counts; if identical to 062, rule not visible on RUN, mark
  NEED-TEXT-CARRIER, unresolved.
- B5-064 prefix RUN(20000,'X') + tail RUN(100,'X'): rem=100 TRUE. Pred same as 063 (TRUE stable).
- B5-065 prefix RUN(16000,'Y') + tail RUN(100,'Y'): max≈16000 (<0x4000=16384 FALSE), rem=100 TRUE.
  Pred condition FALSE (max side) → behavior A (like 061). Tests max threshold low side.
- B5-066 prefix RUN(16383,'Y') + tail RUN(100,'Y'): max≈16383 (<16384 FALSE, boundary-1).
  Pred FALSE side. nblocks=1.
- B5-067 prefix RUN(16384,'Y') + tail RUN(100,'Y'): max≈16384 (≥ TRUE, boundary). rem TRUE → TRUE.
  Pred TRUE side (flip vs 066). If flip visible, max threshold confirmed at 0x4000.
- B5-068 prefix RUN(17000,'Y') + tail RUN(100,'Y'): max TRUE, rem TRUE → TRUE stable. Pred same as 067.
All MOK PASS. If RUN masks (all single-block identical except size), follow-up with TEXT carrier
in W10? Record as limitation. Pred: at least rem 39/40 pair shows count or size delta? Guess
delta in enc size ±5B? Or tok count ±1? State pred: enc_size(063)-enc_size(062) ≠ 1 (nonlinear)?
Actually tail +1B RUN should add ~0B (run extends)? Hmm. For RUN, enc size nearly constant (27B
for 16M). So +1B tail adds 0B. So rem effect invisible. Better carrier: TEXT. But keep RUN for
max control; record negative result as evidence that C9SBE dynamic not visible on RUN, need text.
Mark W8 as PROBE-LIMITATION if all single-block.

## W9 token-tail-rejoin — 6 cells — does tail rejoin tokens?
Operational: token-tail = last tokens of block? Rejoin = next block continues token chain? Or
encoder re-joins tail literals into next block? Test: inputs where block boundary falls inside
match/literal run; does next block start fresh or rejoin? Via counts + raw sizes?
Simpler: measure T1 stability when tail extends by 1B (does T1 shift by 1 (rejoin/slide) or stay
(prefix-causal)?). S2.9b says prefix-causal: same prefix → same leading blocks. So tail extension
should NOT shift T1 (no rejoin). Pred: T1 stable.
- B5-069 TEXT(30000) E05: baseline T1_a. Pred T1_a≈9500.
- B5-070 TEXT(30001) E05 (one more byte): pred T1 same as 069 ±0 (no rejoin shift). If T1 shifts
  by 1, rejoin TRUE (pred FAIL). MOK PASS.
- B5-071 TEXT(30000)+extra 'X' at end (different byte): pred T1 same as 069 (prefix same? No,
  prefix 30000 same, total differs by 1, last byte differs but after T1? T1≈9500 <<30000, so T1
  determined by first ~9500+budget, unaffected by tail byte. Pred stable). MOK PASS.
- B5-072 U3(30000,seed=41) E05 baseline.
- B5-073 U3(30001,seed=41) E05 (same seed, one more byte; prefix same? xorshift sequence prefix
  same for first 30000? Yes if generated sequentially. Pred T1 stable). MOK PASS.
- B5-074 U3(30000,seed=41)+flip last byte: pred T1 stable. MOK PASS.
Overall pred: NO rejoin shift; T1 stable (prefix-causal holds). If any shift, record as rejoin
evidence, unresolved.

## W10 T1SRCE caps-FAIL side + 39-rationale + L9-dynamic — 10 cells
Caps-FAIL side: when caps gate fails (tok≥0x4000 or len≥0x4000), which side? Stop-recompute halts?
Or block rejected? Since W3 pred caps unreachable, force via E00 tight-budget? Or via many-small-
token input? Alternative: craft pathological: alternating bytes to force many tokens? U2 alpha=2?
Or level0? Actually to maximize tok count per raw byte, want many short matches (len 9) + many
literals? Each token covers lit_run + match_len. Min coverage per token? lit 0 + match 9 =9 bytes?
So tok per raw ≈1/9. To hit 16384 tok, need raw ≈147456 bytes per block. But budget 16384 with
spend per token ≥1 (lit0+len0+1) → max tok per block ≈16384 (if spend 1 each). So cap reachable
if avg spend ≈1? Spend=lit+lenbytes+1 (+5 if newdist). Min spend 1 (lit0, no escape, rep). So need
many rep matches with 0 lit, short len (no escape). Possible? Rep matches reuse distance, no newdist
cost. So craft repeating pattern with same distance (e.g., PER64?) to get many rep tokens? PER64
period 64: matches distance 64, rep? After first newdist, rest rep0? Len? Long matches, few tokens.
To get many tokens, need short matches (len 9-15) with same distance? Craft: random-ish with
periodic short matches? Hard. Try U3 large + E05? Or E01 (no lazy, takes short matches greedily,
more tokens)? E01 may produce more tokens than E05 (no lazy merging)? So caps-FAIL side test via E01.
39-rationale: why 39? Guess: cost of lazy eval (looking at +1/+2) exceeds benefit when match>39?
Or 39 = budget-related? Or 39+? Test: crafts where best match len =38/39/40 at pos, with better
match at +1. Does 39 take immediately (ignore +1) while 38 looks ahead? Via enc-size or block-count
delta? Need discriminatingTrap: pos0 match len L at dist D (newdist cost), pos+1 match longer.
If L>39, take pos0 (ignore +1). If L≤39, consider +1. Observe via output bytes difference?
Simplify: measure enc size for L=38/39/40/41 with +1 better match; pred discontinuity at 39/40.
L9-dynamic: L9 vs L5 on same inputs; L9 full-search at +1 vs single-probe. Pred L9 finds longer/better
+1 matches, fewer tokens? Or different T1?
Cells:
- B5-075 U3(500000,seed=51) E01: pred tok per block higher than E05? Max tok? Pred <16384 (FAIL side
  not hit). Record max tok/len across blocks. MOK PASS. Caps-FAIL side: NOT reached.
- B5-076 U3(500000,seed=51) E05: pred tok fewer than 075 (lazy merges)? Max tok <16384. MOK PASS.
- B5-077 U2(200000,seed=51) E01 (alpha=2, denser matches, more tokens?): pred max tok? Maybe highest.
  Pred still <16384? Or MAYBE hit? Pred <16384 (conservative). If hit, record FAIL side (TOK vs LEN
  which first?). MOK PASS.
- B5-078 U2(200000,seed=51) E05: pred fewer tok than 077. MOK PASS.
- B5-079 39-trap L=38: construct: prefix TEXT(10000) + match38 at pos + better match at +1.
  Construction: need deterministic trap. Simpler operational: A='A'*38 at dist 1000 + B='B'*50 at
  pos+1 dist 1000? Hmm complex. Use synthetic: base = U256(10000,seed=61) then plant: at pos p=10000,
  copy 38B from p-1000; at p+1, copy 60B from p+1-2000 (longer, different dist). Then tail U256(5000).
  Total ≈15000+? Pred: L=38 ≤39 → lazy considers +1, takes +1 (longer). Evidence: enc size? Or block
  counts? Hard without tokdump. Proxy: enc size vs L=40 variant differs? Pred enc(079) ≠ enc(081)?
  Record enc sizes. MOK PASS. Flag PROXY-NEEDS-TOKDU­MP.
- B5-080 39-trap L=39: same but 39B at p. Pred: ≤39 → still looks ahead, takes +1. Same as 079?
- B5-081 39-trap L=40: same but 40B at p. Pred: >39 → take immediately, ignore +1. Enc differs from
  079/080. Discontinuity at 39/40. MOK PASS.
- B5-082 39-trap L=41: same but 41B. Pred same as 081 (take immediate). Stable high side.
- B5-083 L9-dynamic: TEXT(100000) E05 vs E09 byte-compare. Pred: bytes DIFFER (different parse),
  both decode MOK. Pred enc09_size ≤ enc05_size (L9 better ratio). Pred T1_09 ≥ T1_05? Record.
- B5-084 L9-dynamic U3: U3(100000,seed=61) E05 vs E09. Pred bytes differ, enc09 ≤ enc05. MOK PASS
  both. Record T1s, counts.
Overall W10 preds: caps FAIL side NOT reached (need B1 crafted blocks); 39 discontinuity at 39/40
visible as enc-size step (proxy); L9 dynamic visible as byte-diff + size improvement.

## Global preds
- All 84 MOK PASS. Any MOK FAIL = Apple bug or harness bug, STOP + report.
- Prefix-causal holds everywhere tested (W1/W4/W7/W9): T1 stable when prefix same + hb same.
- Caps unreachable naturally (W3/W10). If reached, record side.
- Trail flip in (61,70] at 64/65 (W1). If no flip, threshold elsewhere or no such threshold → unresolved.
- 39 discontinuity at 39/40 (W8-rem/W10). If smooth, 39-rule not visible via these proxies → unresolved, needs tokdump/B2.
- L9 dynamic: L9≠L5 bytes, L9 smaller (W4/W7/W10). If identical, L9-dynamic not triggered on those inputs → unresolved.
- Spend±30: PROXY-ONLY (footer counts, not true per-token spend). True tighten needs B2 tokdump.
  Record proxy, mark unresolved for true spend.
- T-formula: sparse-fit T1 vs carrier compressibility. Fit after data. Pred T1_RUN=total,
  T1_TEXT≈9500, T1_U256≈16384RAW, T1_U3≈10000, T1_S256≈14000. Fit line after.

## Cell count
W1 12 + W2 8 + W3 8 + W4 10 + W5 8 + W6 6 + W7 8 + W8 8 + W9 6 + W10 10 = 84 ≥70. OK.
Decode+MOK every cell. Every claim pred=meas + bytes + transcript (see GAP07B5.md + logs/).

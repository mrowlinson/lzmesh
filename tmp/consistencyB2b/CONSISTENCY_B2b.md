# CONSISTENCY B2b — black-box findings cross-check (eighth)

Scope: shared numeric claims across present sibling finding files.
Priority: match-choice rules, level decisions, header/meta values, scratch layout, fallback trigger, tie rules, batch sizes, ib range, Kraft/enforcement verdicts.
Method: per-file values listed; verdict AGREE/CONFLICT/SINGLETON.

## File presence
Base: LZMESH-cleanroom/tmp/ (LZMESH/tmp/ probes: no such files, nothing read).
- tmp/distcost/DISTCOST.md: PRESENT
- tmp/levelparse/LEVELPARSE.md: PRESENT

### LEVELPARSE (L1/L5/L9; MEASURED unless noted)
- L1 framing 44/44 exact; degenerate exact; run thresh 21 stored/22 comp; dec_scratch 65536 all; enc_scratch E00 323468 E01 1372044 E05 1388428 E09 8728460; E09-E05=7340032=(2^21-2^18)x4 INFERRED tables; E05-E01=16384 OPEN.
- L2 replay exact; terminator clamp to block_start+dec_size; suffix-lane payload=suffix+1+zeros (S5.6.b zero-pad FALSE for suffix); C13 after literals.
- L3 L1 no-lazy CONFIRMED 13 traps (L1 p9@far, L5 q20-100@near); L9==L5 all 15; gap48F/49T/50F non-monotonic OPEN.
- L4 rep0 2B both; rep-first both; L1 hash min6 vs L5 min3 (miss 3-5 new); L1 rep0-only vs L5 rep0/1/2, neither rep3 (to 40); rep1-as-rep min4 (L5), 3 via hash; S3.9.c min9 CONTRADICTED (fresh 6,7,8 taken both; L5 3-5).
- L5 L9+1-full NO EVIDENCE 0/150+; tables 2^18/2^21 CONFIRMED (scratch+prefix-break 16383/32767/65535 L9-only); hash_bits SUPPORTED; far-find to 5MB both.
- L6 verdicts: L0 SUPPORTED (ratio OPEN); L1 CONFIRMED; L5 CONFIRMED exc count-3; L9 SPLIT.
- tmp/metaedge/METAEDGE.md: PRESENT

### METAEDGE (0xE05 meta/Huffman; MEASURED unless noted)
- M1 scratch 65536/1388428; framing walk exact 29/29; 37 COMP+5 RAW; C1,C2,C4-C7 37/37; 68 HUFFMAN headers (21 blocks).
- M2 lane index S3.3 parses 31/31; ib observed 1..12; 6 blocks region 0.
- M3 meta Kraft==1 exact 68/68; k10==1024; main Kraft==1 68/68; main max hits 10 (3 headers).
- M4 S3.8.d pair rule CONFIRMED 12/12 (in-use 3..7, +0); in-use=0 unobserved, encoder-dead INFERRED; forged all-0 rejects M8/M9.
- M5 meta max 5/748 vals (enc-limit-5 HOLDS); 6/7 acceptance OPEN; gb pc 1..32, zero 0/68; forged gb=0/+1/-1 group all reject (S3.8.a CONFIRMED).
- M6 used=8xpc EXACT (alternatives fail replay).
- M7 packed/sym/suffix start lane 0 CONFIRMED (29/29 vs fails otherwise).
- M8 mutations: trunc->0; meta-Kraft-break->0; RAW-payload flip->silent corrupt; lane0-last-bit flip->identical output (unread zero pad, S5.6.b consistent).
- M9 F1 block-end clamp REQUIRED (11 blocks, all last-token 2->0); F2 tiny bitstreams=suffix for RAW/REPEAT dists (suffix pass unconditional); F3 lane-tail pad unread.
- M10 OPEN: meta 6/7 accept; +1 pair choice; ib bound 23 (obs max 12); single-build.
- tmp/scratchmap/SCRATCHMAP.md: PRESENT

### SCRATCHMAP (decoder scratch; MEASURED unless noted)
- S1 scratch 65536/1388428; x5=0xe05; SYMBOL dec_buf @__TEXT+24036, msh_dec @+42016; lldb==harness identical.
- S2 layout dist_u32/dist_sym/len/lit/tok 16/16; widths 4/1/1/1/1; 32B rounding; 0-count->0B (dist/len); lit0 unobserved OPEN-1.
- S3 table window 2576B at S 8/8; 0-HUFFMAN window untouched (suffix writes nothing); [S,S+2064) LUT + 512B lengths+symbols of LAST HUFFMAN sub (S3.6 order); Kraft==1 8/8 (max 5..9); LUT 2^maxlen u16 bit-reversed 0/32 disagree x2; stale reuse; LUT obs 128..1024B (max 6..9); cap 2064=2048+16; maxlen-10 unproduced OPEN-2; 16B slack OPEN-3; sym order OPEN-4.
- S4 enforce r32(4dc)+r32(dc)+r32(lc)+r32(litc)+r32(tc)+2576<=65536 byte-exact flips both modes (10416/17, 10472/73); +2576 unconditional; order layout->copy->replay INFERRED; S5.4.d OPEN-5.
- S5 multi-block overlays from 0, last-writer-wins.
- S6 S4.2.e whole PROVEN.
- tmp/s34exact/S34EXACT.md: PRESENT

### S34EXACT (step-4 fallback; MEASURED unless noted)
- X1 trigger: discard iff sum(block_lens)>input (strict, excl ff) <=> ENC>input+1; kept iff sum<=input. S5.3-step-4 CONFIRMED modulo ff accounting.
- X2 kept max D=+1 (43 e00 +30 each others; 3-block R+R+C +1); discarded min loop +2 INFERRED probe; no kept >=+2; ENC>=IN and ENC>IN rules FALSIFIED; CONFIRMED discard iff ENC>=IN+2.
- X3 vs input+6 FALSIFIED; vs first-block-raw FALSIFIED; single-raw IN+6 exact, payload identical.
- X4 per-block keep comp iff bl<ds+5 (S>=-4); S=-3 kept obs; step-4 fires +2/+9/+14/+11/+16/+21; single max kept D=+1 run22.
- X5 level-independent (flip pairs identical all 4 selectors).
- X6 walk 68 cases 0 fails; degenerates match; run21/22 all levels.
- X7 OPEN: S=-4 unobs; with-matches levels; 4-block; code shape; R+C+R +1.
- tmp/tiebreak/TIEBREAK.md: PRESENT

### TIEBREAK (0xE05 ties; MEASURED unless noted)
- T1 walk MATCH all; scratch 65536/1388428; 21 RAW/22 COMP; periods sym exact (sb0 EMPTY; sb1 syms match S3.11); same-sym lattice confirmed.
- T2 suffix widths CONTRADICT S3.11.a: encoder writes sb+1 bits s>=1 (suffix+leading-1 LSB-first), 0 bits s=0; decoder read width OPEN.
- T3 terminator len2 rep0 CONFIRMED; overrun-by-2 decodes OK -> decoder clamps.
- T4 same-pos two-new tie: NO TIE OCCURS; far never taken even +26 @equal cost; single-slot most-recent-only INFERRED; deterministic.
- T5 lazy p-vs-p+1: exact gain tie -> CURRENT (stay); strictly-greater to skip; 3/3 + controls; first-found beats smallest-dist.
- T6 fresh threshold L>=7 take / L<=6 skip, dist-independent s0-s4; CONTRADICTS S3.9.c; D1000 accidental len3 TAKEN anomaly OPEN U1; hash<=7B or multi OPEN.
- T7 lattice same-sb buckets (s1:9..24, s2:25..56); same-pos moot; p-vs-p+1 same-cost -> CURRENT 3/3.
- T8 OPEN: U1 len3 anomaly; U2 decoder suffix width; U3 rep-ties impossible (judged); U4 hash lens; U5 S3.9.c level.
- tmp/dynbatch2/DYNBATCH.md: PRESENT

### DYNBATCH (lldb batch discipline; MEASURED unless noted)
- B1 scratch 65536/1388428; text-60k 1-HUFFMAN case; rand4 40k batch case.
- B2 lit110: 2 WithLengths (meta 88/11, main 110/256); 6 hits each all-8 refills; 4 hits each 5 fast stores; batch=40 (5x8); 38 tail (8+30); fast+tail=count exact; tail lane=idx%8 38/38; 48/48 bit63=1 sentinel; max 27b/5syms <57.
- B3 scale: 335 refill/323 fast/182 tail each; predict full=323 tail=182 rounds=335 EXACT; 40-batch CONFIRMED; exact-mult 520 still 14 rounds; meta-8 -> 1 round+8 tail.
- B4 sentinel: clz(old)==delta 6/6; new==((reload>>(new&7))|bit63) 6/6; 57-bit case observed; headroom 30b; delta32=group bitmap.
- B5 suffix 16-batch: dist RAW/5 -> 1 refill each + 5 tail (suffix pass runs for RAW too); 5862: 368 refills, 366 full-16, 6 tail; 366x16+6 exact; 16-batch CONFIRMED; S3.11 formula (static).
- B6 remainder>=8 path CONFIRMED (583x16+8+10=9346); suffix tail idx%8 15/15; fast lane-order 32/32; lens 1,3-7 <=10; suffix formula live 5/5 (31,16,42,72,126).
- B7 OPEN: fast-16 lane order static-only; S3.4.a/b look-ahead; encoder write+pad; second build.
- tmp/laneedge/LANEEDGE.md: PRESENT

### LANEEDGE (S3.3 lane index; MEASURED unless noted)
- E1 walks 162/162 + 2776+1348+82 all ok; 8MB 82 blocks; scratch 65536/1388428; LSB-first 7-field+implicit-lane7 CORRECT.
- E2 ib ~4450 blocks: min 1 max 13; missing 0,3,14-31; ib1 suffix-only 0-HUFFMAN; ib2 valid rare; ib3 0 natural but forged ACCEPTS (gap INFERRED structural); ib13 max (150x alpha64); ib4 smallest Huffman (lane0 9B floor); multi-MB=>more blocks NOT bigger lanes (clause REFUTED); ib23 encoder-UNREACHABLE, ib14 narrow-unobserved, ib15+ impossible u16; decoder 23/24 UNPROVEN; S3.3.e 0/4479 HOLDS.
- E3 zeros: field=0 accepted; zero lanes occur suffix-only; all-empty-but-one occurs; lane7-empty-pay>0 occurs (11); empty <=> no-HUFFMAN AND (d=0 OR all-sb0) INFERRED; suffix ALWAYS from lanes (any mode) INFERRED; forged zero/max Huffman 7/7 REJECT; tiny: zero-lane0 MATCH, unread-lane s7>pay REJECT; S3.3.d ENFORCED isolated; per-lane end NOT enforced INFERRED.
- E4 forged ib: Huff fib!=10 31/31 REJECT, fib10 MATCH; tiny fib0 REJECT fib1/2/3 MATCH fib4+ REJECT (S3.3.b); fib0 unisolated; low3 spare 8/8 MATCH; S3.3.a 1..23 CONSISTENT-not-PROVEN.
- E5 S3.3.f: fit_idx TRUE only ib 0,1,17-31; valid fit_idx=0 DECODES; index-level MUST REFUTED, buffer-level HOLDS via C7; TINYREG 9/9 REJECT; TRUNC 15/15 REJECT.
- E6 OPEN: ib3 gap; 0/24+ isolation; OF-04; S3.3.f gate; ib14 window; S3.4.a vs C7.
- tmp/huffedge/HUFFEDGE.md: PRESENT

### HUFFEDGE (Huffman enforcement; MEASURED unless noted)
- H1 60 headers/15 files decode S3.3+S3.7+S3.8, 0 exceptions; walks exact; scratch 65536/1388428; a4 blk0 (flags 0x0412, tc957 lc5 litc107 dc933, ib8); a16 blk0 (0x0492 all-HUFF, ib9); header walks kraft1024; a16 S3.8.d degenerate confirmed; scan: meta_max 1-5, meta[10]=0 always, main_max 2,4-9 never 10, all kraft1024; RAW-only tiny bitstream region 5-6 ib1.
- H2 Kraft over/under/empty -> REJECT 17/17 (meta 1536 x3, 512/768 x6, empty x3+4; main over x3, under x3 incl off-by-4, empty x2). S3.7.c enforced both dirs + empty.
- H3 11+ unrepresentable INFERRED; max10 never (60 hdrs); single-field preserving 0/3; max10 boundary OPEN; 11-15 OPEN/unrep; meta 6-7 OPEN.
- H4 bitmap0 -> REJECT x7 (S3.8.a PROVEN); meta>7 unrep; used!=8pc -> REJECT x6; used=8pc SUPPORTED (60 valid + 6 flips).
- H5 canonical rebuild: lengths-only wire INFERRED; kraft-preserving length swap -> ACCEPT corrupt 2/2 (literals); dist/tok preserving -> REJECT caveated (downstream grammar); tokens 0 preserving flips.
- H6 OPEN: maxlen-10 boundary; 11-15; meta 6-7; meta>7 closed-unrep; dist/tok caveat; second build.

## Shared-claim verdicts (30 claims, 9/9 files present)
- V1 framing walk exact: DISTCOST 10/10, LEVELPARSE 44/44, METAEDGE 29/29, S34EXACT 68/68, TIEBREAK all-MATCH, LANEEDGE 162+2776+1348+82, HUFFEDGE 15/15. AGREE.
- V2 scratch 65536/1388428 @0xE05: LEVELPARSE, METAEDGE, SCRATCHMAP, TIEBREAK, DYNBATCH, LANEEDGE, HUFFEDGE. AGREE.
- V3 run thresh 21 stored/22 comp: LEVELPARSE, S34EXACT (all 4 levels), TIEBREAK. AGREE.
- V4 terminator clamp (last len2 rep0, clamp to decoded_size): LEVELPARSE, METAEDGE (11 blocks), TIEBREAK (overrun-2 OK). AGREE.
- V5 L5 fresh short-match threshold: LEVELPARSE takes 3,4,5@30/60 vs DISTCOST T=7 (6 falls/7 stops @1000/5000) vs TIEBREAK L>=7/L<=6 (D 8..200). CONFLICT C1. Magnitude 4B (3 vs 7). Candidates: (a) LEVELPARSE short_test non-isolated (accidental extension; cf TIEBREAK U1 accidental len3-taken at D672); (b) rep-vs-hash path mix (LEVELPARSE rep1_short 3 via hash); (c) cost-dependence backwards (TIEBREAK D=8 cheapest still 7). Needs isolated retest at 30/60.
- V6 same-pos mechanism: DISTCOST chain>=2 first-adequate (Ln<=6 falls through to FAR@p2) vs TIEBREAK single-slot most-recent-only (far+26 ignored). Observations agree; INFERRED mechanism CONFLICT C2. Candidate: TIEBREAK layouts never inadequate-near, cannot discriminate; DISTCOST fall-through points decisive for >=2 entries. Magnitude mechanism-level.
- V7 lazy strictness (tie->stay, strictly-greater to skip): DISTCOST (strict >, Delta-sb=8 flips at D4 not D3), TIEBREAK (3 ties -> CURRENT + controls), LEVELPARSE (+4 penalty note). AGREE.
- V8 cost steps at d+7=2^k: DISTCOST edge 8185=2^13-7 vs TIEBREAK buckets s1:9..24 s2:25..56 (both == sb(d)=fl(log2(d+7))-3). AGREE exact.
- V9 L1-no-lazy / L5-lazy: LEVELPARSE 13 traps vs DISTCOST Ln=7 skip @0xE05. AGREE.
- V10 L9==L5 no-diff: LEVELPARSE 0/150+ vs DISTCOST 1-probe identical. AGREE.
- V11 suffix encoder +1 bit (stop/leading-1, s>=1): LEVELPARSE (suffix+1+zeros) vs TIEBREAK (sb+1 bits LSB-first). AGREE exact. Decoder read width OPEN both (TIEBREAK U2).
- V12 suffix pass unconditional (RAW/REPEAT too): METAEDGE F2, DYNBATCH (RAW/5 runs pass), LANEEDGE (suffix ALWAYS from lanes). AGREE.
- V13 empty-region/tiny-bitstream rule: METAEDGE (6 region-0), LANEEDGE (empty <=> no-HUFFMAN AND (d=0 OR all-sb0)), HUFFEDGE (RAW-only region 5-6 ib1), TIEBREAK (sb0 EMPTY). AGREE.
- V14 ib observed range: METAEDGE 1..12 (31) vs LANEEDGE 1..13 (~4450, 150x ib13). AGREE (nested; max differs by hunt size).
- V15 ib23/OF-04: METAEDGE OPEN (max 12) vs LANEEDGE encoder-UNREACHABLE + decoder-UNPROVEN. AGREE (both OPEN decoder-side).
- V16 S3.3.e ib formula: LANEEDGE 0/4479 mismatch vs METAEDGE 31/31 parse via formula. AGREE.
- V17 Kraft S3.7.c enforced: HUFFEDGE 17/17 reject vs METAEDGE (gb/meta-break -> 0) vs SCRATCHMAP (tables Kraft==1 exact 8/8+2). AGREE.
- V18 used=8xpc: HUFFEDGE (60 valid + 6 flips) vs METAEDGE (replay-proven, alternatives fail). AGREE exact.
- V19 gb=0 reject (S3.8.a): HUFFEDGE 7/7 vs METAEDGE 3/3. AGREE.
- V20 meta max 5 + 6/7 OPEN: HUFFEDGE (60 hdrs 1-5) vs METAEDGE (748 vals max 5). AGREE (both MEASURED max 5, both OPEN 6/7).
- V21 main maxlen 10: METAEDGE observed 3 headers (max 10, replay-exact) vs HUFFEDGE 0/60 (max 9) vs SCRATCHMAP unproduced (max 9). AGREE* corpus-difference (positive MEASURED stands; negatives absence-only). Resolves HUFFEDGE-O1 + SCRATCHMAP-OPEN-2 affirmatively pending cross-verify.
- V22 S3.8.d degenerate pair (+0): METAEDGE 12/12 vs HUFFEDGE a16 confirm. AGREE. In-use=0 OPEN both (METAEDGE U2).
- V23 lane i-mod-8: DYNBATCH (38/38 tail, 32/32 fast, 15/15 suffix) vs METAEDGE (start-0 replay 29/29) vs LANEEDGE (i-mod-8 + counts). AGREE complementary.
- V24 rep-wins priority: DISTCOST (rep0-eq, rep1 to +80) vs LEVELPARSE (rep-first both, rep0_vs_hash). AGREE.
- V25 S3.9.c min-9-floor contradicted: LEVELPARSE (fresh 3-8) vs TIEBREAK (fresh 7,8) vs DISTCOST (8B taken). AGREE (spec-clause contradicted 3x; internal threshold split is C1).
- V26 suffix-lane pad: LEVELPARSE (stop-1 + trailing zeros) vs METAEDGE M7 (last-bit flip unread). AGREE compatible (flipped bit beyond stop).
- V27 L0 literals-only: LEVELPARSE (tc1 lit-only) vs DISTCOST (tc=1 dc=0). AGREE. Ratio 0.53 OPEN (LEVELPARSE).
- V28 determinism: DISTCOST (re-encode identical) vs TIEBREAK (10 iters + 5 xproc identical). AGREE.
- V29 L1 hash min 6: LEVELPARSE (misses 3-5) vs DISTCOST D7 (0xE01 takes 6B). AGREE.
- V30 S3.11 formula decoder-side: DYNBATCH live 5/5 (31,16,42,72,126) vs TIEBREAK syms match S3.11 (periods). AGREE.

## Singleton priority items (1 file each, no cross-check available)
- Batch 40 symbols / 16 suffix (DYNBATCH B2/B3/B5/B6, lldb counts exact).
- Sentinel bit63 + clz accounting + 57-bit floor (DYNBATCH B4).
- S4.2.e layout/enforcement whole PROVEN + formula byte-exact flips (SCRATCHMAP S2-S4,S6).
- Step-4 trigger sum>IN strict / ENC>=IN+2, level-independent (S34EXACT X1/X2/X5).
- Per-block keep bl<ds+5, S=-3 kept (S34EXACT X4).
- Tables 2^18/2^21 + hash_bits steps 16383/32767/65535 L9-only (LEVELPARSE L5).
- Lazy formula 4xDlen>Dsb+4 + flip table D+2/D+3/D+4/D+5 (DISTCOST D3/D4 INFERRED).
- S3.3.d ENFORCED isolated; S3.3.f index-level REFUTED; S3.3.b/c SETTLED (LANEEDGE).
- Canonical rebuild ACCEPT 2/2 (HUFFEDGE H5).
- Rep-slot map L1:rep0-only L5:rep0/1/2 no-rep3-to-40 (LEVELPARSE L4).

## Unresolved (no file resolves; OPEN with data)
- U-a decoder suffix read width s vs s+1 (TIEBREAK U2; DYNBATCH decoder-side formula only).
- U-b ib23 decoder gate + ib 0/24+ isolation (LANEEDGE 2,3; METAEDGE U3).
- U-c meta 6/7 decoder acceptance (HUFFEDGE O3; METAEDGE U1).
- U-d maxlen-10 boundary accept vs METAEDGE positive (HUFFEDGE O1; needs cross-verify of ME #3/#61/#62).
- U-e S5.8 steps 2/5/7: backward-ext, rep0@+1, +2 penalty (DISTCOST O1-3).
- U-f +1 full-search L9 (LEVELPARSE 0/150+; DISTCOST +1-first-adequate refinement).
- U-g hash count exactly-3 (LEVELPARSE); hash lengths (TIEBREAK U4); E05-E01 16KB state (LEVELPARSE O5).
- U-h rep3 never-as-rep to 40; why 4th recent maintained (LEVELPARSE O6).
- U-i gap48F/49T/50F non-monotonic defer (LEVELPARSE O1).
- U-j D1000 accidental len3-taken (TIEBREAK U1; interacts with C1).
- U-k lit0 region 0B-vs-32B; 16B LUT slack; symbols[] order (SCRATCHMAP OPEN-1/3/4).
- U-l S5.4.d encoder mirror (SCRATCHMAP OPEN-5); per-block S=-4 unobserved (S34EXACT OPEN-1).
- U-m step-4 with-matches levels; 4-block; R+C+R +1; code shape (S34EXACT OPEN-2/3/4/5).
- U-n S3.3.f precise gate; ib3 encoder gap; ib14 49B window; S3.4.a-vs-C7 isolation (LANEEDGE 1,4,5,6).
- U-o second Apple build: ALL single-build (host 27.0 26A428); R3.41 unmet everywhere.
- U-p S3.8.d +1-pair choice in-use=0 encoder-dead (METAEDGE U2).
- U-q lazy formula uniqueness; curve Dsb>=13 (DISTCOST O7/O8).
- U-r L0 ratio 0.53; far-350K non-monotonic (LEVELPARSE O7/O9).
- U-s dist/tok kraft-preserving reject caveat downstream (HUFFEDGE O5).

Evidence: CLAIMS=30, CONFLICTS=2 (C1 V5 threshold 3-vs-7; C2 V6 chain-vs-slot), SKIPPED=none (9/9 present).

## Claims by file (extracted values)
### DISTCOST (0xE05 host; MEASURED unless noted)
- D1 equal-len near-vs-far: 54/54 NEAR (L=20; L 12..64 @1000/5000).
- D2 same-position: 174/174 NEAR, ΔL to +188 irrelevant; adequacy T=7 exact (6 falls through, 7 stops); 8-B fresh matches TAKEN.
- D3 lazy+1 flip (Ln=7): near=1000 far<=8184 flip Lf10, far>=8185 flip Lf11; edge EXACT 8185=2^13-7; Δsb 0-3→Δ+2, 4-7→Δ+3, 8-11→Δ+4, 12→Δ+5 (25+ pts).
- D4 lazy formula INFERRED: skip iff 4x(len_next-len_cur) > sb(far)-sb(near)+4 STRICT; cost=suffix_bits(d+7=2^k), NOT bitlen(d).
- D5 rep discount unbounded to +80/+100; rep short-circuits lazy; rep0-eq wins sel=0.
- D6 S5.8: step1 SUPPORTED; step2 OPEN; step3 INDIRECT; step4 CONFIRMED(+1 hash only); step5 OPEN; step6 REFINED(+1 same first-adequate chain, penalty +4; S5.8.a +5/+8 unprobed); step7 OPEN.
- D7 x-selector (1 probe): 0xE09 == 0xE05 byte-identical; 0xE01 takes 6-B matches; 0xE00 literals-only tc=1 dc=0.
- D8 framing walk exact 10 vectors (both block kinds, C1-C12 ALL-PASS).

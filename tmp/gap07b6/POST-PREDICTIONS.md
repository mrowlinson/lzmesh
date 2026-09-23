# GAP07B6 POST-PREDICTIONS (Phase2) — committed BEFORE Phase2 probes
Style: terse fragments. Based on Phase1 meas, preds for Phase2. No edit to PREDICTIONS.md.
Phase1 summary (108 cells, all MOK, perr ok):
- E00 PRNG incompressible ANY n (16K..200K): NB=1 raw, enc=n+6, ds=n. No split. S5.3-step4 fallback.
- E00 compressible (ZERO/ONES/C0/TEXT/PER8) n=16404: NB=2, FB ds=16385=BASE+1, O_raw=+1 constant. SB ds=19.
- E00 ZERO 50K: NB=3, ds=[16385,32768,847]. TEXT 50K same ds. Content-blind ds confirmed compressible.
- E00 21B run→raw, 22B run→comp (threshold 21/22). 100B PRNG→raw, 100B ZERO→comp.
- E05 ZERO/TEXT/PER8 16K: NB=1 comp (single block, matches). E00 splits, E05 not. E05 PRNG+9B→raw same as E00.
- C0 concept invalid for incompressible (each ds=n). True C0=16385 for compressible.

## Phase2 defs
Same harness/parser. BASE=16384. C0c=16385 (compressible FB). B2=32768. Bcap=62448.
O_raw_c = FB.ds-BASE (compressible only). Incompressible single-raw: O N/A (report d but tag raw).

## S-census: E00 PRNG n=2..59 (58 cells S02..S59)
Content PRNG seed1. Pred all: NB=1 raw, ds=n, el=n+5, enc=n+6, sumds=n, MOK, sha distinct.
No comp (incompressible small). No split (n<<BASE). Edge n=2 minimal? S2.7 lists 1B,2B raw. Pred holds 2..59.
Falsify: any comp → trigger found, record n + bytes.

## Z-census: E00 ONES run n=2..59 (58 cells Z02..Z59)
Content 0x41 run. Pred:
- Z02..Z21: NB=1 raw, enc=n+6, ds=n.
- Z22..Z59: NB=1 comp, ds=n, el=22, enc=23, bo=12 fo=12 fl=0049 m=(1,1,1,0) tok=1 ln=1 lit=n dis=0.
- Threshold exactly 21/22 (C19/C18). Constant enclen 22 for 22..59 (len REPEAT 1B).
- MOK all. Sumds=n.
Falsify: threshold shift, el!=22, NB>1 → record.

## T-census: E00 TEXT n=16385+d d=2..59 (58 cells T02..T59)
Content TEXT (deterministic). n=C0c+d. Pred all:
- NB=2. FB ds=16385 constant, tag 01, fl=000a (lit HUFFMAN), tok=1 ln=5 lit=16385 dis=0, bo=15 fo≈9290, el≈9300 (same as O16/C05 FB). FB bytes identical across all 58 (prefix-causal, head same TEXT 0..16384).
- SB ds=d (2..59), tag 00 raw (tail small, comp loses), el=d+5.
- Sumds=n. MOK. O_raw_c=+1 constant.
- SB bytes = TEXT[16385..n-1] verbatim.
Falsify: FB ds!=16385, FB bytes differ, SB comp → record.

## Q-origin compressible (20 cells Q01..Q20)
Base TEXT n=16404 (BASE+20). FB covers 0..16384, SB 16385..16403 (19B). E00 unless noted.
- Q01 tail3-00 (bytes 16401..16403=00): Pred FB identical to T-base (O16), ds=16385. SB raw ds=19 bytes differ tail.
- Q02 tail3-FF: same.
- Q03 tail3-C0: same.
- Q04 head1K-C0 (0..1023=C0, rest TEXT): Pred FB ds=16385 same, FB bytes differ (head HUFFMAN), el differs. SB same as base? SB covers 16385.. (TEXT tail, head change beyond SB? Head 0..1K inside FB only, SB same bytes as base SB). SB ds=19 raw same bytes.
- Q05 9B-at-8K (copy TEXT[100..108] to 8192): Pred FB ds same, FB bytes differ slightly (HUFFMAN freq shift, not match). SB same.
- Q06 8B-at-8K: same as Q05 (8v9 indistinguishable at E00 for ds; bytes may differ equally slightly).
- Q07 10B-at-8K: same.
- Q08 9B-at-tail (copy to n-9, inside SB): Pred FB identical (tail beyond FB), SB bytes differ, ds same.
- Q09 9B-E05-ctrl (same input Q05, E05): Pred E05 NB=1 comp (like C06), ds=n, single block. Differs from E00 NB=2. Proves E05 match path.
- Q10 8B-E05-ctrl (same Q06, E05): Pred NB=1 comp (TEXT compressible regardless 8/9, E05 finds many matches). 8v9 not isolated on TEXT (too many matches). Record tok/dis counts.
- Q11 ZERO-base tail3-ABC (zeros + tail ABC): Pred FB ds=16385, fl=0009 (lit REPEAT), el=26. Same as O15. SB raw ds=19.
- Q12 ZERO-base head1K-PRNG (0..1K PRNG seed7, rest zeros): Pred FB ds=16385, FB fl=000a? (mixed head → lit HUFFMAN, not REPEAT), el large (~?). SB comp? Tail zeros 19B? SB ds=19, tail zeros → comp (like O05 SB comp)? Base tail zeros 19B pure → comp el=22. Record.
- Q13 PER8-base tail3-00: Pred FB ds=16385, fl=000a, SB raw.
- Q14 C0-base tail3-00 (C0 fill + tail 00): Pred FB ds=16385 fl=0009? Head pure C0 16K → lit REPEAT? FB covers 0..16384 all C0 (tail beyond FB) → lit REPEAT, el=26. SB: 16B C0 +3B 00 mixed → SB ds=19 raw? Or comp? Mixed small → raw. Pred raw.
- Q15 TEXT seed? TEXT deterministic, no seed. Use TEXT shifted (start offset 7): Pred FB ds=16385, bytes differ (phase shift), el≈9300±200.
- Q16 TEXT n=16404 E01: Pred NB=2? E01 fast path, TEXT compressible via rep0 + hash? May find matches, single block like E05? Or split like E00? Pred NB=1 comp 60% / NB=2 40%. Record. Ds if NB=2: FB=16385? Or larger? Log.
- Q17 PRNG-head1K-TEXT-rest (0..1K PRNG, rest TEXT): Pred FB ds=16385, FB bytes differ, SB same as base.
- Q18 TEXT-head1K-PRNG-rest (0..1K TEXT, rest PRNG 15K): Pred FB ds=16385? Or raw fallback? FB content mostly PRNG (15K/16K incompressible) → comp may lose → FB raw? Per-block comp vs raw: lit HUFFMAN on mostly-random → enclen ≈ ds+? May exceed raw → FB raw, NB=1? Or NB=2 with FB raw? Pred FB raw 55% (comp loses) / FB comp 45% (marginal win like O06). O06 (1K C0 +15K PRNG) was comp win by 281B. Here 1K TEXT +15K PRNG: TEXT head compressible, PRNG tail not. Similar to O06 but head less compressible (TEXT vs C0 run). May still win? Record tag + enclen + margin (raw_el - comp_el).
- Q19 O06-dup (1K C0 +15K PRNG, same as O06): Pred byte-identical to O06 (determinism). FB comp el=16109, ds=16385.
- Q20 E00-vs-E05-PRNG-50K (PRNG 50K E05): Pred NB=1 raw same as C12/C15 (E00/E05 identical for pure PRNG large). Sha==C12 sha=27ac270f. Proves no matches found in PRNG at scale.

All Q MOK. Ds content-blind (16385) except Q09/Q10/Q16 (different selector).

## R-predictor multi (10 cells R01..R10)
E00. Pred FB=16385, SB=32768, B3/B4=Bcap=62448 (exact, overshoot 0 after first).
- R01 TEXT 100K (100000): cum 16385+32768=49153, rem 50847 fits Bcap → NB=3, ds=[16385,32768,50847]. B3 ds=50847 (tail, not full cap).
- R02 TEXT 200K: cum 49153+62448=111601, rem 88399 → B4? 88399>62448 → NB=5? 111601+62448=174049, rem 25951 → NB=5 ds=[16385,32768,62448,62448,25951]. Pred NB=5.
- R03 ZERO 200K: same ds as R02 (content-blind). FB/SB/B3/B4 el=26 each (REPEAT), B5 tail? 25951 zeros → comp? Tail large compressible → comp with FB? ds=25951, budget Bcap? Tail fits, comp. El? For large run tail, E00? Tail 25951 >BASE? Actually tail block budget? 5th block budget Bcap 62448, tail 25951 <cap → single token? Lit=25951? Modes REPEAT? El=26? Or split? Pred NB=5, B5 comp el≈26 (run). Record.
- R04 ZERO 100K: ds=[16385,32768,50847] like R01. B3 tail 50847 zeros → comp el=26? Pred.
- R05 TEXT 49153 (exact FB+SB): n=49153. Pred NB=2, ds=[16385,32768] exact, no tail. Tests boundary.
- R06 TEXT 49154 (FB+SB+1): Pred NB=3, ds=[16385,32768,1]. B3 ds=1? Single byte tail: raw? Comp? ds=1: S2.2 raw min? Raw ds non-zero, ok. Comp ds=1? C8 tok!=0, C9 tok<=ds → tok=1? Lit? First-byte rule? Global offset !=0, so no first-byte issue. 1B tail: comp or raw? Raw el=6, comp min el? Footer+? Min comp el? Likely raw wins. Pred B3 raw ds=1 el=6.
- R07 TEXT 16385 (exact C0c): Pred NB=1, ds=16385 comp (fits first budget exactly, no split). Tests exact.
- R08 TEXT 16386 (C0c+1): Pred NB=2, ds=[16385,1]. B2 ds=1 raw.
- R09 TEXT 70000: cum 49153, rem 20847 → NB=3 ds=[16385,32768,20847].
- R10 PRNG 16385 (incompressible exact C0c): Pred NB=1 raw (fallback, no split). Ds=n. Proves split only for compressible.

All R MOK. Ds preds exact. El varies.

## Counts
S58+Z58+T58+Q20+R10=204 cells Phase2. Total 312. All Decode+MOK.
Commit before Phase2 run. No edit after.

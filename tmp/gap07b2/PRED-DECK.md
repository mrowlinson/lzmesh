# GAP-07-B2 PRED-DECK — tokdump validation + HUFFMAN application cells
Style: terse fragments. Written BEFORE any encoder run (mtime < run logs).
Srcs: 02 S1-S5 (lines 1-1001), 03, KICKOFF, GAPTABLE. Own preds only.

## Harness defs (own code, built next)
- ENC: C dlopen /usr/lib/libcompression.dylib, encode/decode/scratch syms, selectors 0xE00..0xE0F.
- TOKDUMP: py, strict S2 walk + S3 lanes/Huffman/token/len/dist + S4 replay. Outputs per block:
  modes, counts(tok/len/lit/dist), lane geom(ib, lane_bytes[8]), token rows
  (tok, lit_run, new, rep, len_short, match_len, dist), Kraft per table, C1-C21 verdicts.
- MOK-A = Apple decode bytes == input. MOK-R = own S3.9-S3.12+S4.1/S4.4 replay == input.
  Every cell needs MOK-A=1 AND MOK-R=1.

## Validation cells V01-V44 (pred BEFORE run)
- V01 empty E05: pred enc_len=1 bytes=ff nblocks=0 dec=0 MOK=1. [S2.7]
- V02 "A" E05: pred len=7 bytes=00 01 00 00 00 41 ff, 1 raw ds=1. [S2.7]
- V03 "AB" E05: pred len=8 bytes=00 02 00 00 00 41 42 ff. [S2.7]
- V04 A*21 E05: pred RAW enc_len=27 tag=00 ds=21. [03§7.8 thr n<=21 stored]
- V05 A*22 E05: pred first block COMPRESSED tag=01; walk exact sum=22 last=ff. [03§7.8 n>=22]
- V06 A*16 E05: pred RAW len=22.
- V07 A*100 E05: pred COMP sum=100 MOK C1-C12 pass.
- V08 A*16777216 E05: pred EXACT 27B
  01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff
  1 comp ds=16777216 bo=16 fo=16 flags=0x0009 (LITrep TOKrep LENraw DISTraw)
  tok=1 len=5 lit=1 dist=0 bitstream_empty=1 tok0=0x07 lit0 new0 rep0 esc
  match_len=16777215 dist=1 total=16777216 MOK. [S3.13]
- V09 scratch: pred dec_scratch(E05)=65536 enc_scratch(E05)=1388428. [03§7.3]
- V10 sel sweep text4K: pred nonzero E00 E01 E05 E09; zero E02 E04 E06 E0F. [S5.7.a]
- V11 same: pred sizes E00>=E01>=E05>=E09. [KICKOFF monotonic]
- V12 xdec: E00/E01/E09 streams decode under E05. pred MOK all. [S5.7.b]
- V13 A*1000 E05: pred LIT repeat cnt1 val41, DIST cnt0, modes in {RAW,REPEAT},
  bitstream_empty=1, tok in {1,2}. [S5.5 t2/t3, S3.13-shape]
- V14 AB*500 E05: pred walk+MOK, C1-C21 pass, tok>=1 dist<=tok.
- V15 ABC*334 E05: same invariant pred.
- V16 P16*64 E05: same.
- V17 rnd-alpha2 4K s1 E05: pred LIT mode=HUFFMAN (2sym count>10, 1b/sym<8b). [S5.5]
- V18 rnd-alpha256 4K s2 E05: pred LIT HUFFMAN; every HUFF table Kraft==1024
  maxlen<=10 groupmap!=0. [S3.7.c/S3.8.a]
- V19 zeros 64K E05: pred COMP walk+MOK.
- V20 textpara 16K E05: pred Kraft==1024 all HUFF tables MOK.
- V21 prng-incomp 4K E05: pred raw-or-mixed (fallback S2.4.a/S5.3); walk+MOK.
- V22 text 200K E05: pred nblocks>=2 sum=200000 MOK; recents-persist replay MOK,
  per-block-reset-recents replay DIVERGES >=1 block. [S3.12.b S5.4.a]
- V23 text 1M E05: pred nblocks>=4 sum exact MOK.
- V24 prefix-causal: P=text100K X=+10K: pred block0 bytes identical. [S2.9.b]
- V25 text 1M E05 sizes: pred not-all-equal, no step at 64/128/256K/1M. [S2.9.a]
- V26 E00 text4K: pred walk+MOK; dist_count==0 EVERY block (no matchfind). [S5.7.c L0]
- V27 E00 vs E05 text: pred len(E00)>len(E05), ratio(E00) in 0.4..0.7. [S5.7.c ~0.53]
- V28 E01 text4K: pred walk+MOK len between E00 and E05.
- V29 E09 text4K: pred walk+MOK len<=E05.
- V30 L-step: base=rnd2K; +8B copy vs +9B copy @d512: pred growth9<=growth8-1. [S3.9.c]
- V31 far-d: 64B dup @d~16M: pred match taken (enc<<raw), new dist sb large
  d in 16M±1K MOK. [S4.2.c WINDOW-16M]
- V32 firstbyte: text4K E05 first comp: pred lit>=1 out[0]==lit[0]; no-rule replay
  shifts 1B. [S4.1]
- V33 grammar all V: pred match_len>=2 every tok; esc accounting exact C16/C20. [S3.9.b]
- V34 dist formula all V: pred 100% (v=d+7 sb=floorlog2v-3 low3=v&7) round-trip. [S3.11.a]
- V35 lane geom all V: pred ib in 1..23 region>index starts<=payload
  ib==floor(log2(maxlane))+1. [S3.3.a-e]
- V36 batching all V: strict i-mod-8 + continuous lanes + suffix-after-symbols
  pred MOK-R 100%. [S3.5/S3.6]
- V37 hdr-lane0 all V: pred meta 3b vals<=7, encoder max<=5. [S3.8]
- V38 groups all V: pred support within set groups only. [S3.8.c]
- V39 empty-sub all V: pred count0 => RAW + 0 bytes. [S3.2.b]
- V40 repeat+curs all V: pred REPEAT=count copies 1B; cursor order 0..3 never past bo. [S3.2.a/d]
- V41 boundary-state multi-V: pred lanes/tables/cursors reset + recents persist MOK.
  [S3.2.e]
- V42 C6 all V: pred fo<ds every comp block.
- V43 C7 all V: pred fo+10<remaining every comp block.
- V44 term-tok: pred >=90% comp blocks end (new0 rep0 len2); len2 occurs. [S5.3.a/S3.9.b]

## HUFFMAN application cells H01-H24 (carriers; pred structural, meas = full dump)
- H01-H04 text prefixes {8K,16K,32K,64K} E05. Unblock: CR-873 lattice/m(P),
  CR-819/829 prefix(P)/onset/C(P). Pred: walk+MOK+Kraft+C-pass.
- H05-H08 rnd-alpha16 totals {9503,22028,48503,53000} E05. Unblock: CR-870/872/873
  (P2958-glitch/B1-m/P5000-m/TOTAL-32K/64K/replay-overrun). Pred structural.
- H09-H12 noisy-text near budget edges {16K,32K,48K,64K}+delta E05. Unblock: CR-866-U2
  overshoot-pred, CR-475/478-U2 origin, CR-446/450-U1/U2 content/trigger, CR-887-U5.
- H13-H16 periodic+noise mixes (RUN/PER8/trail shapes) E05. Unblock: CR-972/974/975
  T2TE-U1..U8, CR-958 T1TE-U, CR-982 C9SBE-U4, CR-990 T1SRCE-U1/U2/U5.
- H17-H20 noisy large {256K,512K,1M} E00/E01 tight-budget. Unblock: CR-895 B1DER-U
  (token-caps/40-gate/ov2/newdist-cost), CR-277/278 carriers. Pred + E00 dist0 (V26).
- H21-H24 E01-slice: E01 1M-text, E01 multi-H text64K, E00-106B, E00-186 shapes.
  Unblock: CR-941 (multi-H tooling/E01-caps/E01-1M-text/estimator), CR-594-U4 E00-106B,
  CR-899/900 E00-186, CR-275-U1/U3, CR-478-U3/U5.

## Verdict rule
TOKDUMP-READY iff V-pass>=40/44 AND H-dumped=24/24 AND MOK-A+MOK-R 100% all cells.
Every claim: pred=meas + bytes + transcript refs (RUNLOG).

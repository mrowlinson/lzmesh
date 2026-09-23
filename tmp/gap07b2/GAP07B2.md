# GAP-07-B2 VERDICT — tokdump validation + HUFFMAN application
Style: terse fragments. Deck: PRED-DECK.md (committed, unmodified). Resume run: 6/6 cells finished.

## Verdict: TOKDUMP-READY = YES
Rule: V-pass>=40/44 AND H-dumped=24/24 AND MOK-A+MOK-R 100% all cells.
Meas: V-pass=42/44, H-dumped=24/24, MOK-A 55/55 PLAN enc cells, MOK-R 55/55 dumps,
mokfail=([],[]). (56th .tok = v22-reset variant, mok-r=0 by design; 4 zero-selector
enc logs e=0 by design.)

## Resume root cause (prior outage left 6 undumped)
Pre-fix parser crashed (IndexError, suffix pass) exactly on non-HUFFMAN blocks with
dist>0: v14 v15 v16 v31 h13 h16 (modes 0101/0001, dist_c=1 each; geom.log census confirms
no other block matches discriminator). Post-fix tokdump.py (suffix list built regardless
of HUFFMAN path; sb==0 needs no lanes): all 6 MOK-R=1, no code change this run.
Transcripts: logs/{v14,v15,v16,v31,h13,h16}.dump.log; rows: dumps/{...}.tok.

## Validation score 42/44 (pred=meas + bytes + transcript)
- V01 v01: pred e=1 ff nb=0. meas e=1 HD=ff nb=0 out=0 mok-a/r=1. RUNLOG ##v01. PASS
- V02 v02: pred 7B 00 01 00 00 00 41 ff. meas HD identical. PASS
- V03 v03: pred 8B 00 02 00 00 00 41 42 ff. meas HD identical. PASS
- V04 run21: pred RAW e=27 tag=00 ds=21. meas e=27 HD=00 15... PASS
- V05 run22: pred COMPRESSED tag=01 sum=22 last=ff. meas HD=01 16..., out=22, enc tail ff. PASS
- V06 run16: pred RAW e=22. meas e=22. PASS
- V07 run100: pred COMP sum=100 C1-C12. meas out=100 mok-r=1 geom chk=ok. PASS
- V08 v08: pred EXACT 27B 01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00
  05 00 01 00 00 00 ff, ds=16M bo=fo=16 flags=0009 modes=1100 tok=1 len=5 lit=1
  dist=0 tok0=07 mlen=16777215 d=1. meas HD byte-identical, all fields match. PASS
- V09 scratch: pred dec=65536 enc=1388428. meas SZ identical. logs/scratch.log. PASS
- V10 sweep: pred nz E00 E01 E05 E09, zero E02 E04 E06 E0F.
  meas e=2560/1994/1972/1963, zero=0/0/0/0. logs/v10*.enc.log. PASS
- V11 sizes: pred E00>=E01>=E05>=E09. meas 2560>=1994>=1972>=1963. PASS
- V12 xdec: pred E00/E01/E09 decode under E05 MOK. meas DEC mok=1 all (decsel=e05). PASS
- V13 run1000: pred LITrep cnt1 val41, DIST0, modes RAW/REP, bitstream empty, tok 1-2.
  meas modes=1100 lit=1 (byte 41) dist=0 geom=empty tok=1. geom.log. PASS
- V14 v14: pred walk+MOK tok>=1 dist<=tok. meas toks=1 dist_c=1 fails=0 mok-r=1. PASS
- V15 v15: same. meas toks=1 dist_c=1 mok-r=1. PASS
- V16 v16: same. meas toks=1 dist_c=1 mok-r=1. PASS
- V17 v17: pred LIT HUFFMAN. meas modes=2202 sub0 HUFF count=110. PASS
- V18 v18: pred LIT HUFFMAN. MEAS: RAW fallback (tag 00 ds=4096 e=4102). MISS (strict).
  Encoder fallback S2.4.a/S5.3 on incompressible input; HUFFMAN-on-random evidenced by
  v18b (modes=2222, 4 tables, Kraft-guarded). Tooling walk+MOK=1. FAIL (pred-side)
- V19 v19: pred COMP walk+MOK. meas out=65536 toks=1 mlen=65535 mok-r=1. PASS
- V20 v20: pred Kraft==1024 all HUFF + MOK. meas 1 table, reject-on-mismatch clean
  (0 kraft rejects all logs), mok-r=1. PASS
- V21 v21: pred raw-or-mixed fallback + MOK. meas RAW tag 00 e=4102 mok-r=1. PASS
- V22 v22: pred nb>=2 sum=200000; persist MOK, reset DIVERGES.
  meas nb=2 (ds 68448+131552) persist mok-r=1, reset-recents mok-r=0. PASS
- V23 v23: pred nb>=4 sum exact. meas nb=6 sum=1000000 mok-r=1. PASS
- V24 prefix: pred block0 identical. meas v24b0 64B identical + geom rows identical
  (ds=67814 esz=10836). PASS
- V25 sizes: pred not-all-equal, no step at 64/128/256K/1M. meas v23 ds =
  65419/170539/214618/211785/207828/129811 (all distinct); cum bounds
  65419/235958/450576/662361/870189 hit no 64/128/256K line. geom.log. PASS
- V26 E00: pred dist_c==0 every block. meas 19/19 blocks zero (v10-e00 + h17x6 +
  h18x10 + h23 + h24). probe_geom.py census. PASS
- V27: pred len(E00)>len(E05), ratio 0.4..0.7. meas 2560>1972, 2560/4096=0.625. PASS
- V28: pred E01 between. meas 1972<1994<2560. PASS
- V29: pred E09<=E05. meas 1963<=1972. PASS
- V30: pred growth9<=growth8-1. meas (1296,1302,1301): 5<=5. PASS
- V31: pred match taken enc<<raw, d in 16M±1K, MOK. meas e=102 vs 16M in;
  tok1 new d=16777152 (16M-64); mok-r=1. dumps/v31.tok. PASS
- V32: pred no-rule replay shifts 1B. meas --no-firstbyte REJECT C13 at ti=30
  (out=356/bend=4096, dist overrun). logs/v32-nofb.dump.log. PASS
- V33 grammar: pred mlen>=2 every tok + esc exact. meas nbad=0/459937; 0 C16/C20
  rejects; all len_cur==len_c. agg_tok. PASS
- V34 dist formula: pred 100% round-trip. meas nbaddist=0/459937. PASS
- V35 lane geom: pred ib 1..23, rsz>isz, starts<=payload, ib==fl(log2mx)+1.
  meas probe fails=NONE over 108 blocks (independent code path). PASS
- V36 batching: pred MOK-R 100%. meas mokfail=([],[]). PASS
- V37 meta: pred vals<=7, encoder max<=5. meas metanax=5, 0 meta rejects. PASS
- V38 groups: pred support in-groups. meas 0 S3.8.c rejects. PASS
- V39 empty-sub: pred RAW+0B. meas 0 empty-nonraw FAILs (nfail=0). PASS
- V40 repeat/cursor: pred REPEAT=copies, cursor exact. meas 0 cursor rejects,
  all C18 exact. PASS
- V41 boundary: pred reset+recents-persist MOK. meas v22 persist mok-r=1,
  reset mok-r=0 (multi-block recents load-bearing). PASS
- V42 C6: pred fo<ds all comp. meas chk=ok all (tokdump + probe). PASS
- V43 C7: pred fo+10<remaining all comp. meas chk=ok all. PASS
- V44 term-tok: pred >=90% end (new0 rep0 len2). MEAS: 45/102=44.1%. MISS.
  E01 + noisy carriers routinely end new-dist; len2 occurs (nlen2=44162). FAIL (pred-side)

## H census 24/24 (all mok-a=1 mok-r=1, fails=0)
h01..h24 .tok present; row counts per dumps/*.tok; transcripts RUNLOG ##hNN +
logs/hNN.{enc,dump}.log. Multi-block: h06(2) h07(3) h08(3) h10(2) h11(2) h12(2)
h17(6) h18(10) h19(6) h20(10) h21(10) h22(2). HUFF tables total 298, maxlen<=10,
meta_max<=5, resv=0 all 102 comp blocks.

## Unblocked-CR list (HUFFMAN-undumped -> dumped; GAP-07 B2 CR-846-U1 delivered)
- H01-H04 text prefixes 8/16/32/64K: CR-873 lattice/m(P); CR-819/829 prefix(P)/onset/C(P)
- H05-H08 rnd-a16 9503/22028/48503/53000: CR-870/872/873 (P2958-glitch/B1-m/P5000-m/
  TOTAL-32K/64K/replay-overrun)
- H09-H12 noisy-text budget edges: CR-866-U2 overshoot-pred; CR-475/478-U2 origin;
  CR-446/450-U1/U2 content/trigger; CR-887-U5
- H13-H16 periodic+noise: CR-972/974/975 T2TE-U1..U8; CR-958 T1TE-U; CR-982 C9SBE-U4;
  CR-990 T1SRCE-U1/U2/U5
- H17-H20 noisy large E00/E01: CR-895 B1DER-U (token-caps/40-gate/ov2/newdist-cost);
  CR-277/278 carriers; +V26 E00-dist0 evidence
- H21-H24 E01-slice/E00-small: CR-941 (multi-H/E01-caps/E01-1M-text/estimator);
  CR-594-U4 E00-106B; CR-899/900 E00-186; CR-275-U1/U3; CR-478-U3/U5

## Unresolved
- U1 V18-strict: pure-random 4K -> RAW fallback, not HUFFMAN. Tooling clean; writer must
  qualify S5.5 HUFFMAN pred with fallback gate. No further probe needed (v18b covers).
- U2 V44: 44.1% vs >=90% term-shape. Needs scoped clause (which levels/inputs end
  rep-len2?) — E01/new-dist ends dominate noisy carriers. Data in dumps/*.tok LASTs.
- U3 downstream fits open (carriers dumped, analyses not run here): B1 caps hunt,
  B3 m(P) fit, B4 prefix map, B5 T2/T1/C9 predictors, B6 overshoot fit, B8 E01-caps.
- U4 resv bits: 0 in all 102 comp blocks (census, geom.log). No counterexample; record only.

## Artifact map (all under tmp/gap07b2/)
- PRED-DECK.md (committed, untouched) / RUNLOG.md (patched: 6 cells + 4 specials lines;
  diff=24 lines) / RESULTS.json (patched: 6 cells + 4 specials)
- tokdump.py run_cells.py g7enc g7enc.c (prior-run, unmodified this run)
- probe_geom.py (new: header walk -> logs/geom.log) / finalize_b2.py (new: agg+patch)
- cells/ enc/ dumps/ (56 .tok incl v22-reset extra) logs/ (56 cells + specials)
- Aggregates final: agg_tok=(459937,0,44162,459937,0,16777152) agg_last=(102,45)
  agg_huff=(298,5,0,0) mokfail=([],[]) D1=(3902,True) D2=(3902,True) v30=(1296,1302,1301)

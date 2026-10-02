# ANSWER-r10-textdec-1 (shipped-tip decode residual: 39.2 br/tok model, 1.1225 calls/tok truth, PMU env-blocked)

Q: tmp/queries/QUESTION-r10-textdec-1.md (r10-textdec, text-L9-dec + L5/L1 sibs).
base: lanes/lane-4 @0eb167199 (dec.c R4 fast loop shipped). bed: r10-memo.
BEDS: fwport R4MEMO hooks -> tip dec.c COPY (fast+generic loops, R4MDEC-ident +
R10MDEC path/sbh cuts) + r4dec_loop.c looper + r4interpose.c + ip2/ip3
(size/caller-PC) + -g BL census (dwarfdump+otool+atos). port/ ZERO-diff.
ALL bytes IDENT (census CLI 6/6, interpose 6/6). out bytes == corpus.

## (a) lane anchors CONFIRMED 7/7 (tip first-hand, text-e09)

- TOK: tokens=32083 full + 1 partial cap token = 32084 lit legs. lane TOK
  32084 = LIT LEGS (mkdec4 counts legs); memo tokens excludes the partial.
  same decode, accounting-only delta. caplegs=1 (match-cap, last token).
- run0 26481/32083 = 82.54% (lane 82.5). run<=1 31934 = 99.54% (99.5).
- NEW 31839/32083 = 99.24% (lane 31839/32084: same count, leg denominator).
- DGE 32067/32083 = 99.950% (lane 99.95).
- SB0/SB17/SB8 78/9694/22067 EXACT (SB17 = sb1-7 sum, SB8 = sb8+ sum;
  full sbh 0..14 nonzero, 15+ all 0; sbh sums to newd EXACT all 6 cells).
- U64==SBFETCH: sfx_u64 31761 = suffix 31761, sfx_call 0, all cells.
- match_copy 17/decode = dge_call 16 + caplegs 1.
- BONUS: every ANSWER-r4-decres-1/2 number reproduces EXACTLY on tip
  (tokens/mcell 9/9/legs/dge all 6 cells) -> fwport verified + decode
  behavior unchanged R4->R9. last-block generic (sec d) is the only
  structural delta vs R4-era single loop.

## (b) calls/tok TRUTH (interpose, stdio-free n-deltas, output-ident)

| cell | calls/dec | tok | calls/tok | (R4 pre-R4: 2.007 text9) |
| text9 | 36001 | 32083 | 1.1225 | fast-dge 28286, gen-dge 3781,
  gen-lit 3784, fast-lit 21, rep-memmove 131 (sums EXACT +-2 jitter) |
| text5 | 36830 | 32522 | 1.1326 | 28344+4165+4168+21+132 EXACT |
| text1 | 42344 | 34626 | 1.2229 | 27502+7113+7117+612+0 EXACT |
- caller-PC resolved (-g + lldb ASLR-off + atos): rep-memmove =
  compiler-synthesized memmove inside recents_rep (dec.c:2355 fast /
  2595 generic), fires rep-nonzero only. rep0 rates: text9 114/245
  (46.5%), text5 125/257 (48.6%), text1 103/103 (100%).
- zero-len calls 3187/dec text9 (generic take0 legs, early-out cheap).
- method: memcpy/memmove SPLIT untrustworthy (dyld routes all copy
  traffic to one counter; proven by calibration binaries) -> combined
  totals only (exact, +-1 jitter). -fno-builtin control: +102941
  hidden inlined idiom-uses/dec (suffix ld64 etc) -> normal build
  inlines hot idioms, verified (not assumed).

## (c) branches/tok STATIC MODEL (R4 method, BL-verified; PMU owed)

- replay BL census (-g disasm, DWARF replay range 0x39d6c-0x3b660):
  14 BLs = memcpy 5 + memmove 2 + memset 4 + getenv 3 ONLY.
  c13/c16/dist/recents/lit_run/match_len/suffix_bits/match_copy ALL
  inlined (R4 otool verdict RECONFIRMED on tip). getenv = neon_ok
  (17 match_copy calls/dec, negligible).
- fast new-dist token (source-counted): 26 fixed + lit-ladder 1.18 =
  27.18. rep ~24.2. generic ~35.0 (cross-checks R4's pre-R4 36).
- text9: replay 28.08 + BL 1.12 + lib internals ~10.0 (9.5/call R4,
  zero-len adjusted) + escapes 0.01 = 39.2/tok (R4 pre: 59.09).
  text5 39.3, text1 40.3 (same recipe, per-cell census weights).
- uncertainty +-1.5 (generic~35 assumed, lib 9.5 assumed, taken
  unknown). PMU confirm owed when xctrace usable (sec e).

## (d) leg split (per fast-token 27.18 + lib 11.8; text9/decode shares)

| leg | br/tok | share | note |
| match-copy lib (dge) | 10.5 | 26.8% | 1.0 calls/tok, already minimal |
| guard/dispatch fabric | 11.0 | 28.1% | 11 checks, biggest single 2 |
| suffix path (sb!=0) | 5.0 | 12.8% | u64-window check 1 of the 5 |
| c-gates (c16a+c13x3+c16b) | 5.0 | 12.8% | all fire 0, fail-closed |
| lit path (len+ladder) | 4.18 | 10.7% | ladder 2.18, shipped R4 |
| match-len esc check | 1.0 | 2.6% | mesc fires 4/dec |
| recents body | 0.05 | 0.1% | DEAD (sel-dispatch 1.0 alive) |
| escapes/getenv/misc | 0.02 | ~0% | negligible |
VERDICT: single biggest = match-copy lib calls (10.5/tok, 27%),
already 1.0 calls/tok via dge (R3-shipped). biggest GROUP = guard
fabric (11/tok, 28%) but max single check = 2 (no one fuse wins).
biggest single ALGORITHMIC leg = suffix path 5.0 (13%).
ATTACKABLE, ranked:
1. inline SHORT match copies (take<=8, d>=take): 45.5% of text9
   tokens x ~9.5 saved ~= 4.3/tok (11%). R4 killed OVERLAP-fuse, NOT
   non-overlap-inline: OPEN. RISK: frontend/icache (decode is
   frontend-heavy, R4 bottlenecks delivery 25.4%) -> Air-gate it.
2. last-block generic: 11.8% tok (text9; 12.8% t5, 20.6% t1) x +8 br
   ~= +0.9/tok (2.3%). cause PROVEN sole-reason room==ds (6/6 cells,
   all other guard clauses 0). needs room==ds cap-semantics care
   (R4 comment: generic takes cap_hit early-out, not FAIL path).
3. suffix NULL-hoist micro: lane-NULL check to block entry ~= 1/tok
   (2.5%). bounds check must stay per-take (bitpos advances).
4. recents: DEAD (0.05/tok). c13 d==0/d>w + c16f: fire 0 but
   fail-closed, NOT removable.
5. rep-memmove (131/dec): 0.04/tok, ignore.

## (e) PMU BLOCKED (env, evidenced x2) + staged rerun

- xctrace record: SIGABRT (Instruments Packages lock) then
  spatial-index ENOSPC on save. root vol 100% full, siblings
  churning ~1.2G in minutes (observed 1.3G free -> 0 twice).
  taken% + cycles/tok + delivery/discarded fracs OWED.
- staged (beds tmp/r10memo/pmu/): run_pmu10.sh =
  {branch,call,bottlenecks} x {text9,text5,text1} x r2, P22 opts,
  taskpolicy pin, watchdogs; looper+blobs on NVME. rerun <20min
  once disk stable (memo or lane).
- rough cycles cross-check (NO-CLAIM, loaded box load 10-19):
  690us/dec text9 x 3.2GHz ~= 2.2M cyc ~= 69/tok ~= R4 PMU 69.4.
  consistent, needs PMU truth.

## NEEDS (fix -> memo, <1h when green)

- (a) PMU matrix rerun (staged; needs stable disk). (b) mixed-L5/L9
  same-shape numbers on request (census already run, 6 cells).
  (c) per-path run-hist (fast-vs-generic take dist) if (2) proceeds.
beds: lanes/r10-memo tmp/r10memo/dec-census/ (fwport_dec.py + logs)
+ tmp/r10memo/pmu/ (run_pmu10.sh + interposers + BL notes).

# L1PARITY — skip-parity relaunch validation (prediction-first, 288 cells)
Style: terse fragments. No commits. All under tmp/l1parity/.

## PROVENANCE (inputs consulted, exhaustive)
- READ LZMESH docs (windows only, no search): KICKOFF-CLEANROOM.md off1 lim500;
  docs/03-clean-room-re.md full off1 lim500 + off501 lim800; docs/02-format-spec.md
  lines 1-1001 ONLY off1 lim500 + off501 lim501; docs/10-provenance-and-licensing.md
  ONE WINDOW off133 lim166 (single read, never again); sibling OURS
  LZMESH-cleanroom/tmp/l1src/L1SRC.md off1 lim500 (full 175 lines).
- Apple binaries (wall-allowed): host libcompression via lldb on OWN dlopen harness
  + black-box encode/decode via own harness. TEXT disasm only for site confirm.
- No other LZMESH/LZMESH-cleanroom files. No decompiler output. No nm/otool/r2/ipsw.
- WRITE: tmp/l1parity/ only. PREDICTIONS deck committed BEFORE probes (gen_preds.py math only).

## TARGETS
- T-HOST: /usr/lib/libcompression.dylib via dlopen in own harness (l1parity, l1single).
  msh_encode_buffer file 0x191752B40 (__text+45952), loaded 0x19630EB40 (slide 0x4BBC000,
  __text loaded 0x1963037C0). Take +6752 = 0x1963105A0 (cmp w26). Hash +6864 = 0x196310610
  (ldr x10). Cand +6880 = 0x196310620. Symbols resolved under lldb (wall-allowed).
- Inputs: n1600 all, PRNG xorshift seed 0xC0FFEE, 3B-run fix, V=41.. (L bytes), guards
  S-1=00/P-1=FF, S+L=00/P+L=FF, tail 600..1599 = 0x58 (forces compressed blocks),
  early W=61.. at 72/100 d28 len20/21 (B only). CTRL = TEST with 1B flip at P+3
  (breaks all 6B windows, preserves distribution).

## VERDICT (one paragraph)
SKIP-PARITY-CONFIRMED 287/288 naive (P-visited rule), 288/288 with S-visited refinement.
(a) 265/266 sizes: odd-VIS HIT (delta+2 step1, +6 step2, +1 step3), even-UNV MISS (delta0).
Outlier A-P516: VIS but MISS, lldb VIS+ cand0 + no take, S488 UNV never inserted (fill gap).
Refined rule HIT iff P-VIS AND S-VIS (fill loses skipped; L1SRC fill claim REFUTED, step
formula CONFIRMED). (b) 6/6 lldb takes at VIS (anchor120 even-only flip, anchor121 odd-only
noflip); sizes all -2 via rep0 (early d=test d). (c) 8/8 lldb (L6 miss@UNV, L7+ hit via bx;
L7 break-even size0, L8 -1, L9 -2). (d) 8/8 HIT (d-independence; d8 -4 cheap dist, rest +1).
Decode+MOK 288/288 all3. No refuting counter-cells; P516 refines, not refutes.

## PREDICTIONS DECK (frozen before probes)
- File: PREDICTIONS.csv/md (288 rows). Formula step=1+(pos-anchor)>>8, anchor init1.
- Anchor1 VIS: 1..257 step1 all; 257..511 step2 odd-only; 513,516,519,522.. step3.
- L6 rule: HIT iff P-VIS (guards force neighbor 6B mismatch). L7+@UNV: HIT via P+1+bx1.
- Anchor120 (E100+20): 120..376 step1, 376+ even-only FLIP. Anchor121: odd-only NOFLIP.
- Oracle (naive): HIT iff L1T>L1C (L1 immediate-take costs). Refined: HIT iff take@P (lldb)
  or delta!=0 (profitability varies; L7 break-even needs lldb).

## (a) P-SWEEP 255..520 L6 d28 (266 cells) — sizes + lldb spots
- Meas: L1T vs L1C (single-flip CTRL). MISS delta0 + bytes identical shape (634),
  HIT delta>0 (636/640/635). L0T ~866-872 (tail rep vs literals, confounded, not oracle).
- P255-257 step1-VIS HIT: pred HIT=meas HIT. e.g. A-P255 L1T636 L1C634 d+2 hex6c0271 vs
  6f026f dec1600 MOK1. Transcript results_r5_fixed.csv.
- P258-511 odd/even: pred HIT@odd=meas HIT (+6, e.g. P259 640/634), pred MISS@even=meas
  MISS (0, e.g. P258 634/634). 254/254 exact in 258..511. Transcript results_r5_fixed.csv.
- P512-520 step3: pred VIS={513,516,519}=HIT, else MISS. Meas: 513 HIT+1 (635/634),
  514 MISS0, 515 MISS0, 516 MISS0 (PRED MISS vs pred HIT — outlier), 517 MISS0, 518 MISS0,
  519 HIT+1, 520 MISS0. 8/9. Transcript results_r5_fixed.csv.
- Lldb spots: P501 takes (501,6,28)+(601,999,1) enc635 HIT. P500 takes (603,997,0) only
  enc634 MISS. P519 (519,6,28)+(601,999,1) enc635 HIT. P516 (603,997,0) only enc634 MISS.
  Transcript trace_P501/P500/P519/P516.log (w28,w21,w26 @take+6752).
- Outlier A-P516 drill: VIS log 505..525 = 505,507,509,511,513,516,519,522,525 (516 VIS).
  Cand@516: w28=516 w9=0 (empty) x10=edff464544434241 (V+FFED) x11=5cbc. S488 bucket 5cbc
  same, no overwriters S+1..P-1, no 6B copies. S488 never inserted. Fill@489: w19=488→489
  exit, no store (w19 overwritten by skip calc w19=pos+(w9>>8)). Fill@487: w19=486→487 exit.
  Skipped 488 lost. Table incomplete. Transcript vis_P516.log (414 VIS), cand_P516.log,
  cand_P516b (489 w19=488), cand_P516c (487 w19=486), hashcheck.py outputs.
- Claim A: pred=meas 265/266 naive, 266/266 refined (P+S VIS). Enc/dec: L1T 634-640,
  L1C 634, dec1600 MOK1 all. Transcript results_r5_fixed.csv + traces above.

## (b) ANCHOR-SHIFT (6 cells) — lldb decisive (rep confounds sizes)
- Early fixed: S_e72/P_e100 d28 len20 (A120) / len21 (A121). Bug r4: S_e80 overlap clobbered
  test (take 101,18 anchor119); fixed r5: takes (100,20,28) anchor120 / (100,21,28) anchor121.
  Transcript trace_B1/B2.log (bug) vs trace_B1f/B2f.log (fixed).
- B1 P500 A120 pred HIT (even-VIS flip): meas HIT. Takes (100,20,28)+(500,6,0 rep)+(601,999,1).
  L1T617 L1C619 d-2 (rep saves) dec1600 MOK1. Transcript trace_B1f.log + results_r5.
- B2 P501 A120 pred MISS@501 (odd-UNV): meas MISS@501 (take at 502,5,0 rep partial).
  Takes (100,20,28)+(502,5,0)+(601,999,1). L1T618 L1C620 d-2. Transcript trace_B2f.log.
- B3 P499 A120 pred MISS@499: meas MISS@499 (take 500,5,0). L1T618 L1C620 d-2.
  Transcript trace_B3f.log.
- B4 P502 A120 pred HIT@502: meas HIT (502,6,0). L1T617 L1C619 d-2. Transcript trace_B4f.log.
- B5 P500 A121 pred MISS@500 (even-UNV noflip): meas MISS@500 (take 501,5,0). L1T617 L1C619.
  Transcript trace_B5f.log.
- B6 P501 A121 pred HIT@501: meas HIT (501,6,0). L1T616 L1C618 d-2. Transcript trace_B6f.log.
- Claim B: pred=meas 6/6 via take@P (full len6 iff P-VIS, partial len5 at next-VIS iff P-UNV).
  Rep0 (early d=test d) causes partials + uniform -2 sizes; parity (take pos = VIS) holds.
  Anchor flip CONFIRMED: A120 even-only, A121 odd-only.

## (c) L-SWEEP 6..9 (8 cells) — lldb all, sizes show profitability
- C1 P501 L6 VIS pred HIT: meas HIT (501,6,28). L1T635 L1C634 d+1. Transcript trace_P501.log.
- C2 P501 L7 VIS pred HIT: meas HIT (501,7,28). L1T634 L1C634 d0 break-even. Transcript trace_C2t.log.
- C3 P501 L8 VIS pred HIT: meas HIT (501,8,28). L1T633 L1C634 d-1 save. Transcript trace_C3t.log.
- C4 P501 L9 VIS pred HIT: meas HIT (501,9,28). L1T632 L1C634 d-2. Transcript trace_C4t.log.
- C5 P500 L6 UNV pred MISS: meas MISS (no test take, tail only). L1T634 L1C634 d0.
  Transcript trace_P500.log.
- C6 P500 L7 UNV pred HIT via501+bx: meas HIT (500,7,28). L1T634 L1C634 d0 break-even.
  Transcript trace_C6t.log.
- C7 P500 L8 UNV pred HIT: meas HIT (500,8,28). L1T633 L1C634 d-1. Transcript trace_C7t.log.
- C8 P500 L9 UNV pred HIT: meas HIT (500,9,28). L1T632 L1C634 d-2. Transcript trace_C8t.log.
- Claim C: pred=meas 8/8. Backext take rule CONFIRMED (UNV L6 miss, L7+ hit at P via P+1).
  Profitability: L6 costs (+1), L7 neutral (0), L8+ saves (-1/-2). L0T 866-868. MOK1 all.

## (d) D-SWEEP P501 L6 (8 cells) — d-independence
- D1 d8 S493 pred HIT: meas HIT (501,6,8). L1T630 L1C634 d-4 (small-d cheap). Transcript trace_D1t.log.
- D2 d16 S485 pred HIT: meas HIT size+1 (635/634). Transcript results_r5_fixed.csv.
- D3 d28 S473 pred HIT: meas HIT +1. Transcript results_r5 + trace_P501.log (same P/d).
- D4 d64 S437 pred HIT: meas HIT +1. Transcript results_r5.
- D5 d128 S373 pred HIT: meas HIT +1. Transcript results_r5.
- D6 d256 S245 pred HIT: meas HIT +1. Transcript results_r5.
- D7 d300 S201 pred HIT: meas HIT +1. Transcript results_r5.
- D8 d400 S101 pred HIT: meas HIT +1. Transcript results_r5.
- Claim D: pred=meas 8/8. d-independence CONFIRMED (no L1 filter; all VIS P HIT regardless d).
  Dec1600 MOK1 all. L0T 866.

## FILL REFINEMENT (sibling correction)
- L1SRC "fill inserts EVERY skipped pos, table complete" REFUTED. Lldb: skipped 488 never
  stored (w19 overwritten by skip: w19=pos+(w9>>8), fill range empty for step>1).
  Evidence: cand@516=0 despite S bucket same + no overwriters; w19@487=486, @489=488.
  Consequence: S must be VIS (not just P) for HIT. For d-even step2, S-parity=P-parity so
  P-VIS rule holds; step3 decouples (P516 VIS + S488 UNV = MISS). Step formula itself
  CONFIRMED (VIS log matches 1+(pos-A)>>8 exactly 505..525 + 414 VIS total).
- Port-harness MUST: do NOT fill skipped miss-gaps; only takes/fill-after-take insert.
  Assert takes via S+P VIS, never length rule. Backext <=7 + immediate take stand.

## FILES (all under tmp/l1parity/)
- PREDICTIONS.csv/md (288, frozen pre-probe), gen_preds.py
- l1parity.c, l1parity, results.csv (=r5), results_r1_rawfail/r2_fullctrl/r3_singleflip/r4_earlybug/r5_fixed.csv, analyze.py, analyze_r5.txt
- l1single.c, l1single, hashcheck.py
- trace_one.py, trace_vis.py, trace_cand.py, trace_*.log (19 takes), vis_P516.log, cand_P516*.log
- L1PARITY.md (this)

## UNRESOLVED
- U1 Profitability model (token+dist cost vs L/d): L6 costs, L7 neutral, L8+ saves, d8 saves.
  Exact byte arithmetic (Huffman + token + suffix) not derived; sizes used as oracle with lldb
  tiebreak. Needed for size-only ports, not parity.
- U2 Rep partials (B2/B3/B5 len5 at next-VIS): rep0 extends from visited P+1, yielding len5
  not len6. Full vs partial take grammar for UNV P with rep-available noted, not formalized.
- U3 Step3+ visits beyond 525 (522,525,528..): formula predicts step3/4+; VIS log ends 600
  (tail take). Gap pattern (2-3 unvisited between visits) sampled to 525 only. S+P rule covers.
- U4 Early d=test d rep confound: B used d28=d28 (rep path). Hash-only anchor-flip (early d≠test d)
  not run; parity via rep-VIS still confirms step, but hash-path flip isolation open.
- U5 A-P516 S-insertion edge: S488 UNV lost; S odd-VIS inserted. Even-VIS S in step3 (e.g. S516
  for P544?) insertion + HIT predicted but unrun. S+P rule predicts HIT iff both VIS.

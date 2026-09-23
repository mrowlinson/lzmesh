# GAP-10 — OF-08 hash_bits residual W1+W2+W3 (gap10-RELAUNCH)
103 firm cells + 3 VOID + 3 artifact cells. 60 HIT / 43 MISS. MOK 103/103 (0 fails).
Leg: host27 ONLY (/usr/lib/libcompression.dylib, dlopen). Single-build; XBLD3 covers breadth.
Harness: g10_codec.c (dlopen, own code) + g10_run.py (gens + S2.8 walk + runner).
Transcripts: g10_run.log (231 lines), g10_cells.jsonl (103 recs), w3_lldb.L5/L9.log.
Decks (all pre-committed): GAP10-pred.md (54) + -X.md (24) + -X2.md (26) + -X3.md (5).
Dir: 162MB (cell .in/.enc/.dec bytes kept as evidence).

## Controls (all HIT)
- decsz(E05)=65536, encsz(E05)=1388428 (match spec). encsz: E00=323468, E01=1372044, E09=8728460.
- E05-E01 encsz = 16384 EXACTLY. Candidate for "+16384" sighting: scratch-size arithmetic, not output growth.
- NULL-scratch vs explicit-scratch: byte-identical (341/339 @onset).

## W1 sub-16K step observability — VERDICT: unobservable, two independent nulls
- W1 PX as-designed VOID-as-observable (9/24 HIT): nblk=(1,1) ALL 24 cells; L0 (no matcher)
  diverges identically (W1-01/05/09 MISS). Single block spans input; +1B flips header+tail trivially.
- Multi-block forcing FAILED below 16K: M60/M80/R4/R8/R12/R16/R24/R32 @8191 ALL single-block
  (W1Y 1/6, W1Yb 3/6; R8 blk1raw=9579 @10-14K; R12 blk1raw=9265 @14336). Budget 16384 covers all.
- W1X size-ladder 4/9: FLAT all 9 (votes 0-1/6; ctrls L0 0/6). No discontinuity @2047/4095/8191 any level.
- W1W density-gated ladder 2/5: R8MIX (word-rich) STILL FLAT (0/6, 1/6, 2/6). Density hypothesis REFUTED.
- W1Xb sensitivity 3/4: ladder FIRES R8@16383-L9 (4/6 STEP HIT), flat R8-L5 (0/6) + R8@131071-L9
  (0/6, clamp); T@16383-L9 MISS (2/6, single-block insensitive on repetitive text — caveat).
- W1Z-1/2/3: VOID (no carrier with blk1raw<8183 exists @8191).
- W1 verdict: hb 15->16->17->18->19 produce NO measurable output change below 16K (byte-compare
  structurally void + size-ladder null + density-refuted). S5.7.d wording: append unobservable-below-16K note.

## W2 clamp-21 upside — VERDICT: flat confirmed, discriminator perfect
- W2b R8 clamped 6/6 HIT: AGREE @131071/262143/524287 + ctrls. fb sha 8b096309a639bc7e stable
  131K-524K (hb21). nblk 4/7/11.
- W2 T-clamped: W2-03/04/05/08/09/10 HIT (multi-block AGREE, fb sha 17fe268f stable 524K-2M);
  W2-01/02/06/07 MISS = single-block-confounded (T single block to ~300K), superseded by W2b.
- W2Xb unclamped 6/6 HIT — PERFECT DISCRIMINATOR:
  L9 DIV @16383 (7762v7776B) / @32767 (15346v15344) / @65535 (29851v29892);
  L5 AGREE @all three (fb sha 57725d02 stable).
- First-block bytes = FUNCTION OF hb: hb19 -> 2c3e6fb0 (W2Xb-1.F == W2Xb-2.P); hb21 -> 8b096309
  (W2Xb-3.F == all W2b). Mechanism confirmed beyond verdict.
- W2 T-unclamped W2X: 3 confounded-HIT (nblk=1, void weight) + 3 MISS (same confound). Superseded by W2Xb.
- W2 verdict: clamp-21 flat 131071-2097151; formula+clamp+level-scope SUPPORTED. OF-08 behavior pinned.

## W2SB/W3X L5-vs-L9 onset — VERDICT: onset (256,512], exact 465 on T s3
- W3X 4/4 HIT: AGREE@128 (134B) + @256 (214B); DIV @512 (359v360) + @2048 (504v504, same len diff bytes).
- Onset bisect (uncommitted measurement): 464 AGREE (340/340) -> 465 DIVERGE (341/339). firstdiv byte 7
  = footer_offset field: parse differs already in block layout. nblk 1/1. hb=13 both (pure lazy-depth effect).
- W2SB: W2-11 MISS (DIV already @1024: 492v495, L9 BIGGER +3); W2-12..15 HIT (DIV); P64 5/5 AGREE HIT
  (97B constant ALL sizes 1K-4M both levels — trivial parse level-invariant).
- W3-06 MISS (DIV@8192 636v636 same-len-diff-bytes), W3-07 HIT. Same-len DIV exists: size-ladder blind to it.

## W3 growth / +16384-cause — VERDICT: no +16384 event 128B-4M; mechanism = parse-diff, same nblk
- W3-01..05: delta +3/-6/-8/-14/+62 @16K/64K/256K/1M/4M (3/5 HIT on delta<=0; MISS @16K,4M = sign flips,
  small magnitude). nblk EQUAL L5/L9 at every N (1,1,1,2,2 / 4,4). W3-10 PRED (no clean +16384 step;
  same block counts) HIT.
- No 16384-scale size event anywhere 128B-4M on T/P64/R8. CR-322 +16384 NOT reproduced on host27.
  Candidate: E05-E01 encsz = 16384 exactly (scratch arithmetic) — flag for owner lane.
- W3-08 HIT (artifact): lldb both levels enter compression_encode_buffer @ __TEXT.__text+332312
  (slid 0x1963549d8); x5=0xe05/0xe09; x3=0x1d1=465; x1=0x5d5; x4=NULL. First-div block idx 0.
  Transcripts: w3_lldb.L5.log, w3_lldb.L9.log.
- W3-09 HIT (artifact): explicit-scratch post diff L5-vs-L9 @465: 483 bytes differ over 1388428 common
  prefix; first@8956 last@367776; non-fill L5=58803 L9=58802 (of 1388428/8728460). Lazy-state differs.
  Files: w3_scratch.L5(.post), w3_scratch.L9(.post), w3_onset.in/.L5/.L9.

## Writer design (OF-08 row update)
S5.7.d wording: formula + clamp 18 (L1/L5) / 21 (L9) + L0-exempt (no matcher) + unobservable-below-16K
note (single-block structural + ladder nulls) + level-scope. Evidence lines: W2Xb 6/6, W2b 6/6,
W1X/W1W nulls (18 ladders), onset 465, delta curve, encsz table. Behavior-pinned; wording-residual CLOSED (host27 leg).

## Unresolved list
1. Micro-cause of sub-16K null (no collision flips? size-neutral flips?): needs token-level diff (GAP-07 B2). Same-len DIV exists (W3-06, W3X-1) so ladder-blind flips possible; R8MIX null bounds them to no-len-effect.
2. +16384 (CR-322/323): absent host27 128B-4M T/P64/R8. Content- or build-specific; needs XBLD3 row (GAP-03) or owner-lane spec-query. encsz 16384 coincidence flagged, not claimed.
3. Second-build breadth (all GAP-10 claims host27-only): XBLD3 rows (GAP-03).
4. T@16383-L9 ladder 2/6 (W1Xb-4 MISS): single-block ladder sensitivity content-dependent; T-step verdict at 16K rests on confounded PX only. Rerun w/ GAP-07 tokdump when available.
5. Onset monotonicity assumed in (256,512] bisect (464/465/466 checked; flicker above not excluded).

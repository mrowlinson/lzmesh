# CEILINGSRC8 — mechanism-hunter: block-budget OVERSHOOT (+2..+59) law + code site

Wall: KICKOFF o1/l300; 03 o1/l500+o501/l500+o1001/l500(full1200);
02 o1/l500+o501/l501(1-1001); 10 o133/l166 ONCE closed, never again;
sibling CEILINGSRC5 o1/l300(full144), CEILINGSRC6 o1/l300(full113).
No search/grep/rg LZMESH docs. Writes tmp/ceilingsrc8/ only. No commits.
Style: terse fragments. Own harness + own scripts only (siblings' code never read).

Targets (analyzed in place, never copied):
- T-stat: iOS 26.5 sim libcompression.dylib arm64, 961088B,
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e,
  621 syms, Pal predecessor (structure; bitstream truth = host).
- T-dyn: host dyld-cache libcompression.dylib arm64e, macOS 27.0 arm64,
  UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50, load 0x196303000 (this boot),
  msh_encode_buffer [0x19630eb40-0x196310a9c), MshEncoderFlush [0x196310a9c-0x196311440)
  (lldb-resolved names; dispatch-step landed exact same entry).
- enc_scratch 1388428, dec_scratch 65536 (own linktest).

Q: overshoot = last-token cost? terminator? rounding? state formula?

## 0. Answer up front

- Full-block overshoot is terminator FRINGE ONLY: +2/+3 (term lc 1B) or +6/+7 (term lc 5B).
  Never lit-overshoot: terminator lit-run fills remaining budget EXACTLY (run == rem).
  No other full values possible. Last real token fully inside budget. NOT last-token cost.
- Final-block overshoot = (E - stop) + fringe, E = input end, stop = pos+rem after last
  real token. E-stop = landing-over + [0,8], landing = scan exit w28*.
- Scan: no-match advance w28 += ((w28-pos)>>8)+1. Loop iff w28 < stop AND w28+9 <= E
  (STRICT <: ccmp-#2 exits on ==). Exit -> absorb iff w28+9 > E else split.
- stride* = rem>>8 + 1 at crossing. Few-token -> big rem -> big stride -> landing far
  past stop -> large overshoot (+59). Many-token -> small rem -> stride 1 -> lands ON
  stop -> small overshoot (+10/+11). L0: no scan, w28 = pos+rem direct.
- Check AFTER real-token emit (epilogue recomputes stop), BEFORE terminator emit
  (terminator emitted by Flush AFTER decision, covering [pos,x1)).
- Collapse window = absorb-branch taken AND sum >= 62480 -> Flush -1 -> WHOLE-RAW
  (no split retry). Window = [62480-crossing, L*+8]. SRC5-U1/SRC6-U1 CLOSED.
- Byte-identity margin: ZERO. Port must reproduce exactly (stride, strict <, +9s,
  exact fill, lc 257/258 boundary, stop-init quirk, S5.4.d, whole-RAW fallback).

## (a) Overshoot law

### A1. Full overshoot: fringe only, 4 values

Terminator (rep0 L2, emitted by Flush) covers run R lits. Cost = R + lc(R) + 1, no dc.
lc(R): R<=257 -> 1B (extra=R-3<=254); R>=258 -> 5B (ff+u32).
Split Flush: x1 = pos+rem -> R = rem EXACTLY (live-verified all levels).
over_full = 1 + lc(rem) (+1 iff stream-first block: literals[0] never spent).
- rem<=257: +2 (non-first) / +3 (b0). rem>=258: +6 / +7. Nothing else exists.
- Observed: +7,+6 (F1); +3,+2,+2,+6 (F2); +7 (L0/L1). No +4/+5/+8+ anywhere (20 cells).

### A2. Final overshoot: (E-stop) + fringe

Absorb Flush: x1 = E -> R = E-pos. sum = spent + R + lc(R) + 1 (+1 first).
over_final = (E - stop) + 1 + lc(E-pos) (+1 first). E-stop = (L*-stop) + k, k in [0,8].
- F1-T1: E-stop 33 = 25+8, fringe 7 -> +40. F1-T2: 53 = 45+8, +6 -> +59.
- F2-T1/T2/T3: E-stop 8 = 0+8, fringe 3/2/2 -> +11/+10/+10. F2-T4: 23 = 15+8, +6 -> +29.
- L0: 8 = 0+8, +7 -> +15. L1: 17 = 9+8, +7 -> +24.

### A3. Stride law: L*-stop in [0, stride*-1], stride* = rem>>8 + 1

rel = w28-pos at crossing ~= rem (last real token end -> stop). Stride (rel>>8)+1.
- F1: rem 10315/32768/62448/61912 -> stride* 41/129/245/242; L*-stop 25/45/100/149. OK.
- F2: rem 47/139/166/8173 -> stride* 1/1/1/32; L*-stop 0/0/0/15. OK (stride 1 forces 0).
- L0: no scan, L* = pos+rem forced (w28 direct). L1: rem 16384 -> stride* 65; L*-stop 9. OK.

### A4. 20-cell table (own harness; last/first per edge)

F1 = alph96/seed1234/L5 (few-token). F2 = alph64/seed999/L5 (many-token). stop/pos/rem
lldb-measured (F1-T1, F2-T1, F2-T4b3, L0, L1) else exact-inferred (stop = full ds cumsum;
L* = E-last-8, T3/T4-F1 natural L* from collapse-window end; parenthesized).
fringe F = 1+lc(+1 first). E-last = last absorb end (T3/T4-F1 S5.4.d-truncated, marked *).

| # | cell | blk | tc | pos | rem | stop | stride* | L*-stop | E-last | E-stop | F | overF/overL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | F1-T1 last | b0 | 3 | 6055 | 10315 | 16370 | 41 | 25 | 16403 | 33 | 7 | +40 FINAL |
| 2 | F1-T1 first | b0 | 3 | 6055 | 10315 | 16370 | 41 | 25 | - | - | 7 | +7 full |
| 3 | F1-T2 last | b1 | 1 | (16370) | (32768) | (49138) | (129) | (45) | 49191 | 53 | 6 | +59 FINAL |
| 4 | F1-T2 first | b1 | 1 | = | = | = | = | = | - | - | 6 | +6 full |
| 5 | F1-T3 last* | b2 | 1 | (49138) | (62448) | (111586) | (245) | (100) | 111611* | 25* | 6 | +31 FINAL |
| 6 | F1-T3 first | b2 | 1 | = | = | = | = | = | - | - | 6 | +6 full |
| 7 | F1-T4 last* | b3 | 2 | (112118) | (61912) | (174030) | (242) | (149) | 174055* | 25* | 6 | +31 FINAL |
| 8 | F1-T4 first | b3 | 2 | = | = | = | = | = | - | - | 6 | +6 full |
| 9 | F2-T1 last | b0 | 90 | 15961 | 47 | 16008 | 1 | 0 | 16016 | 8 | 3 | +11 FINAL |
| 10 | F2-T1 first | b0 | 90 | = | = | = | 1 | 0 | - | - | 3 | +3 full |
| 11 | F2-T2 last | b1 | 287 | (47444) | (139) | (47583) | (1) | (0) | 47591 | 8 | 2 | +10 FINAL |
| 12 | F2-T2 first | b1 | 287 | = | = | = | = | = | - | - | 2 | +2 full |
| 13 | F2-T3 last | b2 | 547 | (107660) | (166) | (107826) | (1) | (0) | 107834 | 8 | 2 | +10 FINAL |
| 14 | F2-T3 first | b2 | 547 | = | = | = | = | = | - | - | 2 | +2 full |
| 15 | F2-T4 last | b3 | 458 | (160203) | (8173) | (168376) | (32) | (15) | 168399 | 23 | 6 | +29 FINAL |
| 16 | F2-T4 first | b3 | 458 | 160203 | 8173 | 168376 | 32 | 15 | - | - | 6 | +6 full |
| 17 | L0-T1 last | b0 | 1 | 1 | 16384 | (16384q) | scanless | 0 | 16393 | 8 | 7 | +15 FINAL |
| 18 | L0-T1 first | b0 | 1 | = | = | = | - | 0 | - | - | 7 | +7 full |
| 19 | L1-T1 last | b0 | 1 | 1 | 16384 | (16384q) | (65) | (9) | 16402 | 17 | 7 | +24 FINAL |
| 20 | L1-T1 first | b0 | 1 | = | = | = | = | = | - | - | 7 | +7 full |

(q: stop-init quirk: stop stays 0x4000, never recomputed (zero real tokens); split still
at pos+rem = 16385. L1 scan compares vs stale 16384.)
F2 b1/b2 pos/rem inferred from lldb full-block Flush logs (remv.log: b1 47444/139,
b2 107660/166) + prefix-identical last/first (same stops verified F1-T1/F2-T1 live).
F1-T2/T3 pos/rem exact (tc=1/2 RAW dumps: single token => pos=blockstart, rem=budget;
T4 t0 cost 536 => rem 61912).

### A5. Window proofs (predicted BEFORE run from model; all exact)

- W1 F1-T1: predicted absorb ends [16363,16403] (41 = stride), overs +0..+40, +0 at
  16363 EXACT, split at 16404 frozen b0 16370/+7. MEASURED EXACT all 49/49 n
  (win_t1_f1.log). Landing 16395 = 16354+41 verified live (w28).
- W2 F2-T1: predicted split at 16017, overs linear +1/end, +0 at 16005, +11 at 16016.
  MEASURED EXACT 16/16 n (win_t1_f2.log). Landing 16008 = stop verified live.
- W3 L0: predicted window ends stop+8 = 16393 (scanless, w28 = pos+rem).
  MEASURED: last1 16393 (+15), first2 16394 split at 16385. EXACT.
- Tail-content blindness: 33B tails (6 contents incl zeros/A-run) ALL absorb +40;
  34B tails ALL split at 16370/+7 (tailtest.py). Decision = f(prefix, E). No lookahead
  beyond E. (34B random tails encode b1 as COMP vs orig RAW34: split POINT same.)

### A6. Collapse windows re-derived (SRC5-U1/SRC6-U1 closed)

Absorb iff E <= L*+8. Absorb-Flush fails S5.4.d iff sum(E) >= 62480. No retry:
fail -> whole-input single RAW (enc = n+6). Window = [62480-crossing, L*+8].
- T3-F1: sum(E) = E-49132 >= 62480 <=> E >= 111612 (start EXACT). L* = 111694-8 =
  111686 = stop+100 (stride* 245: OK). Start-tail 26 = 62480-62454 (full sum).
  End-tail 109 = 100+9. Width 83. EXACT.
- T4-F1: sum(E) = E-111576 >= 62480 <=> E >= 174056 (start EXACT). L* = 174179 =
  stop+149 (stride* 242: OK). Tails 26/158. Width 132. EXACT.
- seed99 (SRC6 nums): 41B window => L*-stop = 58, start-tail 26. Consistent.

## (b) Code site

BEFORE-or-AFTER: check AFTER each real-token emit (epilogue recomputes stop), BEFORE
terminator emit (Flush emits terminator AFTER decision). Scan itself emits nothing.

### B1. Site table (Pal file-addrs; host = load this boot + offset from msh entry)

| site | Pal (file) | host (load; +off) | role |
|---|---|---|---|
| budget init | 0x1bc58 mov w12,#0x4000 | 0x19630ec6c (+0x12C); lldb-named fn | rem/stop init |
| L0 path | 0x1c280-90 | 0x19630edb8-c8 (+0x278) | w28 = pos+rem, no scan |
| token epilogue | 0x1c230-5c | 0x1963108f8-924 (+0x1DB8) | rem--, stop = pos+rem (caps), w28+=len, test |
| skip S1 (L5) | 0x1d8dc-fc pattern | 0x19630f508-28 (+0x9C8) | stride (rel>>8)+1, strict-< test |
| skip S2 (L9) | (same pattern) | 0x19631045c-7c (+0x191C) | same stride, other loop target |
| skip S3 (L1) | (same pattern) | 0x196310660-74 (+0x1B20) | same stride, jumps to epilogue-test |
| test2 | 0x1d900-04 | 0x19631093c-40 (+0x1DFC) | absorb iff w28+9 > E |
| split prologue | 0x1d908-40 | 0x196310944-7c (+0x1E04) | x1 = pos+(rem or 0), bl Flush |
| absorb | 0x1d960-68 | 0x1963109b4-bc (+0x1E74) | x1 = E, bl Flush |
| Flush entry | 0x1da44 | 0x196310a9c (+0x1F5C) | MshEncoderFlush |
| S5.4.d | 0x1db3c-5c | 0x196310ba0-bc (+0x2060) | (tc+lc+litc+5dc)>>4 > 0xF40 -> -1 |
| budget double-cap | 0x1dc44-58 | 0x196311388-9c (+0x2848) | B = min(B<<1, 0xF3F0), reset, rc 0 |
| whole-RAW fallback | 0x1d984+ | 0x1963109d8+ (+0x1E98) | Flush -1 -> single RAW (collapse) |

Decomp refs (tmp only): pal_encode.pdg.txt:671 (stride), :163-165 (absorb
`if (uVar13 < uVar30 + 9U) Flush(ctx,arg4)`), :375-388 (test2/split, NOTE line 385
INVERTS the rem<=39 condition: ghidra ccmp bug; disasm rules); pal_flush.pdg.txt:127
(S5.4.d `>> 4 < 0xf41`), :393-408 (cap+reset+rc).

### B2. Disasm + bytes (host; Pal identical modulo regalloc/PAC)

Skip S1 + strict-< (host 0x19630f508, bytes `ea0f41b9 8903084b 9323490b 7c060011
89270011 9f030a6b 2231437a 69c5ff54`):
```
ldr w10,[sp,#0x10c]   ; stop
sub w9,w28,w8         ; rel = w28-pos
add w19,w28,w9,lsr #8 ; + stride base
add w28,w19,#1        ; w28 += (rel>>8)+1
add w9,w28,#9
cmp w28,w10           ; vs stop
ccmp w9,w3,#2,lo      ; if w28<stop: vs E; else flags:=C (exit!)
b.ls <match-check>    ; continue iff w28<stop AND w28+9<=E
b <test2-via-47c>     ; exit (also on w28==stop: #2 forces it)
```
Test2 + split/absorb (host 0x19631093c, bytes `3f01036b a8030054`):
```
0x19631093c: cmp w9,w3        ; w28+9 vs E
0x196310940: b.hi absorb      ; absorb iff w28+9 > E
split: max(tc,lc); rem<=39||max<0x4000 ? rem : 0  (host 0x196310944-64)
  add x0,sp,#0x38; add w1,w9,w8   ; x1 = pos+rem
  bl MshEncoderFlush              ; 0x19631097c
absorb: add x0,sp,#0x38; mov x1,x3; bl MshEncoderFlush  ; 0x1963109b4-bc
```
Epilogue (host 0x1963108f8, 40B in host_bytes.log): rem--, max(tc,lc),
stop = (max<0x4000) ? pos+rem : pos, [0x104]/[0x10c] store, w28+=len, loop-test.
S5.4.d (host 0x196310bb8, bytes `087d0453 1f013d71`):
`lsr w8,w8,#4; cmp w8,#0xf40; b.hi fail(-1)`. Pal 0x1db54-5c same.
Cap (host 0x196311388, bytes `087e9e52...` mov w8,#0xf3f0): B = min(B<<1,62448).

Pal equivalents (file): skip 0x1d8dc (bytes in pal_encode_buffer.objdump.txt);
test2 0x1d900 (`6b03013f cmp; 540002e8 b.hi`); split 0x1d908-40; absorb 0x1d960-68;
S5.4.d 0x1db54-5c (`53047d08 lsr; 713d011f cmp #0xf40`); cap 0x1dc4c-50
(`531f7908 lsl; 529e7e09 mov #0xf3f0`).

### B3. How the 1-byte flip works (F1-T1, traced)

Stops after t0/t1: (348,16030,16378), (6055,10315,16370). Scan 6055-> landings ...,
16354 (stride 41) -> 16395: 16395 >= 16370 exit. test2: 16404 vs E: E=16403 absorb
(Flush 16403: term run 10348, over +40); E=16404 split (Flush 16370: run 10315, +7).
Stride jumped OVER stop; no landing ON stop (vs F2 stride-1 landing exactly on it).

## (c) lldb confirm (own harness; break at stop/test2/Flush; auto-continue logs)

Runs (this boot; addrs = host loads above):
- exp1_last1 (F1 n=16403): stops (348,16030,16378),(6055,10315,16370);
  test2 w28=16395,w9=16404,E=16403 -> absorb; Flush x1=16403,pos6055/rem10315/stop16370.
- exp1_first2 (F1 n=16404): same stops; test2 w28=16395,w9=16404,E=16404 -> SPLIT;
  Flush x1=16370 (pos+rem); b1: test2 16396/16405/16404 absorb; Flush x1=16404,
  pos16370/rem32768 (doubled!)/stop49138.
- exp1_f2last/first (F2 16016/16017): stops incl (15961,47,16008); test2 w28=16008
  both; 16017>16016 absorb / 16017<=16017 split; Flush x1=16016 / 16008.
- remv (F2 n=168400): b0..b3 Flush (pos/rem): 15961/47, 47444/139, 107660/166,
  160203/8173 (predicted >=3840: HIT); b4 tail absorb rem 62448.
- remv (L0 n=16394; L1 n=16403): b0 Flush pos1/rem16384/stop16384 (quirk: stop init
  0x4000 never recomputed; split at pos+rem=16385). L1 scan exits >=16384, L*=16394.
- skipid (F1 n=16403): S1-test 2350 hits, S2/S3 zero. L5 = S1 only.
- host_bytes.log: instr bytes + image list (UUID/load above).

## (d) Verdict

### Pseudocode port MUST implement (exact; zero margin)

```
B = [16384, 32768, 62448, 62448, ...]   # per block index; double-cap in Flush
stream start: recent = [1,1,1,1]; literals[0] = input[0]; pos = 1
per block (start S, budget B):
  rem = B; stop = (S==0 ? 0x4000 : S+B)   # QUIRK b0: 0x4000, not 1+B
  w28 = (S==0 ? 1 : S)
  if level == 0: w28 = pos+rem; goto TEST2   # no scan, no match-find
  LOOP:
    if w28+9 > E: goto ABSORB
    m = find_match(w28)                        # level-specific (rep/hash/lazy)
    if m: emit token; spend lit+lc+1(+5 dc); rem -= cost; pos += lit+len
          stop = (max(tc,lc) < 0x4000) ? pos+rem : pos
          w28 = match_end
    else: w28 += ((w28-pos)>>8)+1              # skip stride; levels share formula
    if w28 < stop and w28+9 <= E: goto LOOP     # STRICT < (ccmp #2 exits on ==)
  TEST2:
    if w28+9 > E: goto ABSORB
    x1 = pos + ((rem <= 39 or max(tc,lc) < 0x4000) ? rem : 0)  # split
    goto FLUSH
  ABSORB: x1 = E
  FLUSH(x1):
    if x1 > pos: emit terminator rep0-L2 covering [pos,x1)   # run = x1-pos
    if (tc+lc+litc+5*dc)>>4 > 0xF40: return -1   # S5.4.d -> WHOLE-INPUT single RAW
    COMP-or-RAW block; per-block raw fallback if COMP >= raw span
    B_next = min(B<<1, 62448); zero counts; pos = stop = x1... rem = B_next
    stop_next = x1 + B_next; continue next block (S = x1)
  after loop: whole-RAW if total > input (S5.3.4, other track); append ff
over_full = 1 + lc(rem) (+1 b0); over_final = (E-stop) + 1 + lc(E-pos) (+1 b0)
lc(R) = 1 iff R <= 257 else 5
```

### Byte-identity margin: NONE (must match overshoot exactly)

- Split pos is exact-fill (run == rem): +-1 lit -> different ds, different tail,
  different downstream bytes. Leading-block prefix proof (own: b0 frozen 16370/+7
  for n=16404..16600+; SRC6 36104B ident) requires identical splits.
- Landing arithmetic exact: stride +1, strict <, +9 (two tests), ==/<= edges:
  1B input change flips absorb/split (all 10 edges). A port off by one in any
  constant fails byte-identity on every edge cell.
- Valid-but-different splits still decode (format-legal), but byte-gate fails.
- MUST-NOT port: tot/margin/n thresholds (tots consequence; verified tot = sum +
  round32 waste + 2576; max tot family-dependent 65136/65168).

## Evidence lines (cells; logs in dir)

F1: T1 16403:+40F/16404:+7f; T2 49191:+59F/49192:+6f; T3 111611:+31F*/111695:+6f;
T4 174055:+31F*/174188:+6f. (F=FINAL/f=full; *=S5.4.d-truncated.)
F2: T1 16016:+11F/16017:+3f; T2 47591:+10F/47592:+2f; T3 107834:+10F/107835:+2f;
T4 168399:+29F/168400:+6f.
L0-T1: 16393:+15F/16394:+7f. L1-T1: 16402:+24F/16403:+7f.
Windows: F1-T1 [16363,16403] 41 ends +0..+40 (win_t1_f1.log 49/49);
F2-T1 [16005,16016] 12 ends +0..+11 (win_t1_f2.log 16/16);
collapse T3 [111612,111694] 83B, T4 [174056,174187] 132B (sums 62480..).
Live: stops (348,16030,16378),(6055,10315,16370) F1; landing 16395 (stride 41 jump);
F2 landing 16008 = stop (stride 1); rem 47/139/166/8173 F2; 16384/16384 L0/L1.
Determ: re-enc byte-ident spot (F1-T1 pair); roundtrip match=1 all 20+ cells;
prefix: b0 frozen post-split (F1-T1 16404..16408+16600).

## Unresolved

- U1 CLOSED (collapse-window END = L*+8; start = 62480-crossing; no-retry proven).
- U2 CLOSED (overshoot predictor = stride/fringe/law above; exact).
- U3 (new, narrow): lc 257/258 boundary (rem exactly 257 vs 258 -> +2/+3 vs +6/+7)
  not directly observed (rems seen: <=166 or >=3584). Predict from code (Flush
  escape `cmp extra,#0xff` sites); needs crafted-rem hunt.
- U4: rem<=39-vs-cap branch (split end = pos+0 when max>=0x4000 and rem>39):
  disasm-faithful in pseudocode, never observed (max tc/lc 547/684 << 16384).
  Reachability needs 16K-token block (2B-match soup?); ghidra inverts it (bug noted).
- U5: final-fringe != full-fringe case (rem<=257 but E-pos>=258): predicted by code,
  not observed (all pairs share fringe). Narrow; harmless (formula covers).
- U6: L9 scan (S2) stride insns identical (dump-verified) but no L9 landing measured
  (L9==L5 here: SRC5; F2-T3 2B diff is hash-size, not stride). One L9 lldb run would close.
- U7: HUFFMAN token/lens contents still undumped (counts+Flush-rems only; SRC5-U5/
  SRC6-U4 persist). Not needed for overshoot (counts + live rem suffice).
- U8: S5.3-step-4 (total>input -> whole RAW) site not isolated (distinct from S5.4.d
  path above); other track. Collapse-per-block-RAW boundary (tail COMP/RAW) untouched.

## Files (tmp/ceilingsrc8/; no commits)

probe.c probe gen.py sweep.py bisect_edge.py winsweep.py tailtest.py linktest.c
cell96_*.log (F1 8) cell64_*.log (F2 8) cellL*.log (L0/L1 4) win_t1_f1.log win_t1_f2.log
pal_encode_buffer.objdump.txt pal_flush_append.objdump.txt pal_encode.pdg.txt
pal_flush.pdg.txt host_msh.objdump.txt host_bytes.log skipid.log exp1_*.log remv.log
find_msh_lldb.py dis_entry.py dis_at.py loc/dd/dd2/dd3/bytes/skipid/exp1_*/remv scripts
e*.bin e*.lz t*.bin t*.lz f2_*.bin tail.bin win.bin sweep.bin bisect.bin
CEILINGSRC8.md (this file).

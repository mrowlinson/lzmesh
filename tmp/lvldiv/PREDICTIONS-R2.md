# LVLDIV PREDICTIONS-R2 — frozen pre-probe
date: 2026-09-17T02:10Z. track: cleanroom lvldiv-relaunch. wall: intact.
reads: KICKOFF; docs/03 full; docs/02 1-1001; docs/10 o133 l166 once; LVLPARITY.md only. no search. no other reads.
prior tmp/lvldiv/* NOT read (failed attempt). this file precedes all R2 probes. verify: ls -l --time-style=full.
style: terse fragments.

## §0 method / counts
- tool R2: own dlopen harness divprobe2.c on /usr/lib/libcompression.dylib + own block parser divparse2.py + lldb own-harness Apple-TEXT-only.
- cells: 42 (7 replicate + 22 shrink + 5 finder + 5 chooser + 3 L9/L0). levels: E00 E01 E05 E09 only. runs: 42*4=168 enc + 168 dec(E05) = 336 ops.
- decode: every accepted cell via 0xE05. MOK = declen==inlen && memcmp==0. pred MOK 168/168.
- fnv: FNV-1a 64 hex of enc bytes. exact hex UNPREDICTABLE for new inputs. pred = cluster + size-order + token-diff, NOT hex. ref fnv from LVLPARITY listed as anchor only (different input bytes → hex mismatch expected, cluster must match).
- block-parse: tag/decoded_size/bit_off/foot_off/footer(tc/lc/litc/dc/modes) + token-short decode for RAW/REPEAT token streams. HUFFMAN token streams: counts only (no lane reader — U8 carry).
- lldb targets: SH-T03-3 + FD-REP1. pred: distinct E01/E05 impl addrs, level in x5, E01 skips rep1+/lazy, E05 takes lazy branch.

## §1 per-pair DIVERGENCE RULE predictions (to be settled)
- P-R01 (E01-vs-E05): two sub-rules. (i) FINDER: L1 single-hash + rep0-only, misses rep1/2/3 reuse → recodes new-dist where L5 reuses. triggers on multi-D cycles (≥2 distinct D, ≥2 reuses). (ii) LAZY: L1 keep-p always, L5 switches p→p+1/p+2 when rival beats by cost. triggers on fork cells (rival +5..+8 longer, nearer D). predicts 6/7 RD diverge E01!=E05, E05==E09.
- P-R59 (E05-vs-E09): identical except dense-short-match low-alpha random (alpha ≤4, len ≥512). mechanism: L9 +1 full hashed search finds different short matches. predicts RD-LIT08 + SH-LIT-1/2 + L9-A4-2048 + L9-A2-1024 diverge E05!=E09 (4-way with E00/E01 distinct), all other 37 cells E05==E09.
- P-R00 (E00-vs-rest): E00 literals-only+Huffman (CMP tc=1 dc=0 litc==dec, else RAW). differs iff rest codes ≥1 real match. predicts E00 distinct on all 42 except L0-CTRL + SH-R05-0 (all-RAW identical) + maybe SH-C06-0 tie if raw.
- P-GATE (raw-fallback): single-short-match cells stay RAW all-levels (enc=in+6). predicts SH-R05-1 (single-gap) + SH-R05-0 + L0-CTRL all-4 identical RAW.
- P-MIN (no 9-floor): fresh mlen 7/8 coded in-block (not blocked). predicts SH-T03-3 + CH-* show fresh mlen <9 in tokens where geometry forces.
- P-BE (backext same): L1/L5 both absorb ≤7 (maybe 8 via direct-find). predicts no E01/E05 split attributable to backext alone.

## §2 cell catalog (pred cluster; pred sizes; pred token-diff; pred parse)
### Group A replicate (ref fnv = LVLPARITY anchor, hex mismatch OK, cluster must match)
- RD-C06 | in ~640: 520B rnd(seed6) + tail 2 competing reps (11B D500 vs 6B D100+reseg). ref E01 630 00fee38d / E05 626 c90eb920. pred {E00}vs{E01}vs{E05=E09}. E05<E01 by 2-6B. t0 reseg (lit~518+11 vs lit~511+6+extra). tc 4v5, dc 3v3. MOK 4/4.
- RD-R02 | in 672: 64B rnd(seed2) + 608B alt 32B copies D16/D32 (19 chunks). ref E01 464 4af12dde dc9 / E05 461 77bec94f dc3. pred 3-way. E05<E01 2-4B. first-diff t2: E01 fe/new vs E05 cf/rep1. tc ~10 both, dc 9v3. MOK.
- RD-R03 | in 576: 64B rnd(seed3) + 512B 4-cycle 32B D16/32/48/64 (16 chunks). ref E01 425 5936701a / E05 427 3c9d512d (+2B worse). pred 3-way. E05>=E01 (-2..+3B). first-diff t5 new→rep1. tc 8v9, dc 7v7. MOK.
- RD-R05 | in 584: 64B base + 8×(32B lit + 32B match D32) gaps. ref E01 386 b3129cc4 tc9 / E05 382 54d0ab6c tc10. pred 3-way. E05<E01 ~4B. first-diff late (t8 extra short new on E05). dc 1v2. MOK.
- RD-R10 | in 1568: 128B rnd(seed10) + mixed: 8×alt D16/32 64B + 4×rnd 64B + 4×D64 64B. ref E01 1424 b95fe06a dc11 / E05 1420 4ec3d6ee dc4. pred 3-way. E05<E01 3-6B. t3+ new→rep1 chain. MOK.
- RD-T03 | in 622: 340B rnd(seed30) + lit61 + probe p39 D256 + tail. p at 401: 39B copy from 145 (D256), break at +39. p+1=402: 45B copy from 302 (D100), break at +45. pred 3-way. E01 keeps p (t1 lit61+39, t2 mlen7) vs E05 switches (t1 lit62+45 merged). E05<E01 1-3B. tc 4v3, dc 3v2. MOK. lldb secondary.
- RD-LIT08 | in 1024: alpha-4 rnd(seed8) bytes ABCD. ref E00 304 / E01 372 / E05 419 / E09 417. pred 4-way all differ. E00 smallest (<320). E01<E09<=E05 (360-380 vs 410-430). tc E01~90-110, E05~220-250, E09~200-230, E00 tc1. MOK.

### Group S shrink (minimal still-diverging per pair)
- SH-R02-1 | in 192: 64 base + 128 alt 4×32 D16/D32. pred 3-way persists. E05<E01 1-3B. t1/t2 rep1 diff. MOK.
- SH-R02-2 | in 128: 64 base + 64 alt 2×32. pred 3-way persists (minimal alt, 1 reuse). diff 1-2B. MOK.
- SH-R02-0 | in 128: 64 base + 64 single-D D16 2×32. pred 2-way {E00}vs{rest identical} (rep0 fine, no split). MOK.
- SH-R03-1 | in 192: 64 base + 128 2-cycle D16/D32 4×32. pred 3-way. MOK.
- SH-R03-2 | in 256: 64 base + 192 4-cycle 6×32 D16/32/48/64. pred 3-way. MOK.
- SH-R03-0 | in 192: single-D D32. pred 2-way identical rest. MOK.
- SH-R10-1 | in 512: 64 base + 448 mixed short (4×alt64 + 2×rnd64 + 1×D64 64). pred 3-way. MOK.
- SH-R10-0 | in 512: rep0-only chain (single D32 repeats). pred 2-way. MOK.
- SH-R10-2 | in 256: rep1 minimal (base64 + 3×64 alt D16/D32). pred 3-way. MOK.
- SH-T03-1 | in 400: p20 D200 vs +1 25 D100. base 200 + lit60 + fork. pred 3-way switch (+5 nearer). E05<E01 1-2B. MOK.
- SH-T03-2 | in 400: p20 vs +1 21 same-D100. pred 2-way keep-p identical. MOK.
- SH-T03-3 | in 300: isolated p39 D200 vs +1 45 D100 (p at 150). minimal T03. pred 3-way. lldb PRIMARY. MOK.
- SH-T03-4 | in 500: p50 D256 vs +1 60 D100 (both >39). pred 2-way rule3 take-p identical. MOK.
- SH-C06-1 | in 300: short reseg (200 base + 2 competing 10B/6B). pred 3-way. MOK.
- SH-C06-2 | in 300: single-match control (one 20B D100). pred 2-way. MOK.
- SH-C06-0 | in 300: tie 20v20 same-D. pred 2-way keep-p. MOK.
- SH-R05-1 | in 200: single-gap (64 base + 64 lit + 32 match D32 + 40 tail). pred 2-way? actually single-match may stay RAW → pred 1-way all-RAW if short, else 2-way. precise: pred all-4 identical RAW (enc=in+6). MOK.
- SH-R05-2 | in 400: multi-gap 4×(48 lit + 32 D32). pred 3-way. MOK.
- SH-R05-0 | in 200: rnd no-match control. pred 1-way all-RAW identical. MOK.
- SH-LIT-1 | in 512: alpha-4 seed81. pred 4-way (E05!=E09 persists). E00 smallest. MOK.
- SH-LIT-2 | in 512: alpha-2 seed82 AB. pred 4-way, E09 worse than E05 (+5..+15B). MOK.
- SH-LIT-3 | in 1024: alpha-8 seed83. pred 2-way or 3-way but E05==E09 (no L9 split). MOK.

### Group F finder depth ladder
- FD-REP0 | in 672: 64 base + 608 single-D D16 19×32. pred 2-way {E00}vs{rest}. MOK.
- FD-REP1 | in 672: 64 base + 608 alt D16/D32 19×32 (same as RD-R02 but seed40). pred 3-way. lldb PRIMARY finder. MOK.
- FD-REP2 | in 672: 3-cycle D16/32/48. pred 3-way. MOK.
- FD-REP3 | in 672: 4-cycle D16/32/48/64. pred 3-way. MOK.
- FD-NEW | in 672: all-new (19×32 each new D increasing 64,96,128...). pred 2-way (no reuse → no finder split; lazy may still split? pred identical rest). MOK.

### Group G chooser cost ladder (same base 200 + lit60 + fork at p=260, rival D100 nearer vs D300 far as noted)
- CH-20-20 | p20 D100 vs +1 20 D100 tie. pred 2-way keep-p. MOK.
- CH-20-21 | p20 D100 vs +1 21 D100 (+1). pred 2-way keep-p. MOK.
- CH-20-25 | p20 D100 vs +1 25 D300 (+5 far). pred 2-way keep-p (far cost). MOK.
- CH-20-26 | p20 D300 vs +1 26 D100 (+6 nearer). pred 3-way switch. MOK.
- CH-20-28 | p20 D300 vs +1 28 D100 (+8 nearer). pred 3-way switch. MOK.

### Group H L9 + L0
- L9-A4-2048 | in 2048 alpha-4 seed90. pred 4-way. E05!=E09 (tc ~450v~410). E00 smallest. MOK.
- L9-A2-1024 | in 1024 alpha-2 seed91. pred 4-way. E09 worse (+8..+15B). MOK.
- L0-CTRL | in 64 rnd seed0 (incompressible). pred 1-way all-RAW identical (enc 70). MOK.

## §3 lldb predictions
- P-LL-1: E01 vs E05 encode impl addrs differ (ess 1372044 vs 1388428 → distinct paths). dispatcher reads x5 level, table-jumps.
- P-LL-2: on SH-T03-3, E01 takes keep-p branch (no +1/+2 eval), E05 takes switch branch after +1 hashed probe. observable via breakpoint counts / output token diff, not via decompiled C (no transcription).
- P-LL-3: on FD-REP1, E01 shows single-hash probe per pos + rep0 check only; E05 shows 3-rep + 3-hash probes. observable via token dc counts (9v3) + timing (E05 slower), not via instruction dump in repo.
- P-LL-4: no ANS/backward cursor (forward Huffman). input cursor monotonic++. (sanity, per docs/03 §7.5).

## §4 verdict plan
- per-pair rules E01-vs-E05 / E05-vs-E09 / E00-vs-rest with pred=meas + bytes + transcript per claim.
- minimal-shrink table: smallest inlen still diverging per pair per family.
- unresolved list with next experiments.
- save LVLDIV-R2.md + runs2.log + MATRIX2.txt + DIVERGE2.md + TOK2.txt + LLDB2.txt under tmp/lvldiv/.

## §5 cell count check
- A7 + S22 + F5 + G5 + H3 = 42. meets >=40.

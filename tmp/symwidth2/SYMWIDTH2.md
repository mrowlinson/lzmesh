# SYMWIDTH2 — ladder TOP: max sb? max d? formula? (top-hunter)

Style: terse fragments. Host arm64 macOS 27.0, 32G RAM. Selector E05. Dylib system (/usr/lib/libcompression.dylib).
Harness: sw2_enc.c/sw2_enc (U1 gen+encode+verify, dlopen, malloc-checked, seq-alloc peak 1×2G, free-prompt), sw2_dec.c/sw2_dec (craft decode), sw2_parse.py (walk/footer/byteregion/lane-suffix RAW/REPEAT), sw2_craft.py (hand blocks).
U1: P(0xA0+i)[L]+CC*(d-L)+P+DD*tail, n=d+L+tail. Fresh new-dist expected when parser takes match.
No commits. No HOST-LIMIT hit (all mallocs OK). Checkpoint per cell (logs flushed).

## A — d=MAX input>MAX (1 cell). REFUSAL.

d2147483647 L8 t200 n2147483855 (MAX+208). mallocs OK. enc=0 REFUSAL. No bytes, no sym.
Verdict: input>MAX refused by encoder. Not a distance ceiling — size gate. Max testable needs n≤MAX.

## B — ladder sb25..27 + TOP (5 cells). MATCH 5/5 EXACT 5/5. Top sb27 @ MAX-9.

All: nblk1, RT OK, se1388428 sd65536, flags0200 tc3 litc10/8 dc1, toks c7/26|24/.. t1 new.

| d | n | enc | dsym | sb | low3 | suf | lane0 | region | ib |
|---|---:|---:|---|---|---|---|---|---|---|
| 402653184 2^28+2^27 | 402653392 | 49 | 0xcf | 25 | 7 | 16777216 2^24 | 4 | 8 | 3 |
| 805306368 2^29+2^28 | 805306576 | 49 | 0xd7 | 26 | 7 | 33554432 2^25 | 4 | 8 | 3 |
| 1610612736 2^30+2^29 | 1610612944 | 49 | 0xdf | 27 | 7 | 67108864 2^26 | 4 | 8 | 3 |
| 2147483439 MAX-208 | 2147483647 MAX | 49 | 0xde | 27 | 6 | 134217702 | 4 | 8 | 3 |
| 2147483638 MAX-9 TOP | 2147483647 MAX | 48 | 0xdd | 27 | 5 | 134217727 max27 | 4 | 8 | 3 |

Formula sb=floor(log2(d+7))-3 holds 5/5. dist==d 5/5. No encoder bound inside sb27.
TOP = d 2147483638 = MAX-9, sb27, suffix maxed (low27 all-ones). Largest emittable (proof §E).

## C — sb28 edge: UNEMITTABLE (not HOST-LIMIT, not codec-cap — construction proof)

Direct: d2147483641 (sb28min 2^31-7) L6 t0 nMAX enc42 dc0 NO. Bisect d2147483640 L6 t0 enc42 dc0 NO.
Both INVALID as distance probes: tail0 confound (control L6t0@2^30, known-MATCH distance, also dc0 NO).
Shape rule from 11 small cells (d1M fast + 2^30 confirms): MATCH ⟺ L+tail≥9 AND L≥Lmin(3..6).
Evidence: sums≥9 w/ L≥6 MATCH 9/9 (L8t1/2/4/8, L6t3/8/200, L7t2, L8t200...); sums<9 NO 6/6 (L8t0, L6t0/2, L5t1, L4t2, L3t3); L2t7(sum9) NO (L floor).
sb28min needs n≥d+9=2147483650>MAX for ANY match (9 post-match bytes in input). Input>MAX refused (§A). ∴ sb28 unemittable by Apple encoder on any legal input. sb29..31 need d≥2^32-7, doubly impossible.
Verdict: TOP-OUT at sb27/sb28 boundary by (MAX cap + 9B look-ahead) jointly. No sym28+ exists in encoder output.

## D — decoder craft sb31 (2 cells). REJECT 1/1, control ACCEPT.

Craft: 32B stream, ds100, tok0x3F new+escape, len extra 66 → m99, dsym + 31b lane0 suffix, index ib3.
Control dsym0x00 sb0 dist1: dec=100 ACCEPT (shape valid, parser agrees).
Probe dsym0xF8 sb31 suf0 dist17179869177 (2^34-7): dec=0 @decap100, dec=0 @decap1000. REJECT.
Verdict: sb31 parsed (field width OK) but C13 rejects (17G>written). ACCEPT would need 16G+ output — beyond MAX/host, untested by design (no 16G alloc). Decoder enforces distance≤written, no separate sb ceiling observed.

## E — verdict: ladder TOP + port-harness MUSTs

TOP: max emittable sb27; max emittable d 2147483638 (MAX-9); dsym range observed 0x00..0xdf (+craft 0xf8 parsed-then-C13).
Formula: sb=floor(log2(d+7))-3, dist=(8<<sb)+low3+8·suf-7. EXACT 15/15 MATCH cells (this track) + consistent SYMWIDTH 20.
Encoder gates: (1) n>MAX → enc 0; (2) match needs 9B post-match in input (n≥d+9); (3) no distance filter below MAX-9 (flat MATCH to top).
Port-harness MUSTs: MUST seq-alloc (free input pre-decode, peak 1×n) — 2×2G peak unsafe; MUST dst-small (4M) for giant U1 — encoded tiny; MUST tail≥1 (L8) / L+tail≥9 or NO-match misread as ceiling; MUST control tail-shape before claiming TOP-OUT; MUST NOT alloc 16G for sb31-ACCEPT (craft-REJECT suffices + C13 reasoning); MUST check every malloc, stop+record first HOST-LIMIT (none hit here, 32G host).

## Evidence lines (all values)

- a-max d2147483647-L8-t200-n2147483855 enc0 REFUSAL-input>MAX mallocs-OK
- b-402M d402653184-n402653392-enc49-dsym0xcf-sb25-low7-suf16777216-lane[4,0..]-ib3-region8 MATCH-EXACT-RT-OK
- b-805M d805306368-n805306576-enc49-dsym0xd7-sb26-suf33554432 MATCH-EXACT-RT-OK
- b-1610M d1610612736-n1610612944-enc49-dsym0xdf-sb27-suf67108864 MATCH-EXACT-RT-OK
- a2-maxfit d2147483439-nMAX-enc49-dsym0xde-sb27-low6-suf134217702 MATCH-EXACT-RT-OK
- b4-sb28min d2147483641-L6-t0-nMAX-enc42-dc0 NO-INVALID-tail-confound
- bis-3640 d2147483640-L6-t0-enc42-dc0 NO-INVALID-tail-confound
- ctl-L6-2p30 d1073741824-L6-t200-enc47-dsym0xdf-sb27-suf0 MATCH (=SYMWIDTH-D)
- ctl-L6-maxm208 d2147483439-L6-t200-n2147483645-enc47-dsym0xde-sb27-suf134217702 MATCH
- ctl-L6t0-2p30 d1073741824-L6-t0-enc42-dc0 NO (proves tail-confound)
- ctl-L5t1-2p30 d1073741824-L5-t1-enc41-dc0 NO
- ctl-L6t8-2p30 d1073741824-L6-t8-enc54-dsym0xdf-sb27 MATCH
- shape-1M d1048576: L8t8-M L8t4-M L8t2-M L8t1-M L8t0-NO L6t2-NO L4t2-NO L3t3-NO L6t3-M L7t2-M L2t7-NO (M→dsym0x8f-sb17-suf0)
- top-maxm9 d2147483638-L8-t1-nMAX-enc48-dsym0xdd-sb27-low5-suf134217727max27 MATCH-EXACT-RT-OK TOP
- craft-ctrl-d1 32B-dsym0x00-sb0-dist1 dec100 ACCEPT
- craft-sb31 32B-dsym0xf8-sb31-dist17179869177 dec0@100 dec0@1000 REJECT

## Unresolved

- Lmin for fresh match: in {3,4,5,6} (L2 NO, L6+ YES; L3/4/5 untested at sum≥9). Immaterial to TOP (sum≥9 alone blocks sb28).
- sb28+ ACCEPT with 16G+ output (decoder-only, crafted ds huge): untested by design, needs >MAX ds (C3 rejects ds>MAX anyway) + 16G buffers. Argued impossible (C3+C13), not executed.
- Single-build (host system only). No arm64e/sim cross-check. R3.41 open.
- E00/E01/E09 ladders out of scope (E05 only).
- MshFilterMatch maxDistance scalar not measured (static, out of black-box scope).

## Files

sw2_enc.c/sw2_enc, sw2_dec.c/sw2_dec, sw2_parse.py, sw2_craft.py, enc_*.bin, craft_*.bin, log_*.txt, SYMWIDTH2.md (this).
Mem-safe: malloc-checked (10=HOST-LIMIT, none hit), seq 1×2G peak, dst 4M, free-prompt. No 16G allocs.

# REP3USE — rep slot 3 never taken? hunt ANY emit or prove dead

Status: DONE. Selector 0xE05 unless noted. All RAW, suffix decoded, lanes parsed. Black-box Apple codec only.

## Target
- dlopen: /usr/lib/libcompression.dylib enc=0x1963549d8 dec=0x1963095a4 (same build as REPSLOTS/2A)
- scratch: E00 323468/65536, E01 1372044/65536, E05 1388428/65536, E09 8728460/65536, E02/E0F 0/0
- host: Darwin 27.0.0 arm64. COMPRESSION_LZMESH=0xE05
- harness: rep3use_probe.c (dlopen CLI probe3) + parse3.py (S2/S3 RAW+REPEAT+lane suffix, replay w/ C13-after-lits, term-match clamp note) + gen3.py + search3.py

## Setup recipe (from REPSLOTS.md + REPSLOTS2_A.md, tuned)
- base 100B disjoint (0x00-0x4F+0x60-..., excl tail 0x50-5F + sep 0x99). No 4-runs.
- 4x NEW setup L12 (D8 first uses L8 to avoid overlap-periodic D12 trap) + 1B sep 0x99 each.
- test: L bytes from Dt back (overlap-safe periodic ext) + tail16 0x50-5F. pre_lit empty (pre 0x9A causes rep0-tie for D28L4).
- orders for slot3=Dt oldest, 4 distinct:
  - Dt8: [8,32,24,20] Ls [8,12,12,12] -> rb [20,24,32,8]
  - Dt20: [20,24,28,32] Ls 12 -> rb [32,28,24,20]
  - Dt28: [28,20,24,32] Ls 12 -> rb [32,24,20,28]
- term c0 lit16 mlen2 rep0 (extra 2B beyond ds, Apple clamps to ds; our replay prefix-matches 173/173 +2 extra, dists verified by prefix).
- token decode: new_dist bit5. rep3 = (tok&0x38)==0x18: 0x18-0x1F,0x58-0x5F,0x98-0x9F,0xD8-0xDF.

## (a) depth sweep: slot3=Dt x L{4,8,16,32} x Dt{8,20,28} — 12 cells, 0 rep3
| cell | toks | dists | rb slot | test tok kind D | verdict |
|---|---|---|---|---|---|
| D8L4 | e6 6a 6a 6a 62 c0 | 8,32,24,20,8 | [20,24,32,8] s3 | 62 NEW D8 m4 lit1 | NEW-Dt, NO-REP3. in168 enc160 |
| D8L8 | e6 6a 6a 6a 66 c0 | 8,32,24,20,8 | s3 | 66 NEW D8 m8 | NEW-Dt. in172 enc160 |
| D8L16 | e6 6a 6a 6a 6e c0 | 8,32,24,20,8 | s3 | 6e NEW D8 m16 | NEW-Dt. in180 enc160 |
| D8L32 | e6 6a 6a 6a 7e c0 | 8,32,24,20,8 | s3 | 7e NEW D8 m32 code30 max | NEW-Dt overlap per8. in196 enc160 |
| D20L4 | ea 6a 6a 6a 62 c0 | 20,24,28,32,20 | [32,28,24,20] s3 | 62 NEW D20 m4 | NEW-Dt. in172 enc162 |
| D20L8 | ea 6a 6a 6a 66 c0 | 20,24,28,32,20 | s3 | 66 NEW D20 m8 | NEW-Dt. in176 enc162 |
| D20L16 | ea 6a 6a 6a 6e c0 | 20,24,28,32,20 | s3 | 6e NEW D20 m16 | NEW-Dt. in184 enc162 |
| D20L32 | ea 6a 6a 6a 7e c0 | 20,24,28,32,20 | s3 | 7e NEW D20 m32 | NEW-Dt overlap per20. in200 enc162 |
| D28L4 | ea 6a 6a a9 62 c0 | 28,20,24,32,28 | [32,24,20,28] s3 | 62 NEW D28 m4 | NEW-Dt. in172 enc163 |
| D28L8 | ea 6a 6a a9 66 c0 | 28,20,24,32,28 | s3 | 66 NEW D28 m8 | NEW-Dt. in176 enc163 |
| D28L16 | ea 6a 6a a9 6e c0 | 28,20,24,32,28 | s3 | 6e NEW D28 m16 | NEW-Dt. in184 enc163 |
| D28L32 | ea 6a 6a a9 7e c0 | 28,20,24,32,28 | s3 | 7e NEW D28 m32 | NEW-Dt overlap per28. in200 enc163 |
- setup tokens: e6 (NEW m8 D8), ea (NEW m12), 6a (lit1 NEW m12), a9 (lit2 NEW m11 D32). All setup_ok True. 4 distinct. slot3=Dt.
- extends prior INF: Dt8/28 to L32 (prior only to L8; Dt20 already to L32).

## (b) pattern sweep — 22 cells, 0 rep3
### pure periodic period=P, N=1K/4K/16K/64K — 16 cells
- P8 all N: 1 blk 1 tok ff NEW D8. enc36. ff=lit-esc new len-esc (long). NO-REP3.
- P20 all N: ff NEW D20. enc53. NO-REP3.
- P28 all N: ff NEW D28. enc61. NO-REP3.
- P64 all N: ff NEW D64. enc97. NO-REP3.
- enc size constant in N (length in u32 escape). Single NEW, recent [P,1,1,1], never rep.
### setup+long periodic (slot3=Dt, test N periodic) — 6 cells
| cell | toks | dists | test | verdict |
|---|---|---|---|---|
| D8N1K | e6 6a 6a 6a 7f c0 | 8,32,24,20,8 | 7f NEW D8 long-esc | NO-REP3. in1188 enc165 |
| D8N4K | same 7f | same | NEW D8 | NO-REP3. in4260 enc165 |
| D20N1K | ea 6a 6a 6a 7f c0 | 20,24,28,32,20 | 7f NEW D20 | NO-REP3. in1192 enc167 |
| D20N4K | same | same | NEW | NO-REP3. in4264 enc167 |
| D28N1K | ea 6a 6a a9 7f c0 | 28,20,24,32,28 | 7f NEW D28 | NO-REP3. in1192 enc168 |
| D28N4K | same | same | NEW | NO-REP3. in4264 enc168 |
- 7f=lit1 new len-esc (code>30, 5B length). After first test NEW, Dt->slot0; no second test token (single long match). No rep3.

## (c) level sweep E01/E05/E09 — 24 runs (18 new + 6 E05 dup), 0 rep3
| E | cell | toks | dists | test | verdict |
|---|---|---|---|---|---|
| E01 | D8L4 | e6 6a 6a 6a c0 c0 | 8,32,24,20 | c0 REP0 D20 (test as lit, no NEW) | NO-REP3 (L1 fast-path misses L4 NEW). slot3=8 |
| E05 | D8L4 | e6 6a 6a 6a 62 c0 | +8 | 62 NEW D8 | NEW (dup depth). |
| E09 | D8L4 | same as E05 | same | NEW D8 | NEW. L9=L5. |
| E01 | D20L4 | ea 6a 6a 6a c0 | 20,24,28,32 | test lit (5 toks, no test NEW) | NO-REP3. |
| E05 | D20L4 | ea 6a 6a 6a 62 c0 | +20 | NEW D20 | dup. |
| E09 | D20L4 | same | same | NEW | L9=L5. |
| E01 | D28L4 | ea 6a 6a 65 c0 | 28,20,24,8 | 65 NEW D8 (setup4 D8 not D32, test D8) | NO-REP3 (L1 diff parse). |
| E05 | D28L4 | ea 6a 6a a9 62 c0 | +28 | NEW D28 | dup. |
| E09 | D28L4 | same | same | NEW | L9=L5. |
| E01 | D8L8 | e6 6a 6a 6a 66 c0 | 8,32,24,20,8 | 66 NEW D8 | NEW (L1 finds L8). NO-REP3. |
| E05/E09 | D8L8 | same | same | NEW | dup/L9=L5. |
| E01/E05/E09 | D20L16 | ea 6a 6a 6a 6e c0 | 20,24,28,32,20 | 6e NEW D20 | all NEW. NO-REP3. |
| E01 | D28L32 | ea 6a 6a 65 fe c0 | 28,20,24,8,28 | fe NEW D28 long (setup4 D8) | NO-REP3. rb [8,24,20,28] s3. |
| E05/E09 | D28L32 | ea 6a 6a a9 7e c0 | 28,20,24,32,28 | 7e NEW D28 | NEW. |
| E01/E09 | P8N1K | ff NEW D8 enc36 | — | — | NO-REP3. same as E05. |
| E01/E09 | P20N1K | ff NEW D20 enc53 | — | — | NO-REP3. |
| E01/E09 | P28N1K | ff NEW D28 enc61 | — | — | NO-REP3. |
- L1 (rep0-only fast, no lazy): short L4 sometimes lit/rep0, longer L8+ NEW same as L5. Never rep3.
- L9 identical bytes to L5 on all 6 depth cands (same toks/dists/enc). Prior same.

## (d) decoder craft rep3 — ACCEPT (decoder-live)
| craft | stream hex (short) | tok | D | Apple dec | verdict |
|---|---|---|---|---|---|
| rep3L4D2distinct | 01 1a.. 41..46 a2 62 62 62 1a 01 02 03 04 ... ff (35B ds26 f24) | 1a REP3 L4 | 2 (rb [5,4,3,2] s3) | 26B match our replay | ACCEPT. decoder-live. |
| rep0 control | same toks ..02 | 02 REP0 L4 D5 | 5 | 26B | ACCEPT. |
| rep1 control | ..0a | 0a REP1 L4 D4 | 4 | 26B | ACCEPT. |
| rep2 control | ..12 | 12 REP2 L4 D3 | 3 | 26B | ACCEPT. |
| rep3L16D1 | 01 11.. 41 1f 07 ... ff (23B ds17 f12) | 1f REP3 L16 esc | 1 init | 17B all-41 | ACCEPT. |
| rep3L12D1 | 01 0d.. 41 1f 03 ... ff (23B ds13 f12) | 1f REP3 L12 | 1 | 13B | ACCEPT. |
| rep3L4D1 C6-fail | 01 05.. 41 1a ... (22B ds5 f11, 11<5 false) | 1a | 1 | 0 REJECT | REJECT-by-C6 (expected, not rep3). Our replay ok 5B. |
| rep3L2D1 C6-fail | 01 03.. 41 18 ... ds3 f11 | 18 REP3 L2 | 1 | 0 | REJECT-by-C6. |
| rep3L4D1-lit11 C6-fail | ds16 f23 | da REP3 L4 lit11 | 1 | 0 | REJECT-by-C6. Proves C6 enforced. |
- 3 rep3 ACCEPT (L4 distinct, L16/L12 init). 3 rep3 REJECT only via C6 (f>=ds), our replay ok. 3 controls ACCEPT.
- matches prior sibling: rep3 L4 0x1A ACCEPT 29B, L2 0x18 ACCEPT 43B (different ds/f, same kind).

## Verdict: ENCODER-DEAD, DECODER-LIVE
- Encoder: 52 unique runs, 0 rep3 emits. Depth 12 + pattern 22 + levels-new 18. All test tokens NEW Dt (or L1 lit/rep0), never 0x18-0x1F family. Prior 29 cells also 0. Total 81, 0 emits. rep3 INF (min never).
- Decoder: ACCEPTs rep3 L4/L12/L16 (distinct + init recent). Format min L2 all slots (prior L2 ACCEPT; ours L4+ ACCEPT, L2 C6-blocked small but grammar same).
- Implication: encoder uses only slots 0-2 (rep0/1/2 minima 2/4/4, rep3 never). S5.7c "three rep slots" = 0-2. Spec S3.9 2-bit rep_index allows 0-3, slot3 legal but encoder-dead.

## Evidence lines
- info: raw_info.log E05 1388428/65536, enc/dec addrs match REPSLOTS.
- depth: raw_depth.log 12 lines toks/dists/rb/slot/verdict. in_*.bin/enc_*.bin.
- pattern: raw_pattern.log 16 pure (ff NEW) + raw_pattern2.log 6 long (7f NEW).
- levels: raw_levels.log 24 runs E01/E05/E09.
- craft: raw_craft.log 6 cells (1 rep3 ACCEPT +3 controls +2 C6 REJECT) + raw_craft2.log 3 cells (2 ACCEPT +1 C6 REJECT). craft_*.bin/.out.
- parser: parse3.py lane index_bits/payload/lane_lens logged per block (e.g. D20L4 index1 size4 payload5 lanes [1,1,1,1,1,0,0,0], suffix [1,1,0,0,1] -> dists [20,24,28,32,20]).

## Unresolved
- HUFFMAN blocks: all encoder cells RAW (counts small / high-entropy base). No lane-advanced Huffman token scan. Long natural corpora (HUFFMAN) not swept for rep3 — low value (rep3 dead in RAW where cheapest to emit; HUFFMAN would not revive dead slot, but unproven).
- L0 (0xE00 literals-only): not swept (no matches by design, prior raw).
- rep3 L2/L3 D8/28 distinct-C6-ok craft: not built (L4+ proves slot live; L2 grammar same, prior ACCEPT 43B).
- term-match 2B clamp: Apple truncates artificial term match2 to ds (our replay +2 extra, prefix match). Assumed S4.4b capacity clamp extended to ds; not spec-clarified.
- D8 first-L12 overlap trap (D12 ghost): documented, avoided via L8 first. Root cause (periodic hash) not isolated.

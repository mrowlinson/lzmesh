# GAP-06 — decoder-conformance edges (R1–R5 forge batteries)
Style: terse fragments. Depth max. All preds committed before probes (PREDICTIONS.md + ADDENDUM1-5).
Oracle: Apple libcompression via ctypes dlopen (/usr/lib/libcompression.dylib), host27 only.
Harness: forge_decode.py + followups[2-5].py (own forges). lldb TEXT-only: names/addrs/counts, no disasm.
Wall: inputs = KICKOFF-CLEANROOM.md; 03 (full); 02 lines 1-1001; 10 §10.2 one window (133+166);
GAPTABLE.md; own files; Apple binary/symbols + <compression.h> + own measurements. No other contact. No commits.

## Tally
- Deck 82 cells: R1 30/30, R2 18/18, R3 16/16, R4 10/10, R5 decode 5/6 (R5-03 MISS→solved) + lldb R5-05/06.
- Follow-ups 24: ORD-1..8, T1-T9, R3-17, R5-03b/c/d+autopsy, R4-11/12/14/15/16(+b), R4-01b, R4-13 dumps.
  Predictive follow-ups 17/18 (T2 pred-error→C21 confirmed; rest OK). Characterization 6 (ORD even set).
- Reject census: every REJECT cell returned exactly 0. No nonzero errcodes. No crashes. Clamp cells returned exactly cap with correct prefix (sha-verified).
- Transcripts: logs/wave-r1a-re.log (r1a orig lost to tee-before-mkdir race; re-run identical), wave-r1b/r2/r3/r4/r5.log, follow-ord/r503b/walk.log, follow2..6.log, lldb-r5b/c.log. Per-cell .bin/.out (+ .enc for R4).

## R1 multi-token / order / exhaustion / C6 / ghost / clamp / L0 (30/30)
V0 = lit RAW1[41] tok[07] len[05] → out 'A'×15, ds=15, fo=12. sha(15×41)=6f9f84c09a5950e1.
| cell | pred | meas | note |
|---|---|---|---|
| R1-01..07 | 15,0,0,21,0,16,0 | same | C6 strict: 10×len2 ACCEPT 21 (fo20<21); 9×len2 REJECT (19<19 F). L3: 5×len3 ACCEPT 16, 4× REJECT. |
| R1-08..10 | 0,17,0 | same | C13 first-tok D2>1 REJECT; w-accum: D8 legal at w=15 (ACCEPT 17), C13 at w=3. |
| R1-11..15 | 0,17,0,0,0 | same | C15-exact ACCEPT 17 (1+2=3); C16 missing/u32-short/2nd-esc all 0. |
| R1-16..20 | 0 ×5 | same | order-forges all REJECT (order resolved via ORD dst-channel, see E1). |
| R1-21..24 | 19,10,15,15 | same | 3-tok ACCEPT; clamp 10/15/16→10/15/15, prefix sha 1d65bf29403e4fb1. |
| R1-25,26 | 0,0 | same | first-block lit0 REJECT (S4.1.b); ghost D8-first-L12 REJECT (no ghost read). |
| R1-27..30 | 18,0,0,0 | same | term-clamp 18; C18/C19/C20 leftover all 0. |

## R2 ceilings / multiblock / bigcap / ret0 (18/18)
REPEAT-lit template R: out=R+2, fo=16 (5B esc). Scratch = round32(R)+64+2576 ≤ 65536 → R ≤ 62880.
| cell | pred | meas | note |
|---|---|---|---|
| R2-01..05 | 102,1002,62818,62819,62882 | same | 62880 ACCEPT (max; sha 3bb6e38d5f28bb99). |
| R2-06..08 | 0,0,0 | same | 62881/65534/65535 REJECT (scratch). Exact boundary 62880/62881. |
| R2-09,10 | 0,159 | same | RAW-1000 REJECT C6 (fo1015<1002 F); RAW-100 boosted ACCEPT 159. RAW wall = C6, not scratch. |
| R2-11 | 80004 | same | 2×R40000 multiblock ACCEPT (sha 9fb7456a32b9b638). Total >64K fine. |
| R2-12,13 | 62818,15 | same | bigcap returns ds, not cap. |
| R2-14..18 | 0 ×5 | same | ret0 census (scratch/C13/tag/empty-HUFFMAN/ib0-garbage). |

## R3 entry-gate / raw / boundary / cap-prefix (16/16 + R3-17)
| cell | pred | meas | note |
|---|---|---|---|
| R3-01,02 | 15,0 | same | C7 strict: no-trailing REJECT. |
| R3-03,04 | 0,0 | same | fo+1 / fo=FFFF REJECT. |
| R3-05..09 | 5,0,0,100,0 | same | raw control/ds0/trunc/exact-100/off-by-one-no-END. |
| R3-10 | 0 | same | ib23 garbage → Kraft fail (overread inconclusive, see U5). |
| R3-11..13 | 5,0,5 | same | cap5 stops before bad tag (ret5); cap20 → 0; V0 cap5 → 5. S4.8 loop order. |
| R3-14..16 | 0,0,0 | same | C4 bo<9, C5 bo>fo, C2 ds0. |
| R3-17 | 5 | 5 | 16 trailing bytes after END ignored. S4.8 returns on END. |

## R4 encoder-behavior / survey / OVER-clamp (10/10 + R4-11/12/14/15/16)
| cell | meas | note |
|---|---|---|
| R4-01 | enc81 dec900000 RT-OK | 900KB periodic → ONE comp block ds900000 (lit HUFFMAN41, tok RAW2, len7, dist RAW2). E4. |
| R4-02 | enc10246=10240+6 single-RAW | incompressible fallback exact. head 00 00 28 00 00 a5 4d ca. |
| R4-03 | enc27 RT-OK | 'A'×10000: flags0009 REP/REP/RAW/RAW, bo=fo=16. S3.13 scaled. tok07 run0 rep0 D1 mlen9999. |
| R4-04 | 0 | dist-HUFFMAN garbage-header REJECT (valid-header forge = GAP-04, see U6). |
| R4-05,06 | 7,60000 | OVER-clamp exact prefix (sha f7c65dd635741ecb). |
| R4-07 | enc29 RT-OK | 'AB'×10000: flags0208 (lit RAW2, tok REP, dist REP). tok7f run1 newD D2 mlen9998 (5-bit esc31 live). |
| R4-08,09 | ff / 00 01 00 00 00 41 ff | S2.7 degenerates exact. |
| R4-10 | enc289 RT-OK | 1KB×10: lit RAW256, tok REP ff (run255 newD), dist 2f (sb5) + 5B bitstream suffix. D=256. |
| R4-11 | RAW16385 + COMP34815 RT-OK | mixed. COMP tokC7 run9220 rep0 D1 mlen25595 (bootstraps zeros off 5 zero-lits). E6. |
| R4-12 | COMP41978 + RAW9222 RT-OK | mixed. blk1 replays 41980 vs ds41978 → terminal-len2 overhang 2 → term-clamp discovery (E2). |
| R4-14 | COMP26372 + COMP14108 RT-OK | no RAW (random absorbed as lits). |
| R4-15 | COMP32369 + RAW24591 RT-OK | blk1 newD D4 (dist03), recents→[4,1,1,1]; overhang-2 again (replay 32371). |
| R4-16 | COMP32369 + RAW32768 + COMP48783 RT-OK | COMP-RAW-COMP. blk3 tokC7 rep0 → D4 (crossed RAW) RT-OK → raw-restore PROVEN (E3). blk3 exact 48783. |

## R5 overlap / in-place / copy census (5/6 decode + lldb)
| cell | pred | meas | note |
|---|---|---|---|
| R5-01 | 5 | 5 (4142434445) | dst==src safe (header clobber post-parse). |
| R5-02 | 5 | 5 correct | forward overlap safe. |
| R5-03 | 5 | 0 MISS→SOLVED | backward overlap clobbers terminator (ff→45) before walk-end → 0. Autopsy: buf[38:43]=41 42 43 44 45 (was 42 43 44 45 ff). Copy-before-terminator-check. E5. |
| R5-03b | — | 0 | flawed (cap32 → dst range still hit term). Superseded by 03d. |
| R5-03c | — | 20 correct | forward-large safe. |
| R5-03d | 10 correct | 10 correct (41..4A) | backward overlap WITHOUT term-clobber → correct → memmove-class. E5. |
| R5-04 | 15? | 15 | V0 in-place safe (scratch-decoupled; term untouched). |
| R5-05 | memcpy? | BOTH imported; runtime aliases | dyld_info: _memcpy + _memmove imported. Runtime: both → _platform_memmove (175/178 hits; 3 kernel). Source-level name immaterial; behaviorally overlap-safe. See U3. |
| R5-06 | census | done | MshDecoderFetchStream+88 → (memcpy|memmove) ×4 per 2 decodes. CLIT term undefined in allowed docs (U4). |
| R5-07,08 | 5,0 | same | controls. |
| lldb | — | — | x5=0xe05 ×2 (lines 1118,1197); msh_decode_buffer hit 2/2 → dispatch CONFIRMED. msh_decode_buffer unslid 0x191751be0 (TEXT+42016); MshDecoderFetchStream TEXT+45672. Host lookup works (names only, no code read into repo beyond one bl-stub addr 0x1980ec180, unresolvable file-backed). |

## Order / clamp follow-ups (ORD + T)
E1 intra-token order (dst-on-0 channel, fill CC):
- ORD-1 (run2-legal + D8bad): ret0 dst=41 42 43 CC… → lit copied BEFORE C13. LIT-FIRST.
- ORD-3 (C13 alone): dst=41 CC… clean. ORD-5 (C16 alone): dst=41 CC… → len-missing fails BEFORE any copy.
- ORD-2 (C13+C15): dst=41 00 00 CC… → overrun copies ZERO-FILL, no pre-reject.
- ORD-4 (C15 alone): dst=41 00 00 00 00 CC… → full token replayed (overrun zeros + match zeros), reject AFTER → C15 not a pre-check; end-exactness (C18) fires.
- ORD-7 (tok1-overrun + tok2): dst=41 + 6×00 (len7) → tok2 REPLAYED → no per-token C15 stop. C15≡C18 outcome-wise.
- ORD-1b (C17): dst=41 42 43 43 43 → full replay then end-reject.
- Model: lit-len-decode(C16) → lit-copy(zero-fill overrun, no check) → dist-resolve(C14) → C13 → match-len-decode(C16) → match-copy → end(fill/clamp + C17/18/19/20/21).
E2 term-clamp: T1 ds13→13, T5 ds14→14, T6 2-tok ds26→26 (clamp 3), T9 ds101→101 (match-overhang ACCEPT). T3 (fill+whole-tok-remain)→0, T7→0 (C21). T8 (fill mid-lit-run)→0 (C18 instexcusable). T2 pred-error: ds16 fills mid-tok2 + tok3 remains → 0 via C21 (model-consistent).
- Rule: intra-token MATCH overhang truncated to ds (any amount 1..3 tested); LIT overhang rejects (C18); whole-token remainder rejects (C21). Apple emits non-final overhang-2 terminators (R4-12/R4-15 blk1).
E3 raw-restore (S3.12.c) STRONG: R4-16 blk1 newD D4 → recents [4,1,1,1] → RAW32768 → blk3 rep0 D4 decodes correctly, RT-OK. D4≠1 excludes initial-state coincidence. Decoder keeps recents across RAW; encoder restored (else rep0≠D4).
E4 900KB/80B anatomy (R4-01b): tok=[e2 ff] len=[1b 07 ff 52 bb 0d 00] dist=[16 14] (sb2 pair; 0x14 suf2 → D45 = text period). Bitstream 50B (HUFFMAN lit41). Single block, sumds exact.
E5 overlap mechanics: raw path = parse-header → memmove-class copy → walk-end-check. In-place safe iff unread framing (terminator/next-header) outside dst[0:written]. R5-03 (0) vs R5-03d (10 correct) isolates framing-clobber from data-overlap.
E6 budget cross-ref (for GAP-07): R4-11 RAW ds=16385 = 0x4000+1 (initial-budget edge).

## Unresolved (honest)
- U1 multi-token C13 zero-fill extent: ORD-6 13×00, ORD-8 16×00 beyond replayed prefix. Mechanism unknown. Dst-on-0 garbage anatomy → GAP-12 A1/A2 follow-up. Exact bytes in follow-ord.log.
- U2 end-check relative order (C17 vs C18 vs C19 vs C20 vs C21): return-code-identical; needs reject-PC lldb (→ GAP-05 CR-594-U3 battery).
- U3 source-level memcpy-vs-memmove at MshDecoderFetchStream+88: imports both; runtime aliases to _platform_memmove; file-backed stub 0x1980ec180 unresolvable without running-process lookup. Immaterial: behaviorally overlap-safe. Port MUST use memmove. No interpose run (low value).
- U4 "CLIT" term: undefined in allowed docs. Delivered bl-target log instead (4 codec copy calls / 2 decodes from MshDecoderFetchStream+88).
- U5 strict-index u32-overread page-guard: no guard-page run; R3-10 rejects on Kraft first. True fault-vs-garbage behavior open (→ GAP-12 A2 mmap-guard design).
- U6 valid dist-HUFFMAN / HUFFMAN-lit-ceiling forges: only invalid-header REJECTs shown (R2-17/18, R3-10, R4-04). Valid-header forging = GAP-04 H1 harness (shared).
- U7 ghost-input beyond D8/L12: single retest (R1-26 REJECT). Wider D×L ghost grid not run (low value post-C13-model).
- U8 second-build validation: host27 only. All verdict cells need XBLD3 replay (→ GAP-03).
- U9 ORD-2 vs ORD-4 zero-source: overrun reads return 0x00 (scratch-zero? clamped-cursor?). Source of zeros undetermined; port MUST treat overrun as reject (never emit zeros).

## Writer handoff (02 deltas proposed; coordinator owns transcription)
- S4.3 order clause: per-token order E1-model (lit-copy precedes C13; C16-first; C15 = post/end-effect only — collapse C15 into C18 or mark C15 "not observable as pre-check", evidence ORD-2/4/7).
- S4.4 term-clamp: match truncated to block ds (T1/T5/T6/T9 + Apple R4-12/R4-15); lit-overhang → C18 (T8); whole-token remainder → C21 (T3/T7/T2).
- S4.4 overlap: raw copy memmove-class (R5-03d); in-place framing-clobber hazard (R5-03 autopsy); port API MUST warn (no in-place guarantee) or stage.
- S4.5 add: trailing-after-END ignored (R3-17); cap-stops-before-bad-tag (R3-11); reject census 0-only (this battery).
- S4.2.e ceiling: REPEAT-lit formula round32(R)+64+2576 ≤ 65536 → R ≤ 62880 (shape-dependent; R2-03..06 exact boundary); RAW large-R fails C6 first (R2-09); multiblock totals unbounded by 64K (R2-11 80004).
- S3.12.c: UPGRADE evidence to strong (E3 R4-16 D4-crosses-RAW).
- S5.3.a: non-final terminal len2 MAY overhang ds by 2 (R4-12/R4-15 blk1); decoder clamps (do not treat as encoder defect).
- C6 note: L2 needs ≥10 tokens to satisfy C6 (R1-04/05); L3 ≥5 (R1-06/07) — tiny-match blocks are C6-bound.

## Artifacts (all under tmp/gap06/, no commits)
PREDICTIONS.md, PREDICTIONS-ADDENDUM[1-5].md (preds-before-probes); forge_decode.py, followups[2-5].py;
gap06_lldb.c, lldb-r5[b-c].txt; logs/ (wave-*.log, follow*.log, lldb-*.log, *.bin/*.out/*.enc, summary.tsv).

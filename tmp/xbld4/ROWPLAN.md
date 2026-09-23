# XBLD4 ROW PLAN — GAP-03 rows 5-8 + special rows (committed BEFORE runs)

Style: terse fragments. Wall: KICKOFF + 03-full + 02§1-1001 + 10§10.2-one-window + GAPTABLE + XBLD3.md + own files. No FINDINGS/XBLD2/XB3E reads (outside ALLOW). Cells derived from row names + 02 clauses + XBLD3 method. No commits. Writes confined tmp/xbld4/.

## 0. Legs (reuse xbld3 §1, same substitute)
- L0 host27: macOS 27.0 host, native harness (clang -lcompression). Expect /usr/lib/libcompression absent (cache-only).
- L1 sim27: brief says `sim27-B270`; xbld3 found no such build/UDID, substituted iOS27.0-24A434 cryptex sim (cache-only, no standalone dylib). This lane re-verifies B270-absent (simctl list + find), reuses 24A434, tags sim=24A434.
- L2 Pal26.5-sim: iOS 26.5 23F77 standalone dylib (xbld3: 961088B, nm 621, Pal+rep_distance+maxDistance). Spawn route.
- L1/L2 route: sim-built harness + `xcrun simctl spawn` on dedicated devices xbld4-270 / xbld4-265 (create own, boot, delete at end; never touch pre-booted devices, never Simulator.app per R3.37).
- Per-CR tag: holds-host/sim/Pal or single-leg-with-reason. Decode+MOK every cell, no exceptions.

## 1. Method per cell (reuse xbld3 §2)
- run_cell.sh CELL INPUT SELECTOR: encode input ×3 legs → sha256 → cmp L0/L1 L0/L2 → S2.8 walk ×3 (sum==orig, FF-final, trailing 0) → decode MOK (default 7 pairs incl cross; FULL=1 → 3×3).
- gen.py: deterministic inputs (seeds fixed). foot.py: footer dump (flags/modes/counts) per block. walk.py: S2.8 walk.
- Harnesses fresh (no xbld3 file reads): enc_probe.c (encode file→file, selector arg), dec_probe.c (decode file→file, ret census). Host build: xcrun clang -lcompression. Sim builds: xcrun -sdk iphonesimulator clang -lcompression (verify arch arm64).
- Evidence: logs/<cell>.log transcript + work/<cell>/{in,L0,L1,L2 enc,dec} + sha256sums.txt. MOK fail count per cell.
- lldb: one dispatch spot (x5==0xe05 at decode entry, host) + one CEILS-site break attempt (see R5D). Record-only, no decompiler output in repo (R3.45).

## 2. Row 5 — SUFLANE/BOTHE/CEILS/APIFM matrices (target ~24 cells)
R5A SUFLANE (suffix-lane matrix, 8 cells). Goal: force distance substream w/ varied suffix_bits + lane spread, byte-compare.
- R5A1..A4: period-P ×64K (P=100/1000/10000/60000) L5. Expect multi-dist, sb spread, SAME.
- R5A5/A6: two-dup mixture (D1=512 near + D2=200000 far) ×128K, L5/L9. Expect sb0 + sb>8 mix.
- R5A7: random-alpha64 256K L9 (many far dists, lane wrap pressure).
- R5A8: R5A1 input × E01 (suffix-lane under fast parse).
R5B BOTHE (both-escape matrix, 6 cells). Goal: lit_short=3 AND len_short=escape in same token (long lit-run + long match).
- R5B1: 300B lit-run + 500B match @D4096, L5. R5B2: same L9. R5B3: 300B run + len255-boundary match (extra==255 5-byte form, S3.10.b). R5B4: multi both-esc (4× repeat of B1 unit). R5B5: both-esc + new_dist (5-bit len path). R5B6: both-esc + rep (3-bit len path). All: SAME + walk + MOK.
R5C CEILS (ceiling matrix, 5 cells). Goal: scratch-ceiling shapes R→64K (S4.2.e), no forge (replay only; forges = GAP-04 H3).
- R5C1: noisy-alpha200 60K L5 (big literal/token counts, near-ceiling attempt). R5C2: same L9.
- R5C3: 64K incompressible (alpha256 rand, expect raw fallback or single COMP; record which).
- R5C4: 100K mixed (50K textlike + 50K rand) L5 (multi-block ceiling walk).
- R5C5: Pal-65407 boundary rerun carrier: 65407B textlike L5 (record splits/counts per leg; ACCEPT/reject census = encode shape, not forged ib).
R5D APIFM (API family matrix, 5 cells + sweep).
- R5D1: empty input (expect 1B `ff` all legs). R5D2: 1-byte `A` (expect 7B S2.7). R5D3: 2-byte `AB` (8B).
- R5D4: NULL-vs-explicit scratch 256K textlike L5 (ret equal + sha equal per leg, then cross-leg).
- R5D5: selector sweep 1K textlike: E00/E01/E05/E09 sizes + E02/E0F ret0 + scratch sizes (enc/dec per selector) ×3 legs. (Extends xbld3 R1 sweep; E01 column feeds S2.)

## 3. Row 6 — MAXSZ edges (target ~10 cells, small-scale + forged-ds ladder)
- R6C1: C6-shape: encoder outputs never violate footer_offset<ds (verify on all R5/R7 enc files: footer_offset<ds per COMP block, all legs).
- R6C2: C7-shape: footer+10<remaining on same corpus (strict <, terminator present).
- R6C3: forged raw ds ladder: ds∈{0,1,2,MAX=0x7fffffff w/ truncated payload→expect 0, 0x80000000→expect 0} ×3 legs decode census. (No 2G allocs: truncated-payload forges only; record ret.)
- R6C4: forged COMP ds ladder: take smallest R5 COMP block, patch ds to {0, MAX} keep rest → expect 0 both, all legs.
- R6C5: C3 ds>MAX encoder-side: 100K/1M encodes → all ds ≤ MAX (check), all legs.
- R6C6: multi-block total>block: 2M alpha32 L5 walk sum==orig (total-vs-per-block note).
- R6C7: raw-huge analogue: 1M incompressible → single raw ds=1M + ff (S5.3 step4), SAME.
- R6C8: sb24+ field-arithmetic note: no encoder output with suffix_bits≥24 at ≤4M scale (scan R5/R7 dist syms; record max sb observed). Decoder k29+ = arithmetic (GAP-09), not probed here.
- R6C9: MAX+1 non-zero census (small): ds=0x80000001 raw forge → 0 all legs.
- R6C10: C13-relative sanity: S3.13 27B forge re-decode (ds=16M, d=1) ACCEPT all legs (control that big-ds ACCEPT works when C13-legal).

## 4. Row 7 — E01BE slice (target ~12 cells)
- R7C1..C4: E01 size matrix: {1K,64K,256K,1M} textlike-s7 × E01, SAME + walk + MOK.
- R7C5: E01 1M-text (alpha4 textlike, E01BE headline cell), SAME + splits + footers.
- R7C6: E01-vs-E05 byte-diff census on R7C1..C4 inputs (same leg E01≠E05 expected; record ΔB per input; cross-leg E01 SAME).
- R7C7: E01-vs-E09 same inputs (record ΔB).
- R7C8: E01 caps: noisy 256K E01 (tok/len/dist caps pressure; record max counts).
- R7C9: S5.5-test3-vs-4 boundary: count-10 vs count-11 single-distinct carriers E01 (RAW-vs-REPEAT/HUFFMAN mode flip; record modes per leg).
- R7C10: fresh-22 gate: 22B run E01 (stored/compressed threshold @21/22 per 03 §7.8; record tag per leg).
- R7C11: E01 >1M: 2M alpha32 E01 (splits + SAME).
- R7C12: E01 hash-step spot: totals {16382,16383,16384} textlike E01 (L9-analogue for E01; record first-split per leg).

## 5. Row 8 — long tail (target ~16 cells)
- R8E1 ENC29-scope: NULL≡explicit × {empty,1B,64K} E05 (ret+sha per leg, cross-leg). Zero-cap decode (cap=0 → ret0?) + tiny-cap (cap=10 → ret10 prefix?) census ×3 legs on S3.13-shape input. (No crash census; safe cells only.)
- R8E2 ENC29-scope: undersize-dst: 64K textlike E05 enc, decode cap=1000 → ret1000 + prefix MOK ×3 legs.
- R8C1 COMPL-lattice: P-dense spots P∈{2958,5000,7000} textlike L5 (lattice-origin cells; record splits/modes per leg, SAME).
- R8C2 COMPL-lattice: TOTAL-32K/64K: totals {32768,65536} alpha64 L5 (record splits, SAME).
- R8R1 REP3S-sites rep0: period-8 ×64K L5 (rep0-heavy; SAME + dist_count≈small).
- R8R2 REP3S-sites rep1-3: 4-way interleaved periods (force slot rotation) L5 + L9 (2 cells).
- R8R3 REP3S-sites: cross-block rep: 200K period-64 (rep state survives split; SAME + MOK).
- R8B1 BUDC-consts: budget doubling: 1M alpha16 L5 splits (expect ~9.5K/22K/48K/53K family; record + SAME).
- R8B2 BUDC-consts: budget caps: noisy 512K L5 (tok/len caps <0x4000 check; record max).
- R8L1 LANEP: lane-padding: small-HUFFMAN carriers (11B..40B distinct-alpha) L5 (record lane bytes + pad-zero check S5.6.b per leg, SAME).
- R8U1 XBLD2-U analogue: high-entropy 256K (alpha256 rand) L5/L9 (2 cells; expect raw or tiny-COMP; SAME).
- R8U2 XBLD2-U analogue: mixed COMP+RAW 1M (text head + rand tail) L5 (mixed-block walk + SAME).
- R8H1 XB3E-Hold analogue: cross-block 900K (dup head + rand tail, cf xbld3 R3C4) L5 (taken-match Δ + SAME + FULL MOK).
- R8H2 XB3E-Hold analogue: foreign-reject: LZFSE/ZLIB/LZ4 payloads → E05 decode ret0 ×3 legs (record per-codec ret).
- R8H3 XB3E-Hold analogue: silent-corrupt spot: 4K textlike E05 enc, flip payload byte @256 → ret==4096? content-diff? ×3 legs (record, no assertion beyond census).

## 6. Special rows (5)
- S1 b270-cache-bytes: sim27 cache bytes + shasum (no execution): `ls -l` + shasum-256 of dyld_sim_shared_cache* for 24A434 + any B270-named cache if found (expect none). L2 dylib shasum + nm counts (F1/F2/positive-control) as static anchor. Record-only.
- S2 E01-not-probed: E01 selector spot ×3 legs: {1K text, 64K period100, 256K alpha64} E01 encode + walk + MOK + E01-vs-E05 Δ. (Overlaps R7; S2 is the explicit CR-669-U4 close cell set, R7 is the slice.)
- S3 ramdisk attempt: `ipsw download/extract ramdisk` route attempt for iOS 27.0 libcompression (bounded: info/list only if download prohibitive; record exact failure or bytes+shasum if present). If absent → record + close as unacquirable with reason.
- S4 270sim-never-acquired: `find -L` for standalone 27.0 sim libcompression.dylib; if absent → record + close as unacquirable (cache-only confirmed). (Distinct from S3: S3=device ramdisk, S4=sim standalone.)
- S5 Pal-26.5-API: L2-leg APIFM + REP3S rerun: selectors E00/E01/E05/E09 + E02/E0F + scratch sizes on L2; NULL≡explicit on L2; R8R1/R8R2 inputs re-encoded on L2 + byte-compared vs L0/L1 (already in R8, S5 adds L2-API census + errno-untouched spot + thread-smoke single-run? thread-hammer = GAP-12, here only single-threaded census).

## 7. Pass/fail + verdicts
- Per cell: SAME_L0_L1, SAME_L0_L2, walk×3, MOK fails. Per CR-group: holds-host/sim/Pal if all cells SAME+MOK clean; else single-leg-with-reason + residual.
- Totals: run_cell cells count, SAME ratios, MOK fails, enc artifact count, sha256sums coverage.
- XBLD4.md §§: legs+deviation, method, rows 5-8 verdicts, specials, totals+evidence index, unresolved list, forbidden-contact attestation. Logs/ transcripts per cell.

## 8. Execution order
1. Legs verify (simctl list, find B270/24A434/23F77, cache ls+shasum=S1-part, L2 nm anchor). 2. Fresh harnesses + walk/gen/foot + run_cell.sh. 3. Device create/boot. 4. R5→R8→S2/S5 cells. 5. S3/S4 acquisition attempts. 6. lldb spots. 7. sha256sums + XBLD4.md. 8. Devices shutdown+delete. Checkpoint often.

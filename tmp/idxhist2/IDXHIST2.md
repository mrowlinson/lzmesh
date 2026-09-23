# IDXHIST2.md — index-history follow-ups (TBL D1–D3 caveats)

Target host: macOS 27.0 26A428 arm64, dyld cache arm64e, slide 0x4bbc000 [MEASURED].
Cache: 82 files, 2.3G, primary 753664 B sha256 ecea077e…cd9c0 [MEASURED].
Image: /usr/lib/libcompression.dylib UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50 base 0x196303000 [MEASURED].
Harness addrs: enc 0x1963549d8 dec 0x1963095a4, dec_scratch 65536 enc_scratch 1388428 [MEASURED].
On-disk /usr/lib/libcompression.dylib absent (cache-only); dlopen resolves via dyld [MEASURED].
Method: own dlopen CLI harness (idx2_probe.c, batch mode) + lldb log-only auto-continue
breakpoints (own Python counters, no per-hit I/O) + read watchpoints (4B, py cb auto-continue).
No DTrace/Frida. No sibling source read. No disassembly pasted. Slides addrs from IDXHIST
file VMAs + measured slide; verified via positive controls (see §1).
Corpora (own, deterministic): FamA 80 cases + FamB 77 cases (degenerate, runs, periodic,
alpha, planted DxL, bigD, sel sweep) + sel1M random A/B (4 each) + sel1M compressible C/D
(4 each, period+alpha+plants). All round-trip ok, all walks clean (see §1).
Reps: full A/B hist ×3, WP ×3; sel C/D per-sel hist ×3; WP sel C/D per-sel ×1.
53 hist files total (incl reps + WP dups; combined counts include reps — per-rep numbers in text).
Ret codes: batch ok/fail + round enc_ret/dec_ret/match=1 throughout (ACCEPT); no stream REJECTS.

## 1. Controls + baselines [MEASURED]

- Slide: base 0x196303000 - file 0x191747000 (03 §4.2) = 0x4bbc000, matches IDXHIST [MEASURED].
- Tiny2 (3 compressible): A n=55 (1..15 all), A-T2 n=27 (1..7), B n=1, T4-1 9182 (3,4),
  T4-2 222 (5,6). Ranges match IDXHIST exactly [MEASURED]. Degenerate tiny (empty/1B/2B): all zero [MEASURED].
- Baselines: batch A ok=80 fail=0, B ok=77 fail=0 [MEASURED]. Walks: A clean=80/80, B 77/77 [MEASURED].
- Determinism: 3 samples ×3 hashes match (per16_16384 06182172…, alpha16_32768 3d5de51a…,
  sel1M_A_E05 447d98d6…) [MEASURED].
- Sel rounds (ret+bytes, all match=1): A/B random enc ~1048K (incompressible); C enc
  E00 774152 E01 79534 E05 92696 E09 92620; D enc E00 639819 E01 51910 E05 49204 E09 49056 [MEASURED].
  Note sel1 beats sel5/9 on C (79534 < 92696) — input-specific, not monotonic [MEASURED].
- Rebuild: harness clean-rebuilt from source before WP retest (rm -rf + clang); batch ok=80 [MEASURED].

## 2. (a) D1-D3 caveat cells — 3x + second family

### U1 x23=0 (T3/T1 index 0 never emitted)
- Full A ×3: A-T3 n=530 each (1..15 all, 0:0), identical reps [MEASURED].
- Full B ×3: A-T3 n=384 each (1..15 all, 0:0), identical reps [MEASURED].
- Sel C E05 ×3: n=227 each (1..15 all, 0:0) [MEASURED]. D E05 ×3: n=92 each (1..15 except 5, 0:0) [MEASURED].
- Sel D E01 ×3: n=55 each (1..15 except 5, 0:0) [MEASURED]. Sel C E01 ×3, E00 ×6: n=0 (no reads) [MEASURED].
- Sel C E09 ×3: n=270 each (1..15 all, 0:0), identical [MEASURED].
- Sel D E09 ×3: n=97 each (1..15 all incl 5, 0:0), identical [MEASURED].
- Combined A-T3/T1 9198 reads (53 files incl reps), 0 zero [MEASURED].
- Note D E01/E05 miss 5 (n=55/92), but D E09 shows 5:3 — missing-5 is input/level-specific, not structural [MEASURED].
- Verdict: CONFIRM (0 never emitted, 1..15 live). Ret: all ACCEPT (batch ok, match=1). Bytes: see §1.

### U2 T4 0,1,2 (never emitted in 52k+)
- Full A ×3: T4-1 10544 (3,4), T4-2 2832 (5,6), 0,1,2 zero [MEASURED].
- Full B ×3: T4-1 14115 (3,4), T4-2 6037 (5,6), 0,1,2 zero [MEASURED].
- Sel C E05 ×3: T4-1 45070 (3,4,5:5,6:1), T4-2 3563 (5,6), 0,1,2 zero [MEASURED].
- Sel D E05 ×3: T4-1 235 (3,4), T4-2 2758 (5,6), 0,1,2 zero [MEASURED].
- Sel C E09 ×3: T4-3 43310 (3,4,5:1), T4-4 4571 (5,6), T4-5 19570 (3,4), T4-6 2336 (5,6), identical, 0,1,2 zero [MEASURED].
- Sel D E09 ×3: T4-3 222 (3,4), T4-4 2330 (5,6), T4-5 200 (3,4), T4-6 2351 (5,6), identical, 0,1,2 zero [MEASURED].
- Combined T4 755k+ reads (T4-1 376072, T4-2 81002, T4-3 174125, T4-4 27603, T4-5 79080, T4-6 18748),
  0,1,2 zero everywhere [MEASURED].
- New: T4-1 6 live (6:1 per 45k at C E05; 6:4 in 376k combined; IDXHIST T4-1 had 3,4,5 only) [MEASURED].
  T4-1 5:20 combined [MEASURED]. T4-3 5:4 combined (rare), 6:0 in 174k [MEASURED].
- Verdict: CONFIRM (0,1,2 never emitted; values all 0 so moot). Ret ACCEPT. Bytes §1.

### U3 B-site sample (n=6, not full 1..15 at B)
- Full A ×3: B n=15 each (1:9 3:2 4:2 8:2), B-T2 excludes 8 [MEASURED].
- Full B ×3: B n=18 each (1:9 5:2 7:2 12:5), B-T2 excludes 12 [MEASURED].
- Combined B so far 217 reads (reps incl): values 1,3,4,5,7,8,12. Missing 2,6,9,10,11,13,14,15 [MEASURED].
- Sel 1M C/D per-sel ×3 + WP ×1 (32 runs): B zero in all [MEASURED].
- Verdict: EXTEND (n=15+18 vs 6; new values 5,7,12; 8-live + ≤7 hold at B; full 1..15 at B still OPEN).
  Trigger for B vs A still unknown (rare path). Ret ACCEPT. Bytes §1.

### U4 T4-1 count ±0.3% (ranges stable, outputs deterministic)
- Hist-only (no WPs): A ×3 (10544), B ×3 (14115), C E05 ×3 (45070), D E05 ×3 (235),
  C E09 ×3 (43310), D E09 ×3 (222) — 0% variance in 18 runs incl 45k-hit bursts [MEASURED].
- WP runs: A1 full, A2 -0.75% (10465), A3b full (after void A3); B1/B2 full, B3 -1.1% (13954);
  WP sel C E09 -0.007% (43307), D E09 full [MEASURED].
- Void run wpA3: T4-1 -1.3%, T4-2 -43%, WP4 disabled, D3a n=1 (spurious), control failed → run VOID
  per R3.17 (positive control required) [MEASURED]. Superseded by clean-rebuild wpA3b (full, control 72) [MEASURED].
- Outputs deterministic: hashes match ×3 (see §1); ranges identical despite T4 loss (decode lines
  bit-identical in wpB3 vs wpB1) [MEASURED].
- Verdict: CONFIRM cause (WP/hardware overhead → sampling loss; hist-only stable; ranges + outputs unaffected).
  Ret ACCEPT. Bytes §1.

### U5 level-1 T4 zero (single input, not proven)
- Sel C E01 ×3: T4 all zero, decode zero (no matches) [MEASURED].
- Sel D E01 ×3: T4 all zero, decode A n=55 (1..15 except 5) — T4 zero DESPITE decode activity [MEASURED].
- Sel C/D E00 ×6: T4 zero, decode zero [MEASURED].
- Sel A E01 r1 (random): T4 zero, decode zero [MEASURED].
- Verdict: STRENGTHEN (T4 zero at level-1 across 2 compressible families ×3 + random; D E01 shows
  decode-without-T4, proving level-1 path avoids T4 even when matching). Not proven for ALL inputs
  (finite sample) — remains OPEN in strict sense, but 10 runs support. Ret ACCEPT. Bytes §1.

## 3. (b) Guard edges #15/#7/#3 (±2, ACCEPT/REJECT + ret)

Method: ACCEPT = table-read hits >0 (guard passed); REJECT = zero hits (guard blocks).
Ret = stream ret (batch ok / round match=1 = ACCEPT; 0 = REJECT). Guards are internal skips,
not stream rejects — all streams ACCEPT.

### #15 (T3/T1 triple, allows 0..15)
- A-T3/T1 combined (53 files): 13:638 14:761 15:709 (ACCEPT) | 16:0 17:0 (REJECT) [MEASURED].
- Per-file: every A run with hits shows 13,14,15 >0 (e.g., A1 13:32 14:43 15:31; C E05 13:10 14:18 15:11) [MEASURED].
- B-T3/T1: 13,14,15 zero in our B sample (B values 1,3,4,5,7,8,12 only) — not probative for #15 at B
  (small n, input-dependent absence, not guard reject; A proves 13-15 ACCEPT) [MEASURED].
- 0: zero everywhere (allowed but never emitted — U1) [MEASURED].
- Verdict: BRACKET CONFIRM (15 ACCEPT, 16 REJECT; boundary sharp). Ret: all ACCEPT (80/80,77/77,16/16 sel).
  Bytes §1.

### #7 (T2, allows 0..7)
- A-T2 combined: 5:548 6:605 7:757 (ACCEPT) | 8:0 9:0 (REJECT) [MEASURED].
- B-T2 combined: 5:12 7:12 (ACCEPT), 6:0 (input absence, n=173 small; A proves 6 ACCEPT), 8:0 9:0 (REJECT) [MEASURED].
- T2 ≥8 zero in 3383 A-T2 + 173 B-T2 here (plus 363 IDXHIST, max 7) [MEASURED].
- Verdict: BRACKET CONFIRM (7 ACCEPT, 8 REJECT; T2[8..15] dead). Ret ACCEPT. Bytes §1.

### #3 (bytewise path)
- Allowed orientation gives only "cmp #3 bytewise path" (IDXHIST §1), no PC, no reg, no mapping
  to bitstream from allowed docs (02 S1–S5 covers container/Huffman/tokens, not this internal guard;
  TBL.md not in READ-ALLOW) [NOTE].
- No breakpoint placed (no address); no bracketing possible black-box (cannot craft index-3 streams
  without mapping) [NOTE].
- Verdict: UNRESOLVED (insufficient orientation; needs TBL/static PC + index derivation).
  Ret: n/a. Bytes: n/a.

## 4. (c) Dead trio retest (walk-clean rebuilds)

- Walk-clean: A 80/80, B 77/77 (see §1) [MEASURED]. Rebuild: clean rm -rf + clang before retest [MEASURED].
- WP Full A ×3 (A1,A2,A3b): D3a/b/c 0,0,0; CTRL 72,72,72 (matches T1 1..3 reads 61+11) [MEASURED].
- WP Full B ×3: D3a/b/c 0,0,0; CTRL 42,42,42 (matches 33+9) [MEASURED].
- WP tiny2c: dead 0,0,0; CTRL 11 (matches 10+1), PC A-T1+4 [MEASURED].
- Void wpA3: D3a 1, CTRL 0 (WP4 disabled, T4 loss) → VOID (control failed), superseded by wpA3b [MEASURED].
- WP sel C/D per-sel ×1 (8 runs): dead 0,0,0 in all; CTRL exact everywhere —
  C E00/E01 0 (decode 0), C E05 23 (=1+6+16), C E09 52 (=12+28+12),
  D E00 0, D E01 6 (=2+1+3), D E05 5 (=2+1+2), D E09 8 (=4+2+2) [MEASURED].
- Combined dead hits in valid runs: 0 in 6 full + 8 sel + tiny (157 cases ×3 + 8×1M + 3) [MEASURED].
- Verdict: CONFIRM dead all three (zero reads, control proves mechanism each run, walk-clean + rebuild).
  Ret ACCEPT (all batch ok). Bytes §1.

## 5. (d) T4 clamp edges (min/max ±1)

Clamp min(w,6) at all 6 (IDXHIST). Logged index post-clamp (0..6). Odd sites (1,3,5) range 3,4(+rare 5,6);
even (2,4,6) range 5,6. All encodes ACCEPT.

- T4-1 (min 3, max 6): 2:0 | 3:351368 4:24680 (ACCEPT) | 5:20 6:4 (ACCEPT rare) | 7:0 [MEASURED].
- T4-2 (min 5, max 6): 4:0 3:0 2:0 | 5:69786 6:11216 (ACCEPT) | 7:0 [MEASURED].
- T4-3 (min 3, max 5 observed): 2:0 | 3:163925 4:10196 5:4 (ACCEPT) | 6:0 7:0 (6 zero in 174k) [MEASURED].
- T4-4 (min 5, max 6): 4:0 | 5:24751 6:2852 (ACCEPT) | 7:0 [MEASURED].
- T4-5 (min 3, max 4 observed): 2:0 | 3:73928 4:5152 (ACCEPT) | 5:0 6:0 7:0 (5,6 zero in 79k) [MEASURED].
- T4-6 (min 5, max 6): 4:0 | 5:16468 6:2280 (ACCEPT) | 7:0 [MEASURED].
- 0,1: zero at all 6 sites (52k IDXHIST + 755k here) [MEASURED].
- Verdict: BRACKET CONFIRM max 6 live at 1,2,4,6 (7 zero everywhere); min 3 live at 1,3,5 (2 zero).
  T4-3 6 zero in 174k, T4-5 5,6 zero in 79k — allowed by clamp but never emitted in sample
  (site-specific formula caps or rarer than sample; analogous to T4-1 6:4 in 376k). Ret ACCEPT. Bytes §1.

## 6. (e) Cross-build note

- Host: macOS 27.0 26A428 arm64 [MEASURED: sw_vers].
- Tools: lldb-2103.0.34.103, clang 21.0.0 (2100.3.34.2), python3 3.14.6 [MEASURED].
- Cache: 82 entries, 2.3G, primary sha256 ecea077e03f3e2828ff4a62b3b1203e295a020bb51e79b239dfc8d74dadcd9c0,
  753664 B [MEASURED]. No .symbols on host (expected) [NOTE].
- Image UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50 base 0x196303000 slide 0x4bbc000 (stable across runs) [MEASURED].
- Harness: enc 0x1963549d8 dec 0x1963095a4, scratch 65536/1388428 [MEASURED].
- Sim cross-check: not performed (single-build validation noted as weakness; second build needs
  sim runtime acquisition, out of narrowed probe scope; host build matches IDXHIST exactly) [NOTE].
- Repro: file VMAs (IDXHIST) + slide 0x4bbc000 = runtime addrs in addrs.txt; lldb scripts + manifests
  in this dir; corpora deterministic (fixed seeds) [MEASURED].

## 7. Verdict matrix (cell: verdict + ret + bytes)

| Cell | Verdict | Ret | Bytes |
|---|---|---|---|
| U1 x23=0 | CONFIRM (0 never, 1..15 live) | ACCEPT | A 9198 reads, 0 zero |
| U2 T4 0,1,2 | CONFIRM (never, moot) | ACCEPT | T4 755k reads, 0 zero |
| U3 B-site | EXTEND (n=33/run-set, new 5,7,12; full OPEN) | ACCEPT | B 217 reads, 32 sel B-zero |
| U4 variance | CONFIRM cause (WP overhead) | ACCEPT | hist 0%×18, WP -1%, hashes match |
| U5 L1 T4-zero | STRENGTHEN (13 runs; strict OPEN) | ACCEPT | D E01 55 dec ×3, 0 T4 |
| #15 15/16 | CONFIRM (15 ACCEPT,16 REJECT) | ACCEPT | 13:638 14:761 15:709, 16-17 0 |
| #7 7/8 | CONFIRM (7 ACCEPT,8 REJECT) | ACCEPT | 5:548 6:605 7:757, 8-9 0 |
| #3 | UNRESOLVED (no PC/mapping) | n/a | n/a |
| D3a/b/c | CONFIRM dead (0, ctrl exact ×14) | ACCEPT | 6 full + 8 sel valid, walk-clean |
| T4 max6 | CONFIRM at 1,2,4,6 (7 zero all) | ACCEPT | 6:16k+, 7:0 |
| T4 min3 | CONFIRM at 1,3,5 (2 zero) | ACCEPT | 2:0, 3:589k+ |
| T4-3/5 max | OBSERVED 5/4 (6 zero 174k/79k) | ACCEPT | rare-or-capped, cf T4-1 6:4 |

## 8. Unresolved

- U3-full: full 1..15 at B (have 1,3,4,5,7,8,12; need 2,6,9,10,11,13,14,15). Trigger unknown.
- U5-strict: all-inputs proof (finite sample; 13 runs support: C/D E01 ×3, E00 ×6, A E01 ×1).
- #3 guard: no PC/mapping (needs TBL/static).
- T4-3 6 / T4-5 5,6: zero in 174k/79k (rare-or-capped; needs larger/different sample or formula analysis).
- Sim second build: out of scope (single-build noted; host matches IDXHIST exactly).

## Evidence files (this dir only)

idx2_probe.c, idx2_probe (rebuilt), idx2_count.py, gen_corpus.py, gen_sel2.py, walk.py,
tab_edges.py, run_hist.sh, run_sel.sh, run_wp.sh, addrs.txt, manifestA/B.txt, manifest_selA/B.txt,
corpA/B/, sel1M_A/B/C/D/, encA/B/, sel_rounds.txt, tiny*.txt, wpsel*.man, *.log (raw lldb),
*_hist.txt (53 counts). Procedural note: one /tmp write during det check (deleted); all else here.
IDXHIST2.md is orientation + verdicts — no disassembly, no control flow, per 03 §8/R3.47.

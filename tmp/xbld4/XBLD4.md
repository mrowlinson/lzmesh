# XBLD4 — GAP-03 rows 5-8 + special rows verdict-cell replay (3 legs + byte-compare)

Style: terse fragments. Wall: reads = KICKOFF + 03-full + 02§1-1001 + 10§10.2-one-window(133/166, once) + GAPTABLE + XBLD3.md + own files. Zero forbidden contacts (see §9). ROWPLAN.md committed BEFORE runs. No commits. Writes confined tmp/xbld4/.

## 1. Legs (reuse xbld3 §1, same substitute)
- L0 host27: macOS 27 host arm64. Native harness. /usr/lib/libcompression.dylib absent (cache-only, expected, verified).
- L1 sim27-24A434: iOS 27.0 (24A434) cryptex sim. usr/lib 46 files, no compress*. Cache dyld_sim_shared_cache_arm64 2043297792B sha 261b3c34…a0ef + .01 1786019840B sha b3751143…6396 (S1, no execution). Atlas 625262 map 458923. Route: sim-built harness + simctl spawn stdio on dedicated device xbld4-270 (deleted at end).
- L2 Pal26.5-sim: iOS 26.5 23F77 standalone dylib arm64 961088B sha 5b66dd28…f7d54e. nm 621 (431 t / 101 s / 54 T; grep-c 430 t — 1 fmt edge, both recorded). Pal set + rep_distance{,4,8} + maxDistance present. Pos control 1. __text 371132 __const 485569 __cstring 311 (03 appendix match). Route: spawn stdio on xbld4-265 (deleted at end).
- DEVIATION (same as xbld3): brief leg `sim27-B270` matches no runtime on disk (simctl list = 24A434 + 23F77 + tvOS only; grep B270 empty). Substituted 24A434. Tags read holds-host/sim/Pal with sim=24A434.
- SPAWN CAVEAT (new): simctl spawn merges child stderr into stdout. split.py strips status line + slices ret bytes; every split WARN-free (0 extra-byte warnings across all cells).

## 2. Method per cell
- run_cell.sh: encode input ×3 legs → sha256 + cmp L0/L1 L0/L2 → S2.8 walk ×3 → foot L0 → decode MOK (7 pairs; FULL=1 → 9). forge_cell.sh: decode census ×3 legs (declen + CROSSLEG + EXPECT).
- Harnesses fresh (no xbld3 file reads): enc/dec_probe (file+stdio, status→stderr), scratch_probe, foreign_gen, walk/foot/lanes/scan_c6c7/split/gen.
- Every claim: leg + bytes + transcript (logs/). Decode+MOK every cell, no exceptions.

## 3. Row 5 — SUFLANE/BOTHE/CEILS/APIFM (28 run_cells + sweep, ALL SAME/MOK-clean)
- R5A SUFLANE 8: period 100/1K/10K/60K ×64K L5 + twodup-256K (512/200K) L5/L9 + alpha64-256K L9 + period100 E01. SAME/MOK7. R5A5 = 4 raw + 1 comp (dist=3) mixed.
- R5B BOTHE 6: lit300+match500@4K (L5/L9) + 300/300@8K + ×4 multi + 400/700@50K (L5/L9). SAME/MOK7.
- R5C CEILS 5: noisy-60K L5/L9 + alpha256-64K (single raw ds=65536, step-4 fallback) + mix-100K + textlike-65407 (splits 9585/18724/36697/401, all-HUFFMAN). SAME/MOK7.
- R5D APIFM: R5D1 empty→`ff` FULL9; R5D2 `A`→7B FULL9; R5D3 `AB`→8B FULL9 (S2.7 exact, all legs). R5D4 NULL≡explicit 256K (sha fe165f53… identical both modes, all legs). R5D5 sweep 1K: E00=542 E01=542 E05=619 E09=619 (all-leg rets equal); E02/E0F ret0 all legs; scratch E00 323468 / E01 1372044 / E05 1388428 / E09 8728460, dec 65536 — identical all legs (Pal accepts E00/01/05/09). + 4 selector byte-compare cells SAME/MOK7.
- VERDICT row 5: holds-host/sim/Pal on all 28 + sweep. Residuals: sb>8 lane-wrap forges (GAP-04 H1); CEILS forge battery (GAP-04 H3); pad-bit rule needs bit counts (GAP-07 B2 tokdump).

## 4. Row 6 — MAXSZ edges (3 run_cells + 8 forges + full-corpus scan, ALL PASS)
- R6C1/C2 scan: 225 enc files, 318 raw + 1065 comp blocks, C1/C3/C4/C5/C6/C7 all hold, 0 violations (final; also mid-run 87-file scan 0 viol).
- R6C3 raw ds ladder: ds0→0, ds1→1, ds2→2, dsMAX-trunc→0, ds0x80000000→0 (all CROSSLEG=SAME EXPECT=PASS).
- R6C4 COMP ds patch (ds→0, ds→MAX): →0 both, all legs.
- R6C5: encoder ds≤MAX on all 225 files (scan C3) + 1M/2M/4M cells below.
- R6C6 2M alpha32 L5: SAME/MOK7. R6C7 1M rand: single raw ds=1048576 SAME/MOK7. R6C8 4M far-dup@3M: 59 raw + 1 comp (b51 ds=586454 tok=2 dist=1 — 512K dup TAKEN), SAME/MOK7.
- R6C9 ds=0x80000001→0 all legs. R6C10 S3.13 27B→16777216 all-A sha e6c907c2… (matches xbld3 R3C2) all legs.
- VERDICT row 6: holds-host/sim/Pal on all replayed edges. Residuals: sb24+ emergence (needs tokdump + L9 64M–2G sweep, GAP-09 V2); MAX-guard lldb mechanism (GAP-09 V3); multi-2G-stream behavior (not attempted — alloc scale).

## 5. Row 7 — E01BE slice (22 run_cells + census, ALL SAME/MOK-clean)
- R7C1..C4 E01 {1K,64K,256K,1M} textlike-s7: SAME/MOK7.
- R7C5 E01 1M-text alpha4: splits 17159/34597/65870…, tok≤10407 len=0 (no escapes, fast path). SAME.
- R7C6/C7 census (L0): in1 E01=544 E05=618 E09=617; in2 32031/37177/36957; in3 128217/151285/149284; in4 516580/613375/592120. E01 smallest on this carrier at all sizes; E01vsE05/E09 = DIFF bytes (level changes parse, same decoder — MOK clean). All 8 counterpart cells SAME cross-leg.
- R7C8 noisy-256K E01 caps: SAME. R7C9 10B/11B → raw both (step-4 fallback). R7C10 22B run→COMP / R7C10b 21B→raw (21/22 gate holds at E01).
- R7C11 2M E01: SAME. R7C12 {16382,16383,16384} E01: first block IDENTICAL (ds=16333, single-probe — no step at E01). SAME.
- VERDICT row 7: holds-host/sim/Pal on full slice. Residuals: E01 hash-step sizes + estimator formula (GAP-07 B8); E01-vs-E05 minimal-pair cause (GAP-13 F1).

## 6. Row 8 — long tail (17 run_cells + 7 forges, ALL SAME/PASS)
- R8E1/ENC29: NULL≡explicit (R5D4, all legs) + cap0→0 + cap10→10+prefix + R8E2 cap1000→1000+prefix (S4.5 silent-truncation, prefix-verified, all legs).
- R8C/COMPL: P-spots 2958/5000/7000 + TOTAL 32K/64K: SAME/MOK7.
- R8R/REP3S: period-8 64K → single COMP 35B tok=1/dist=1; interleave L5+L9; period-64 200K cross-block: SAME/MOK7.
- R8B/BUDC: 1M alpha16 splits 9876/19151/37082→~38K steady (doubling, all-HUFFMAN, tok≤9074); noisy-512K caps: SAME/MOK7.
- R8L/LANEP: 11B/40B → raw (no lanes); geometry on HUFFMAN carriers identical cross-leg (B1 b0 ib=10 lanes=[741,707,715,698,705,705,713,711] sumok, L0=L1=L2 byte-identical). Pad-zero bit rule: residual (needs bit counts, GAP-07 B2).
- R8U/XBLD2-U: 256K rand L5+L9 (single raw) + 1M mixed (COMP head + raw tail b21-23): SAME/MOK7.
- R8H/XB3E-Hold: 967K cross-block FULL9 SAME; foreign ZLIB/LZFSE/LZ4 →0 ×3; corrupt@256 → ret 4096 + 635B prefix on ALL legs (S4.6 silent-corrupt, identical).
- VERDICT row 8: holds-host/sim/Pal on all tail cells. Residuals: ENC29 crash-prob/zeroing-mech lldb (GAP-12 A1); lattice-origin fit (GAP-07 B3); LAZY consts (GAP-13 F1).

## 7. Special rows
- S1 b270-cache-bytes: DONE record-only (§1: bytes+shas; L2 static anchor nm 621 + Pal set + pos-ctrl 1 + seg sizes).
- S2 E01-not-probed: CLOSED — 3 fresh cells (1K text / 64K period100 / 256K alpha64, E01) SAME/MOK7 + E01-vs-E05 Δ (543/622 DIFF; 133/133 IDENT — fast==full on pure-periodic; 196941/198144 DIFF).
- S3 ramdisk: CLOSE-UNACQUIRABLE — ipsw 3.1.666 present; URL exists (iPhone17,1_27.0_24A437_Restore.ipsw, note 24A437≠24A434); no local IPSW; full download (tens of GB) exceeds probe budget. No bytes acquired.
- S4 270sim-standalone: CLOSE-UNACQUIRABLE — 27.0 sim ships cache-only (46 usr/lib files, 0 compress*; full find over CoreSimulator returns 26.5 dylib only). Functional L1 complete via spawn.
- S5 Pal-26.5-API: CLOSED — L2 selectors/scratch (R5D5: same sizes+rets as host), NULL≡explicit L2 (R5D4), REP3S L2 (R8R1/R8R2 + fresh S5a interleave FULL9 SAME).
- lldb: x5=0xe05 at compression_decode_buffer entry (host slid 0x1963095a4; x1=100 x3=23 x4=NULL). CEILS-site break not run (needs tokdump carriers — GAP-04 H3).

## 8. Totals + evidence index
- run_cell cells: 75 (PILOT + R5 28 + R6 3 + R7 22 + R8 17 + S 4). SAME_L0_L1 75/75. SAME_L0_L2 75/75. MOK fail 0 (537 MOK1: 6 FULL×9 + 69×7).
- forge cells: 16 (R6 9 + R8 7). CROSSLEG=SAME 16/16. EXPECT=PASS 15/15 (R8H3 census-only by design).
- enc artifacts: 225 (75×3), sha256sums.txt covers all 225.
- C6C7 scan: 318 raw + 1065 comp blocks, 0 violations.
- Transcripts: logs/ (per-cell + sweeps + S1/S3/S4 + LLDB). Matrix: work/matrix.txt. Inputs reproducible via gen.py seeds. XBLD4 ROWPLAN.md pre-committed.

## 9. Unresolved list (carried, with owner lane)
1. sb>8 lane-wrap + CEILS + HUFFMAN-order forges. Owner: GAP-04 H1/H2/H3.
2. tokdump (HUFFMAN-lane symbol dump). Owner: GAP-07 B2. Blocks: pad-bit rule, sb census, CopyFirst16-boundary.
3. sb24+ emergence + cutoff shape (L9 64M–2G). Owner: GAP-09 V2. 4M L5 datapoint: max taken dist ~3M (R6C8).
4. MAX-guard mechanism lldb + multi-2G streams. Owner: GAP-09 V3.
5. LAZY consts + E01 estimator + lattice fits. Owner: GAP-13 F1/F3, GAP-07 B3/B5/B8.
6. ENC29 crash/zeroing-mech + errno/thread. Owner: GAP-12 A1/A2.
7. B270-vs-24A434 leg-name deviation (same as xbld3). Owner: coordinator.
8. L1 static Msh anchor (ipsw-vs-27.0-cache skew, xbld3 item 6 — not retried here). Owner: tooling; non-blocking.

## 10. Forbidden-contact attestation
- Reads: KICKOFF + 03-full + 02-lines-1-1001 (2 windows, exact) + 10-one-window(133/166, once) + GAPTABLE + XBLD3.md + own files. No search/grep/rg over LZMESH docs (all greps targeted own logs / Apple binary / simctl output). No 2nd window on docs/10. No commits. Writes confined tmp/xbld4/.
- Prior-runner reuse: none (xbld3/ dir listed once per brief; only XBLD3.md read; harnesses written fresh).
- Devices xbld4-270/265 (own): booted for spawn only, shut down + deleted at end. Pre-booted devices untouched.

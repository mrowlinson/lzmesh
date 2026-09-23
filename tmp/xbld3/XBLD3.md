# XBLD3 — GAP-03 rows 1-4 verdict-cell replay (3 legs + byte-compare)

Style: terse fragments. Wall: reads = KICKOFF + 03 + 02§1-1001 + 10§10.2-one-window + GAPTABLE + own files. Zero forbidden contacts (see §8).

## 1. Legs
- L0 host27: macOS 27.0 26A428 arm64. Harness `enc_probe_host` (clang -lcompression), native. /usr/lib/libcompression.dylib absent (cache-only, expected).
- L1 sim27-24A434: iOS 27.0 (24A434) cryptex sim. No standalone dylib (usr/lib 46 files, no compress*); cache dyld_sim_shared_cache_arm64 (2043297792B) + .01 (1786019840B). Route: sim-built harness + simctl spawn on dedicated device xbld3-270 (deleted at end).
- L2 Pal26.5-sim: iOS 26.5 23F77. Standalone dylib arm64 961088B sha 5b66dd28...f7d54e. nm 621 (F1 PASS). Pal set + rep_distance{,4,8} + maxDistance present. Pos control 1. __text 371132 __const 485569 __cstring 311 (match 03 appendix). Route: sim-built harness + spawn on xbld3-265 (deleted at end). Host-side dlopen fails (platform iOS-simulator vs macOS) — recorded, spawn used.
- DEVIATION 1: brief leg `sim27-B270` matches no build/UDID on disk. Used iOS27.0-24A434. Tags read holds-host/sim/Pal with sim=24A434.

## 2. Method per cell
- run_cell.sh: encode input × 3 legs → sha256 + cmp L0/L1, L0/L2 → S2.8 walk ×3 (sum==orig, FF-final, trailing 0) → decode MOK (default 7 pairs incl cross; FULL=1 → 3×3).
- Every claim: leg + bytes + transcript (logs/). Decode+MOK every cell, no exceptions.

## 3. Row1 — Q1F5E hash consts (CR-948-U11 TERMINAL-OPEN)
Cells: 30 run_cell + 3 scripts. ALL SAME both legs, MOK fail 0.
- R1C1 18 cells: totals {16382,16383,16384,32766,32767,32768,65534,65535,65536} textlike-s7 × L5/L9. SAME/MOK7 each. First-block splits L5 29121 / L9 29128 (32767+).
- R1C2 8 cells: totals {2047,2048,4095,4096,8191,8192} prefix_tail-forcer × L9 + {4095,4096} × L5. SAME/MOK7. All single COMP 1176B → sub-16K steps unobservable w/ carrier (enc « 16K budget).
- R1C3 2 cells: 2M 44blks / 4M 86blks alpha32-s11 L9. SAME/MOK7. Leading splits identical (13534,26063,50057...); common prefix 1365639/1375543B → flat 2M→4M (clamp-21 consistent).
- R1C4: 1M textlike 10× L0 ret 193844 distinct_sha 1; L1/L2 3× same; cross-leg sha 5b99f2bb... (5 files).
- R1C5: 256K null==explicit per leg ret 49077; all 6 sha 471f2b4b...
- Sweep 1024B: E00=584 E01=366 E05=340 E09=339; E02/E0F ret0. Scratch E00 323468 E01 1372044 E05 1388428 E09 8728460, dec 65536 — identical all legs. Pal26.5 accepts 0xE00/01/05/09 (measured).
- Step-shape bonus: L5 block1 identical across 32766/7 + 65534/5 (no L5 dependence). L9 32766→32767 block1 DIFFERS (29121→29128B) = step visible; 65534→65535 identical (no step on carrier). Single-block 16382/3 confounded (whole-block table, body diff@8 both levels).
- VERDICT CR-948-U11: holds-host/sim/Pal on all 30 replayed byte-identity cells. TERMINAL-OPEN carried: hash-const VALUES + step mechanism need lldb table capture (owner lane).

## 4. Row2 — T1SRCE/C9SBE (CR-990/982)
Cells: 7. ALL SAME/MOK7.
- R2C1-a16 1M L5: 29 blks 9888,19137,36945,...→~39K steady. All-HUFFMAN 0x0492. max tok 9158 len 1027 dist 9083.
- R2C1-a256 1M L5: 1 blk raw ds=1048576 (step-4 fallback). SAME.
- R2C2-lit 100K: 29316,60112,12972. R2C2-match period64: 1 blk. R2C2-mix: 29316,73084 (first split == lit-only → prefix-causal).
- R2C3 2M alpha128 L5+L9: 35 blks 16385,32768,62448×N; L5/L9 splits IDENTICAL. Literals-only (tok≤3 len≤15).
- VERDICT CR-990 + CR-982: holds-host/sim/Pal on TEST2/INIT/+9/RECOMP-stop/CUTHEAD-tagseq/end-gate-walk+MOK. Residual: cap-fail side tok/len ≥0x4000 unobserved (max 9158/1027) → P2 B1 hunt.

## 5. Row3 — MINLENE (CR-929..934) + SW3QE-C13 (CR-949..953)
- R3C1 12 cells alpha256 L1..12 D1024: all raw 8198B SAME/MOK7 (gate moot, identity holds).
- R3C1B 18 cells alpha64 (L1..12 D1024; L8/9 × D100/D16384; L1+L9 spots): SAME/MOK7. L0 footers: tok 52/dist 50 const, lit −1/B from L4 (plant merged w/ background; isolated L9 bisection residual). Slope L16..512 ≈0.75B/B taken.
- R3C2 S3.13 27B → 16777216 'A's: ret exact all legs, sha e6c907c2... identical. FORMAT-min2 ACCEPT holds-host/sim/Pal.
- R3C3: trunc{1,5,9,16,20,24,26}→0 (7×3); tags 02/7f/fe→0 (3×3); tok27 C14→0 (3); cap100→ret100 + A-prefix (3). All expected, all legs.
- R3C4-cross3: 16 blocks; dup-vs-random-tail Δ5658B → 904K/15-block match TAKEN. SAME + MOK 9/9 FULL. (cross/cross2 single-block SAME 9/9.)
- VERDICT CR-929..934 + CR-949..953: holds-host/sim/Pal on all replayed cells (gate behavior, min2-ACCEPT, C14/trunc/tag/clamp, cross-block). Residuals: isolated L9 take-bisection (zero-background carrier); C13-proper dist-forge (GAP-04 H1).

## 6. Row4 — COPYB-U6 (CR-469)
Cells: 14, ALL FULL 3×3, MOK 9/9, SAME both.
- R4C1 runs 64/1K/64K/1M; R4C2 periods 1/2/3/4/8/16 ×64K + p1/p16 ×1K; R4C3 1M-run + 16M-run.
- 16M-run: all 3 legs emit EXACT S3.13 canonical 27B (cmp clean vs forge3/s313.bin), incl Pal26.5.
- VERDICT CR-469: holds-host/sim/Pal ×14. U6 caveat residual: no direct CopyFirst16-boundary forge (needs tokdump, GAP-04 H1).

## 7. Totals + evidence index
- run_cell cells: 83 (PILOT + 82 R*). SAME_L0_L1 83/83. SAME_L0_L2 83/83. MOK fail 0 (620 MOK1 incl PILOT 9 + R3C2 3).
- enc artifacts: 249 (83×3) + scripts; sha256sums.txt covers 246 R* enc files.
- lldb: $x5=0xe05 at decode entry (host). 150 step-inst lands in scratch-malloc (NULL mode) — impl-addr capture incomplete (stripped host, expected). Logs LLDB-dispatch*.log.
- Static: L2 nm anchor complete (LEGS.md). L1 ipsw route FAILED: `ipsw dyld image` on 27.0 sim cache returns 0 lines (tool/cache skew, 2 attempts) → L1 static anchor unacquired; L1 functional anchor complete. NOTE: macOS has no `timeout(1)` — first ipsw attempts never executed (corrected on retry).
- Transcripts: logs/ (run_cell per cell + R1C4/R1C5/R1C1-prefix/R3C2/R3C3/LLDB). Matrix: work/matrix.txt. Inputs reproducible via gen.py seeds.

## 8. Unresolved list (carried, with owner lane)
1. CR-948-U11 TERMINAL-OPEN values: hash-const bytes + hb-step mechanism (lldb table-size capture). Owner: finder-micromodel lane. This lane: byte-identity holds ×30.
2. Sub-16K step observability (forcer gave single block). Owner: GAP-10 W1.
3. RECOMP cap-fail side (tok/len ≥0x4000). Owner: GAP-07 B1 (P2 rows 5-8).
4. Isolated L9 take-bisection (zero-background carrier). Owner: GAP-13 F1 trap matrix.
5. C13-proper + CopyFirst16-boundary forges. Owner: GAP-04 H1.
6. L1 static Msh anchor (ipsw-vs-27.0-cache skew). Owner: tooling; non-blocking (functional L1 complete).
7. B270-vs-24A434 leg-name deviation (see §1). Owner: coordinator (confirm 24A434 accepted as sim27).

## 9. Forbidden-contact attestation
- Reads: KICKOFF + 03-full + 02-lines-1-1001 + 10-one-window(133/166) + GAPTABLE + own files. No search/grep/rg over LZMESH docs (all greps targeted own logs / Apple binary / simctl output). No 2nd window on docs/10. No commits. Writes confined tmp/xbld3/.
- Prior-runner reuse: none (tmp/xbuild* never opened — outside READ-ALLOW; harnesses written fresh).
- Devices xbld3-270/265 (own): booted for spawn only, shut down + deleted at end. Protected Booted 26.5 device untouched.

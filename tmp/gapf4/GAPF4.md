# GAPF4 — gapf4-RELAUNCH verdict (P0 GAP-13-F4 U6-short +8/cost + cost-formula uniqueness)
Lane clean-room. Deck-first. Terse fragments. Depth max.

## Provenance (allow-list only, pred-before-meas)
- Deck PREDICTIONS.md sha87a207dee33a34a31bc3ec2a26e1895c0fdea3ed19c2d943037155483420cdeb, mtime Sep16 22:48, CK0 2026-09-17T02:48:44Z BEFORE all probes (build/smoke/cells/lldb after). Pred-before-meas holds.
- Reads: LZMESH KICKOFF o1/l500; 03 o1/l2000; 02 o1/l500 + o501/l501 (L1-1001 ONLY); 10 o133/l166 ONCE (never again). Sibling OURS FINDINGS.md windows (CR-948-U6, CR-189/190/744-U) + GAPTABLE.md windows (GAP-13-F4). No search/grep/rg docs. No other reads. Prior tmp/gapf4 files (CHECKPOINT1/2, sbtable.py, not mine) untouched, never read.
- Writes tmp/gapf4/ ONLY. No commits. Own code only (probe/gen/parse/guess/run). lldb Apple TEXT only (dispatch). One /tmp file (lldb test out) created+deleted immediately (outside WRITE-ALLOW, cleaned, no residual; noted, not repeated).

## Method (own, single-block zeros-sea, distc≈1-2)
- Ln7 trick (CR-189 §2b): Q@ p=dF, G@0 (G0!=Q0, G1..=Q1..), near Q0..6 @p-dN. Far misses at p, hits Lf-1 at p+1. Near7 at p, near6 falls at p+1. T=7. No backext (p-1 0x59 vs p-dN-1 0; G0!=Q0). Bridge Q6=0 iff gap>=7 (d=1 rep0 beats d=gap new). Tail 0x58+4z (<7, no match, breaks far longer).
- Short traps (U6): cur7@far-expensive, next L@near-cheap (L3..8). Far Q0..6 @0, near Q1..L @p+1-dN, Q@p. Gaps random (no zeros-run new). Tail 0x58+4z. Short-hash surfaces len<7 at p+1; long T=7 filters. B27 swap (cur cheap near, next expensive far, p=dNextFar).
- Single controls: P@0 + P@d, tail 0x58 (+50z for B30 N>=22 COMP, else RAW).
- Parse own: walk/footer/byte_region (RAW/REPEAT only; Huffman=>INVALID, 0 observed)/suffix lanes (sb bits, i%8, advance sb)/tokens/dists. Intended = exact-len new (TAKE dist_cur len7 vs SKIP dist_next len Lf-1/L). Extras ignored (near-far len5/6 tidx1 + far-remainder len4-6 tidx4 after TAKE). Exact-len finder (10 OTHER→TAKE fixed).
- MOK every cell: dec via own dlopen (NULL scratch, 0xE05), declen==inlen AND memcmp==0. Walk ok + sum==n + term final.
- Levels: A Ln7 big-gap L9 (finder reaches 1-2M; L5 spots A29/A30 both HIT, no lottery). B short L5 (short-hash path) + B34/B35 L9 (level check). B37 follow-up L5 len6 D-17 (P8-vs-P12, pred stated pre-run: P8 SKIP vs P12 STAY).

## Results (77 deck + 1 follow-up B37 = 78 probes, 78/78 MOK, 77/77 deck scored, 0 INVALID)
- Full deck rerun (fixed finder/B27/B30): n77 mok77 scored77 H0hit68. MISS-H0 9 (all short L5: B02,B03,B05,B06,B07,B08,B25,B26 + B35 L9). All 9 TAKE where H0 SKIP (short blocked). B34 L9 SKIP (H0 HIT, level split).
- Rival scores (69 cost cells ln7+short; 8 singles excluded): H0 60/69. H1_t5 (P8 <=5) 66/69 miss B03,B26,B34. H1b_t6 (P8 <=6) 67/69 miss B26,B34. P10 <6 68/69 miss B34. P12 <=6 68/69 miss B34. P16 <=6 68/69 miss B34. H3(>=) 44/69. H4(bitlen) 52/69. H5(+5) 51/69. H6(3x) 35/69. H7(5x) 39/69.
- B37 (L5 len6 D-17): TAKE dist1048576 len7, enc56, MOK1. P8 SKIP pred vs P12 STAY pred. Meas STAY supports P>=10 (P8 dead for len6). Confirms B26.
- lldb: x5=0xE05 at libcompression`compression_encode_buffer (Apple TEXT). Dispatch confirmed.

## Kill-map (rival -> killing cells, pred=meas)
- H3 non-strict (>=): 14 tie-STAY (A05 16>16?F, A08 20>20?F, A10 20>20?F, A19 20>20?F, A24 20>20?F, A26 12>12?F, A27 8>8?F, A35 16>16?F, B01 -12>-12?F, B10 -4>-4?F, B12 8>8?F, B18 8>8?F, B19 12>12?F, B21 16>16?F). All TAKE (STAY). H3 predicts SKIP (>=). Dead.
- H4 bitlen: A08 TAKE kills (H4 SKIP: Dbitlen15 20>19 T; sb D16 20>20?F STAY). A09 TAKE kills (H4 SKIP Dbitlen15; sb D16 STAY). A24 TAKE kills (H4 SKIP Dbitlen15; sb D16 STAY). B12 TAKE kills (H4 SKIP Dbitlen3 both; sb D4 tie STAY). 4+ edges (8185, 1048569, 1048575/76, 2097145). Steps at 2^k-7 (sb), not 2^k (bitlen). Dead.
- H5 +5: B11 SKIP kills (H0 8>7 T vs H5 8>8?F). B14 SKIP kills. B17 SKIP kills. 3+ D3-Dlen2 SKIP. Dead.
- H6 3x: A03 SKIP kills (20>17 T vs 15>17 F). A06,A12,A14,A16,A18,B15,B22 SKIP kill (8+). Dead.
- H7 5x: A02 TAKE kills (16>17?F vs 20>17 T). A11,A13,A15,A17 TAKE kill (5+ D14-Dlen4 STAY). Dead.
- H0 (no short penalty): 9 short TAKE where H0 SKIP (B02 len5 D-16 -8>-12 T, B03 len6 D-16 -4>-12 T, B05 len5 D-18 -8>-14 T, B06 len5 D-17 -8>-13 T, B07 len5 D-15 -8>-11 T, B08 len5 D-13 -8>-9 T, B25 len4 D-18 -12>-14 T, B26 len6 D-18 -4>-14 T, B35 L9 len5 D-18). All TAKE (STAY). H0 dead for shorts (len<=6). H0 lives for adequate (>=7): 60/60 Ln7 + adequate shorts (B23 len7 SKIP, B24 len8 SKIP, B27 STAY, B28 SKIP). Cost-formula H0 holds at 1-2M (A01-A36 all HIT, flips Lf13 D13-15, Lf14 D16+, ties STAY).
- P8 (<=6): B26 TAKE kills (P8 -4>-6 T SKIP; meas STAY). B37 TAKE kills (P8 -4>-5 T SKIP; meas STAY). Both len6 D-17/-18 L5. P8 dead (as universal short P). P8 fits len<=5 (6/6: B02,B05,B06,B07,B08,B25).
- P>=10 (<=6): survives (68/69, miss B34 L9 only). Minimal P=10 (B26 tie -4>-4?F STAY). P=9 dead (B26 -4>-5 T SKIP). P=10,12,16 all 68/69. Upper unbounded (no L5 short SKIP observed 9/9 STAY; P12-vs-P16 needs D-21/-25 far 16M+/256M+ lottery/impossible).
- Threshold: B03 len6 TAKE kills thresh5 (H1_t5 SKIP; meas STAY). B23 len7 SKIP + B24 len8 SKIP confirm 7+ not short. Thresh6 (<=6 short). H1b (<=6) beats H1 (<=5) 67 vs 66 (B03).
- Direction: B27 TAKE (cur cheap d10 vs next expensive 1M, 0>20?F STAY) + B28 SKIP (cur expensive 1M vs next cheap d10, 0>-12 T SKIP). Direction holds (cheap wins). H0 direction lives.

## Short +8/cost (U6) rule (L5, refines +8→+10+)
- L5 short (len_next<=6): skip iff 4*Dlen > Dsb+4+P with P>=10 (minimal 10; 8 dead for len6; 12 fits; upper open). Thresh6 (B03 len6 short, B23 len7 not). 9/9 L5 shorts STAY (blocked) where H0 SKIP (B02,B03,B05-B08,B25,B26,B37). Surfacing proven (B30 len5 alone TAKE dist10 len5; B02/B07/B08 extras len5 taken at 1M L5; most-recent short-hash). Cost blocks, not finder miss.
- L9 short: split (B34 len5 D-16 SKIP vs B35 len5 D-18 TAKE). No single P fits (P<4 vs P>=6 contradiction). Still-open (narrowed: level-dependent P? Or sb0 (d5) vs sb1 (d10)? Or finder? Needs 4-cell L9 battery: len5 D-16/-18 x d5/d10 + len6 D-16/-18 L9).
- Big-gap (CR-190 held-out): H0 holds at 1-2M (A01-A36 36/36 HIT L9; A29/A30 L5 spots HIT). Flips Lf13 D13-15, Lf14 D16+. Ties STAY. sb steps at 1048569/2097145 (not bitlen 1048576/2097152). Finder-hit 100% (A-C1..3 TAKE, 0 lottery).

## Verdict: U6-CLOSED (L5 scope, P>=10 thresh6, uniqueness proof) + L9 residual open
- U6-CLOSED for L5 (primary, CR-190 E05): rule (H0 adequate + short <=6 P>=10) + uniqueness (H3/H4/H5/H6/H7/P8 dead, each >=2 cells; P>=10 sole survivor 68/69). Big-gap H0 closed at 1-2M (36/36). DIVERGENCE-RISK retired for L5 (port-guess: H0 + short P10+ thresh6; byte-exact decision token/dist/suffix verified per cell).
- Still-open (narrowed): L9 short (B34 SKIP vs B35 TAKE split, 1 miss). Alternatives: L9 P0 (H0) vs L9 P>=10 (B34 kills P>=10, B35 kills P0; no single P; need threshold? Or sb0 special? Or finder?). Next: 4-cell L9 short battery (exact deltas: len5/6 x D-16/-18 x L9, seeds+1, tail5, zeros-sea, same builder; predict L9-P? vs finder?).
- P upper (L5): P>=10 lower bound (10 minimal, 8 dead). Upper open (needs L5 short SKIP: len5 D-22 far33M lottery or len6 D-21 far16M lottery; unlikely feasible; accept P>=10 or P=12 nominal).

## Evidence lines (all values; pred=meas + bytes + transcript)
- Deck: PREDICTIONS.md sha87a207d... (CK0 02:48:44Z). Logs: logs/results.json (77 deck) + cells/B37.* (follow-up) + logs/cells.log (transcripts). Code: gapf4_probe.c/gen/parse/guess/run (own, tmp/gapf4/ only).
- Per-cell (id meas predH0skip enc in_n lz_sha12 new[MUST-dist len] mok H0hit): see logs/results.json (77 rows) + B37 (TAKE F SKIP 56 1048588 caad8d5e [(1048576,7)] mok1).
- A flips: A01 TAKE F, A02 TAKE F (kills H7), A03 SKIP T (kills H6), A04 SKIP T, A05 TAKE F (tie kills H3), A06 SKIP T, A07 SKIP T, A08 TAKE F (sb-step kills H4/H3), A09 TAKE F (bitlen kills H4), A10 TAKE F (tie), A11 TAKE F, A12 SKIP T, A13 TAKE F, A14 SKIP T, A15 TAKE F, A16 SKIP T, A17 TAKE F, A18 SKIP T, A19 TAKE F (tie), A20 SKIP T (D16 flip Lf14), A21 TAKE F, A22 SKIP T, A23 SKIP T, A24 TAKE F (2M sb-step kills H4), A25 SKIP T, A26 TAKE F (sb-step tie kills H3), A27 TAKE F (tie), A28 TAKE F, A29 SKIP T (L5 HIT), A30 TAKE F (L5 HIT), A31 TAKE F, A32 SKIP T, A33 TAKE F, A34 SKIP T, A35 TAKE F (tie), A36 SKIP T. All MOK1, walkT, huffF, single COMP.
- B shorts: B01 TAKE F (tie), B02 TAKE T→STAY (H1, kills H0), B03 TAKE T→STAY (thresh6 kills H1_t5), B04 TAKE F, B05 TAKE T→STAY (P8 kills H0; P4 dead), B06 TAKE T→STAY (P8), B07 TAKE T→STAY, B08 TAKE T→STAY, B09 TAKE F, B10 TAKE F (tie), B23 SKIP T (len7 not short), B24 SKIP T, B25 TAKE T→STAY (len4), B26 TAKE T→STAY (P8 dead, P>=10), B27 TAKE F (direction), B28 SKIP T (direction), B34 SKIP T (L9 H0, kills P>=10 L9), B35 TAKE T→STAY (L9 H1). B37 TAKE (P8 dead, P>=10).
- B Ln7: B11 SKIP T (kills H5), B12 TAKE F (tie kills H3/H4), B13 TAKE F, B14 SKIP T, B15 SKIP T (kills H6), B16 TAKE F, B17 SKIP T, B18 TAKE F (tie), B19 TAKE F (tie), B20 SKIP T, B21 TAKE F (tie), B22 SKIP T (kills H6), B31 SKIP T, B32 TAKE F, B33 SKIP T. All MOK1.
- Controls: A-C1..4 TAKE (finder HIT 1M/2M/1048569/200). B29 TAKE (far1M L5 HIT). B30 TAKE dist10 len5 (short surfaced alone, kills finder-miss). B36a/b TAKE. All MOK1.
- MOK: 78/78 (77 deck + B37). Walk 78/78 T. Huffman 0/78 (all RAW/REPEAT + suffix-only). INVALID 0/78.

## Unresolved list
- L9 short rule (B34 SKIP vs B35 TAKE): no single P fits L9 (P<4 vs P>=6). Narrowed: level-dependent (L5 P>=10 vs L9 ?), or sb0-vs-sb1 (d5 TAKE vs d10 SKIP?), or finder (B35 miss?). Next: 4-cell L9 battery (len5 D-16/-18 x d5/d10 L9 + len6 D-16/-18 L9; same builder, seeds+1; predict split pattern).
- P upper (L5 short): P>=10 lower (10 minimal). Upper open (P10/12/16 all 68/69). Next discriminator infeasible (far 16M+/33M+ lottery). Accept P>=10 (nominal 12) or P=10 minimal.
- +8 vs +10: brief port-guess +8 dead for len6 (B26/B37). Refined +10+ (thresh6). Len<=5 +8 fits (6/6) but +10+ fits (9/9). Prefer single P>=10 (simpler, fits all L5 shorts). Note divergence: prior +8 cells (CR-948-U6) must update 8→10+ (or 8 (<=5) +12 (6) two-tier; single P10+ simpler, evidence 68/69).
- No other open: big-gap closed (36/36), uniqueness closed (all rivals dead >=2 cells), MOK 100%, finder 100% (0 lottery).

## Files (tmp/gapf4/ only, no commits)
- PREDICTIONS.md (deck, CK0). R2_CHECKPOINT1.md (CK1). GAPF4.md (this). gapf4_probe.c + gapf4_probe (own dlopen). gapf4_gen.py/parse/guess/run (own). logs/results.json + logs/cells.log (77 deck transcripts). cells/B*.bin/.lz/.dec (77) + B37.* (follow-up). lldb dispatch (x5=0xE05, Apple TEXT, transcript above).

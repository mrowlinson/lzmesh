# GAPF4 PREDICTIONS DECK — committed BEFORE probes run
Frozen: 2026-09-17T00:00:00Z (disk-first, pred-before-meas)
Lane: gapf4-RELAUNCH P0 GAP-13-F4 U6-short +8/cost + cost-formula uniqueness
Style: terse fragments. Depth max. Every claim pred=meas + bytes + transcript.

## Wall + inputs (allow-list only)
- LZMESH KICKOFF offset1/limit500; 03 full (o1/l2000); 02 L1-1001 (o1/l500 + o501/l501); 10 o133/l166 ONCE (never again).
- Sibling OURS: FINDINGS.md windows only (CR-948-U6, CR-189/190/744-U context); GAPTABLE.md windows (GAP-13-F4 design).
- No search/grep/rg LZMESH docs. No other reads. Write tmp/gapf4/ only. No commits.
- Tools: own dlopen harness /usr/lib/libcompression.dylib + own block parser + lldb Apple TEXT only.

## Cost model under test (CR-189/190 + CR-790)
- sb(d)=floor_log2(d+7)-3. bitlen(d)=floor_log2(d)+1.
- H0 (CR-190 STRICT): skip(+1) iff 4*Dlen > Dsb+4, Dlen=len_next-len_cur, Dsb=sb_next-sb_cur. STRICT >.
- H1 (U6-short +8, len_next<=5): skip iff 4*Dlen > Dsb+4+8 if len_next<=5 else H0.
- H1b (+8 if len_next<=6): same with <=6.
- H3 (non-strict): skip iff 4*Dlen >= Dsb+4.
- H4 (bitlen): skip iff 4*Dlen > Dbitlen+4, Dbitlen=bitlen_next-bitlen_cur.
- H5 (+5): skip iff 4*Dlen > Dsb+5.
- H6 (3x): skip iff 3*Dlen > Dsb+4. H7 (5x): skip iff 5*Dlen > Dsb+4.
- Ln7 trick (CR-189 §2b): len_cur=7@near, len_next=Lf-1@far, Dlen=Lf-8. Far copy G[0]!=Q[0], G[1..]=Q[1..] so far misses at p, hits Lf-1 at p+1. Near copy Q[0..6] at p-dN. No backext (preceding bytes forced differ). T=7 adequacy: len6 falls through, len7 stops.
- Short traps (U6): len_cur=7@far-expensive, len_next=L@near-cheap (L=3..8), Dlen=L-7, Dsb=sb_near-sb_far (negative). Short-hash surfaces len<7 at p+1; long-hash T=7 filters. +8 penalizes short next if H1 true.
- Zero-sea layout (own design, single COMP block, RAW/REPEAT + suffix-only lanes, distc=1): sea zeros, insertions non-zero random (Q[6]=0 bridge iff gap>=7 to force d=1 rep0, else gap<7 lits). Tail 5 zeros (<7, no match). Far/near/query unique. First-byte lit. Terminator rep0 len2. Intended token = sole new_dist token. dist==dN => TAKE (stay, current), dist==dF => SKIP (defer, next). Len check: TAKE len7, SKIP len Lf-1 (Ln7) or L (short).
- MOK: dec==in_n AND memcmp==0. Every cell: walk ok + sum==n + term final + decode MOK.

## Cell naming + levels
- A**: big-gap Ln7, zeros-sea, L9 (0xE09) primary (finder reaches 1-2MB; L5 lottery per CR-107). A29-A30 L5 spots.
- B**: short + uniqueness, zeros-sea, L5 (0xE05) primary (finder reliable <=64K; short-hash path).
- Seeds: xorshift64* 0xC0FFEE + cell index. Q bytes 1..254 non-zero except bridge Q[6]=0. Guards unique.
- Total 72 cells: A01-A36 (big-gap + edges + strictness + bitlen), B01-B36 (short threshold/magnitude + uniqueness replicates + controls).

## Group A: held-out big-gap flips Dsb13+ to 1-2MB (CR-190 design)
Pred H0. Kill-map in Uniqueness section.
- A01 N200 sb4 F1048576 sb17 D13 Lf11 Dlen3: 12>17?F STAY dist200 len7.
- A02 N200 F1048576 D13 Lf12 Dlen4: 16>17?F STAY. Kills H7 (5x:20>17 T SKIP) if STAY.
- A03 N200 F1048576 D13 Lf13 Dlen5: 20>17?T SKIP dist1048576 len12. Kills H6 (3x:15>17 F STAY) if SKIP.
- A04 N200 F1048576 D13 Lf14 Dlen6: 24>17 T SKIP.
- A05 N200 F1048568 sb16 D12 Lf12 Dlen4: 16>16?F STAY (tie). Kills H3 (>=:16>=16 T SKIP) if STAY.
- A06 N200 F1048568 D12 Lf13 Dlen5: 20>16 T SKIP. Kills H6 (15>16 F) if SKIP.
- A07 N20 sb1 F1048568 sb16 D15 Lf13 Dlen5: 20>19 T SKIP.
- A08 N20 F1048569 sb17 D16 Lf13 Dlen5: 20>20?F STAY (tie). sb-step 1048568/69 discriminates (SKIP vs STAY). Kills H3 if STAY (20>=20 T). Bitlen same (20/20) so H4 predicts same? d20 bitlen5, F bitlen20 both, Dbitlen15 both: H4 20>19 T SKIP both. If A08 STAY, kills H4! KEY.
- A09 N20 F1048575 sb17 D16 Lf13 Dlen5: 20>20?F STAY. Bitlen20.
- A10 N20 F1048576 sb17 D16 Lf13 Dlen5: 20>20?F STAY. Bitlen21 (20 vs 21). H0 same STAY (sb same). H4: Dbitlen15 (1048575) SKIP vs 16 (1048576) STAY. If both STAY, kills H4! KEY bitlen-vs-sb.
- A11 N100 sb3 F1048576 sb17 D14 Lf12 Dlen4: 16>18?F STAY.
- A12 N100 F1048576 D14 Lf13 Dlen5: 20>18 T SKIP.
- A13 N200 F2097152 sb18 D14 Lf12 Dlen4: 16>18?F STAY.
- A14 N200 F2097152 D14 Lf13 Dlen5: 20>18 T SKIP.
- A15 N100 F2097152 sb18 D15 Lf12 Dlen4: 16>19?F STAY.
- A16 N100 F2097152 D15 Lf13 Dlen5: 20>19 T SKIP. Kills H6? 15>19 F STAY. If SKIP kills H6.
- A17 N40 sb2 F1048576 sb17 D15 Lf12 Dlen4: 16>19?F STAY.
- A18 N40 F1048576 D15 Lf13 Dlen5: 20>19 T SKIP.
- A19 N40 F2097152 sb18 D16 Lf13 Dlen5: 20>20?F STAY (tie). Kills H3 if STAY.
- A20 N40 F2097152 D16 Lf14 Dlen6: 24>20 T SKIP. D16 flip at Lf14 (Dplus6). CR-190 predict D16+ Dplus6.
- A21 N20 F2097152 sb18 D17 Lf13 Dlen5: 20>21?F STAY.
- A22 N20 F2097152 D17 Lf14 Dlen6: 24>21 T SKIP.
- A23 N40 F2097144 sb17 D15 Lf13 Dlen5: 20>19 T SKIP.
- A24 N40 F2097145 sb18 D16 Lf13 Dlen5: 20>20?F STAY. sb-step 2M discriminates. Kills H4? Bitlen same (21/21): H4 Dbitlen? d40 bitlen6? 40 floor5 bitlen6. F bitlen21 both. Dbitlen15 both. H4 20>19 T SKIP both. If A24 STAY kills H4! KEY.
- A25 N5000 sb9 F1048568 sb16 D7 Lf11 Dlen3: 12>11 T SKIP.
- A26 N5000 F1048569 sb17 D8 Lf11 Dlen3: 12>12?F STAY (tie). sb-step discriminates (SKIP vs STAY). Kills H3 if STAY.
- A27 N5000 sb9 F65536 sb13? d65536+7=65543 floor16 sb13 D4 Lf10 Dlen2: 8>8?F STAY (tie, D4). Kills H3? 8>=8 T SKIP. If STAY kills H3. Small-scale strictness.
- A28 N5000 F65535 sb13? 65542 floor16 sb13 D4 Lf10 Dlen2: 8>8?F STAY. Same.
- A29 L5 spot: N200 F1048576 D13 Lf13 Dlen5 L5: H0 SKIP if finder hits; MISS (finder lottery) => no far dist, TAKE near or lit? Pred SKIP-or-MISS (record; cost holds if hit).
- A30 L5 spot: N200 F1048576 D13 Lf12 Dlen4 L5: H0 STAY (also MISS=>STAY ambiguous; record).
- A31 N200 sb4 F70000 sb13? 70007 floor16 sb13 D9 Lf11 Dlen3: 12>13?F STAY. Lf12 Dlen4: 16>13 T SKIP? Actually A31 Lf11 STAY, A32 Lf12 SKIP.
- A32 N200 F70000 D9 Lf12 Dlen4: 16>13 T SKIP.
- A33 N200 F150000 sb14? 150007 floor17 sb14 D10 Lf11 Dlen3: 12>14?F STAY.
- A34 N200 F150000 D10 Lf12 Dlen4: 16>14 T SKIP.
- A35 N200 F600000 sb16? 600007 floor19 sb16 D12 Lf12 Dlen4: 16>16?F STAY (tie). Kills H3.
- A36 N200 F600000 D12 Lf13 Dlen5: 20>16 T SKIP.
Far-alone isolation controls (must TAKE far if finder hits; else cell family invalid, switch seed/L9):
- A-C1 far1048576 alone L9 (no near): pred TAKE far len13 (dist1048576). If MISS => lottery, flag.
- A-C2 far2097152 alone L9: pred TAKE.
- A-C3 far1048569 alone L9: pred TAKE.
- A-C4 near200 alone L9: pred TAKE near len7.

## Group B: short-match +8/cost traps (U6) + uniqueness replicates
- B01 cur7@1M sb17 next4@d10 sb1? d10+7=17 floor4 sb1 D-16 Dlen-3: H0 -12>-12?F STAY (tie). H3 -12>=-12 T SKIP. Kills H3 if STAY. H1 STAY. (len_next=4 short)
- B02 cur7@1M next5@d10 D-16 Dlen-2: H0 -8>-12 T SKIP. H1 (5 short +8): -8>-4?F STAY. KEY H0-vs-H1. Pred H0 SKIP? Deck pred: H0 SKIP, H1 STAY. Meas decides.
- B03 cur7@1M next6@d10 D-16 Dlen-1: H0 -4>-12 T SKIP. H1 (6 not short) SKIP. H1b (6 short): -4>-4?F STAY (tie). Discriminates threshold 5 vs 6. If SKIP => 6 not short. If STAY => 6 short (or tie strict).
- B04 cur7@1M next3@d10 D-16 Dlen-4: H0 -16>-12?F STAY. H1 STAY. Both STAY.
- B05 cur7@2M sb18 next5@d5 sb0? d5+7=12 floor3 sb0 D-18 Dlen-2: H0 -8>-14 T SKIP. P4: -8>-10 T SKIP. P8: -8>-6?F STAY. KEY magnitude P4-vs-P8. If STAY => P8. If SKIP => P<=4 or H0.
- B06 cur7@2M next5@d10 sb1 D-17 Dlen-2: H0 -8>-13 T SKIP. P4 SKIP (-8>-9 T). P8 STAY (-8>-5 F). KEY.
- B07 cur7@1M next5@d40 sb2? 47 floor5 sb2 D-15? 2-17=-15 Dlen-2: H0 -8>-11 T SKIP. P4 STAY (-8>-7 F). P8 STAY. Discriminates H0-vs-P (any P>=4). If STAY => P>=4. If SKIP => H0 (P0).
- B08 cur7@1M next5@d200 sb4 D-13? 4-17=-13 Dlen-2: H0 -8>-9 T SKIP. P4: -8>-5?F STAY. P8 STAY. Discriminates H0-vs-P.
- B09 cur7@5000 sb9? 5007 floor12? 4096..8191 floor12 sb9 next5@d10 sb1 D-8 Dlen-2: H0 -8>-4?F STAY. H1 STAY. Both STAY (control, no flip).
- B10 cur7@5000 next6@d10 D-8 Dlen-1: H0 -4>-4?F STAY (tie). H3 SKIP. Kills H3 if STAY.
- B11 uniqueness: N1000 sb6 F8184 sb9 D3 Lf10 Dlen2: H0 8>7 T SKIP. H5 (+5): 8>8?F STAY. Kills H5 if SKIP. Replicates CR-189.
- B12 N1000 F8185 sb10 D4 Lf10 Dlen2: H0 8>8?F STAY (tie). H3 SKIP. Kills H3 if STAY. H4 (bitlen same 13/13): Dbitlen3 both: 8>7 T SKIP both. If B12 STAY kills H4! KEY (CR-189 edge).
- B13 N1000 F8184 D3 Lf9 Dlen1: H0 4>7?F STAY. H7 (5x):5>7?F STAY. Control.
- B14 N1000 F5000 sb9? 5007 floor12 sb9 D3? 9-6=3 Lf10 Dlen2: H0 8>7 T SKIP. Kills H5 if SKIP.
- B15 N100 sb3 F5000 sb9 D6 Lf11 Dlen3: H0 12>10 T SKIP. H6:9>10?F STAY. Kills H6 if SKIP.
- B16 N100 F5000 D6 Lf10 Dlen2: H0 8>10?F STAY. Control.
- B17 N5000 sb9 F60000 sb12? 60007 floor15? 32768..65535 floor15 sb12 D3 Lf10 Dlen2: H0 8>7 T SKIP. Kills H5.
- B18 N5000 F70000 sb13 D4 Lf10 Dlen2: H0 8>8?F STAY (tie). Kills H3.
- B19 N20 sb1 F5000 sb9 D8 Lf11 Dlen3: H0 12>12?F STAY (tie, CR-190 strictness). Kills H3 if STAY.
- B20 N20 F5000 D8 Lf12 Dlen4: H0 16>12 T SKIP.
- B21 N20 sb1 F70000 sb13 D12 Lf12 Dlen4: H0 16>16?F STAY (tie). Kills H3. Kills 3x? 12>16?F STAY (same).
- B22 N20 F70000 D12 Lf13 Dlen5: H0 20>16 T SKIP. Kills H6 (15>16 F) if SKIP.
- B23 short-threshold: cur7@1M next7@d10 D-16 Dlen0: H0 0>-12 T SKIP. H1 (7 not short) SKIP. Both SKIP (control, adequate next).
- B24 short-threshold: cur7@1M next8@d10 D-16 Dlen1: H0 4>-12 T SKIP. Control.
- B25 magnitude: cur7@2M next4@d5 D-18 Dlen-3: H0 -12>-14 T SKIP. P8: -12>-6?F STAY. KEY (len4 short). If STAY => P8 (or threshold includes 4). If SKIP => H0.
- B26 magnitude: cur7@2M next6@d5 D-18 Dlen-1: H0 -4>-14 T SKIP. P8 (if 6 short): -4>-6 T SKIP (still SKIP). Both SKIP (control).
- B27 cost-direction: cur7@d10 sb1 next7@1M sb17 D+16 Dlen0: H0 0>20?F STAY (expensive next loses). If SKIP observed => direction flipped (kill H0 direction). Control.
- B28 cost-direction: cur7@1M sb17 next7@d10 sb1 D-16 Dlen0: H0 0>-12 T SKIP (cheap next wins). If STAY => direction flipped or +8 blocks? len_next=7 not short, so +8 N/A. If STAY => H0 direction wrong. KEY.
- B29 isolation: far1M alone L5 (no near): pred TAKE far len7.
- B30 isolation: near10 alone L5: pred TAKE near len5? Len5 fresh? Fresh L5 requires D<1M? d10<1M, len5 taken? Per tiers L5<1M. Pred TAKE len5 (dist10). If MISS (lit) => short not surfaced alone (finder), flag.
- B31 Ln7 small: N40 sb2 F5000 sb9 D7 Lf11 Dlen3: H0 12>11 T SKIP.
- B32 N40 F5000 D7 Lf10 Dlen2: H0 8>11?F STAY.
- B33 N40 F6000 sb9? 6007 floor12 sb9 D7 Lf11: SKIP (same).
- B34 short+8 edge: cur7@1M next5@d10 D-16 Dlen-2 L9 (same as B02 but L9): pred same as B02 (level-independence). If L9 SKIP but L5 STAY => level-dependent +8? Record.
- B35 short+8 edge: cur7@2M next5@d5 D-18 L9 (same B05 L9): pred same.
- B36+ controls: far5000 alone, near1000 alone (pred TAKE).

## Decision rules (take/skip from Apple bytes)
- Parse own: container walk (00->5+u32, 01->u16@7+10, FF end), footer (flags/modes/counts), byte_region (RAW count / REPEAT 1 iff count>0), bitstream suffix-only (ib/index/lanes, sb bits, (v>>3) writer per CR-158/159? Reader d=(8<<sb)+low3+8*suf-7; writer width sb+1 advance sb per CR-159; MUST NOT assume pad-zero, use flip-tested k per CR-097/098? For suffix-only lanes, payload=(v>>3) truncated, single-1 terminator per CR-098. Implement both reader + writer models, verify replay).
- Intended token = sole new_dist token with dist in {dN,dF}. If dist==dN AND len==7 => TAKE (STAY, pred STAY). If dist==dF AND len==Lf-1 (Ln7) or L (short) => SKIP. Else INVALID (finder miss / p covered / extra new). Record INVALID, do not score cost (separate miss census).
- Dist sym: sym=(sb<<3)|low3, v=d+7, sb=floor_log2(v)-3, low3=v&7, suf=(v>>3)&((1<<sb)-1) (sb>0). Suffix bits LSB-first lane i%8, separate pass after symbols (S3.6.b). Verify d_recon==d.
- Token: S3.9 (lit_short/new_dist/rep/len_short, len_limit 31/7, escape additive S3.10, 255->u32). Verify replay total==ds (or ds+2 terminator truncated per CR-078/C17 clamp).
- MOK every cell: decode via own harness (dlopen Apple, NULL scratch + explicit scratch spot), declen==inlen AND memcmp==0. Walk ok + sum==n + term final + trail0. Scratch dec65536 enc per-level (E05 1388428, E09 8728460, E01 1372044, E00 323468) spot-check.
- lldb Apple TEXT only: dispatch 0xE05->msh (x5 0xE05->0x5), 0xE09->?; copy-loop addrs (optional, TEXT disasm site-confirm only, no decompile in repo, tmp/gapf4/ only, delete track end? Keep logs per brief Save GAPF4.md+logs under tmp/gapf4/).

## Uniqueness kill-map (rival -> killing cells)
- H3 non-strict (>=): killed by any tie STAY (A05, A08, A19, A26, A27, A35, B01, B10, B12, B18, B19, B21). If any tie SKIP => H0 dead, H3 lives.
- H4 bitlen: killed by sb-vs-bitlen edges with same bitlen diff sb (A08 STAY kills: H4 SKIP) + same sb diff bitlen (A09/A10 both STAY kills: H4 SKIP/STAY split) + A24 STAY kills + B12 STAY kills. If H4 pattern (bitlen steps at 8192/1048576/2097152) observed => H0 dead.
- H5 +5: killed by D3 Dlen2 SKIP (B11, B14, B17) + D13 Dlen5? D13 threshold17 vs 18: 20>17 T vs 20>18 T same. Need D3 (8>7 T vs 8>8 F). If B11 STAY => H5 lives, H0 dead.
- H6 3x: killed by D13 Dlen5 SKIP (A03), D12 Dlen5 SKIP (A06), D6 Dlen3 SKIP (B15), D12 Dlen5 SKIP (B22). If STAY => H6 lives.
- H7 5x: killed by D13 Dlen4 STAY (A02). If SKIP => H7 lives.
- H1 +8 (len<=5): lives iff B02 STAY (H0 SKIP) AND B07/B08 STAY (H0 SKIP) AND B05/B06 STAY (P8) while B03 SKIP (6 not short) AND B23/B24 SKIP (7/8 not short). Killed (H0, no +8) iff B02 SKIP AND B05 SKIP AND B07 SKIP (all H0 SKIP). Magnitude P4-vs-P8: B05/B06 STAY => P8; SKIP => P<=4. Threshold 5-vs-6: B03 SKIP => 5-only; STAY => <=6 (tie? -4>-4 F STAY also H1b tie).
- Direction: killed by B27 SKIP (expensive next wins) or B28 STAY (cheap next loses). If direction flipped => H0 dead.

## Verdict criteria
- U6-CLOSED iff: (1) all valid A cells (finder-hit) match H0 (big-gap flips at Lf13 for D13-15, Lf14 for D16+, ties STAY); (2) short cells decide H1 vs H0 with threshold+magnitude pinned (STAY pattern matches P8 or SKIP pattern matches P0, no split); (3) rivals H3/H4/H5/H6/H7 each killed by >=2 cells (no rival survives); (4) MOK 100% valid cells + walk ok; (5) port-guess rule transcribed with evidence lines (pred=meas + bytes + transcript per cell). Then rule + uniqueness proof.
- Still-open iff: any split (e.g., B02 SKIP but B05 STAY => magnitude inconsistent; or A08 SKIP => sb fails at 1M; or finder miss rate >50% big-gap => trigger OPEN). Narrow alternatives: list surviving rivals + boundary cells + next discriminators (exact P/S/Lf/d/Tail/seed deltas).

## Own predictor (scratch, port-guess validation)
- Implement guess_cost.py: H0 + H1(P8, thresh5) + rivals. Input per cell (len_cur,len_next,sb_cur,sb_next,bitlen). Output pred_take/skip per hypothesis. Compare vs Apple (dist observed). Score per hypothesis: hits/misses/INVALID. Byte-exact: also compare enc bytes? Take/skip determines dist/token/len/suffix bytes; verify predicted token/dist/suffix bytes appear in Apple output (byte-exact for decision token). Record per-cell pred=meas + token/dist hex + enc sha/fnv + transcript log.
- No impl reads. No prior tmp/lvldiv etc. All code own, tmp/gapf4/ only.

## Checkpoint plan
- CK0 deck (this file) + sha + mtime BEFORE probes. CK1 harness+parser built + smoke (empty/A/AB/S3.13 27B). CK2 A cells run + parse + MOK. CK3 B cells run + parse + MOK. CK4 predictor score + uniqueness + lldb dispatch. CK5 GAPF4.md + logs. No writes outside tmp/gapf4/.

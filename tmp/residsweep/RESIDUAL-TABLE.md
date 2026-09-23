# RESIDUAL TABLE — prioritized close list (residsweep CR-991..CR-1247)

Format: R-id | sev | src items | probe design (exact) | close criterion.
Cost: S <=20 cells black-box; M <=100 cells or 1 lldb session; L >100 cells or multi-leg.

## P0 — writer + byte-identity risks

- R-001 | MAJOR/process | GAP-01 (CR-1037/1038) + GAPF4-P8 | WRITER (no probe): renumber 2nd/3rd-use IDs CR-347..363/376..383/411..417/463..464/485..489 into fresh block CR-991+ FINDINGS order + footnotes + retag AMB-1 (CR-417->CHAIN) + AMB-3 (CR-496->CR-488iii) + update CR-948-U6 8->10+ + re-audit zero collisions/gaps. coordinator-owned. | zero-dup audit + AMB refs resolve.
- R-002 | MAJOR | finder-mechanism cluster: G07B9-F5/U1 + ENCPERF2-U1 + GAPF5-U3/U7 + GAPF3-1/2/3/4/5/7 + GAPF1-U6 | BATTERY (all black-box + tokdump): (a) shift-map: same R shifted 1..32, delays vs stride (CR-1222 design); (b) insert-visibility: take-then-query same needle timing; (c) L-sweep L6/16/32/64 at s128 (d, nq each); (d) alphabet gradient A4/8/16/32/64/128/256 (d each) + E00/E01 matrix; (e) early-miss-zone map pos x D grid single-query + fillers; (f) 16q vector period + spacing-varied 8q rhythm; (g) 4B-path load curve takes vs table-load; (h) T2-lottery hash/table/chain/evict battery per CR-1049 (same-hash first-hit trials). L. | skip/insert/hash rules predict F5 delays + lottery/suppression/inversion/gating cells byte-exact.
- R-003 | MAJOR | U-F4-L9 (CR-1082, B34 SKIP vs B35 TAKE) | 4-cell L9 battery, gapf4 builder seeds+1 tail5 zeros-sea: len5 x D-16/-18 x d5/d10 L9 (same builder). predict split pattern pre-run. S. | single L9-short rule fits B34+B35+4 (level-P or sb/d-gate).

## P1 — H1 shared-harness block (one build unblocks 6 lanes)

- R-010 | MINOR | GAPH1-U-G1-dist0 | H1 forge: count0-HUFF with dist0 (dist-HUFFMAN, dc0) + lit0/tok0 variants; expect REJECT per D1/D2 rule (CR-1091). S. | general count0-HUFF rule (which counts) pinned.
- R-011 | MINOR | GAP08 D01..D05 sb0-HUFFMAN + E04 unaligned-sb3 | H1 forge: Kraft 2-sym-min headers + round-robin bit-write; D01..D05 sb0-HUFFMAN pred ACCEPT; E04 HUFFMAN lit/tok + RAW dist sb3 suffix lane0 nonzero bitpos pred ACCEPT. S. | 6/6 verdicts close suffix-lane HUFFMAN interaction.
- R-012 | MINOR | GAP06-U6 | H1 forge: valid-header dist-HUFFMAN (R4-04 invalid-only precedent) + HUFFMAN-lit ceiling R~62880 (REPEAT-lit template R with HUFFMAN lit). M. | dist-HUFFMAN verdict + lit-ceiling shape (scratch vs C6).
- R-013 | MINOR | U-X3-forge | H1 forge: C13-proper dist-forge (d at/over bytes boundary, HUFFMAN mode) + CopyFirst16-boundary cell (16B copy edge per CR-1084 R4C3). S. | C13 HUFFMAN-leg + boundary behavior pinned.
- R-014 | MINOR | GAP12-M4 1+16 speculative | H1 ladder: C6-valid forges with match-dist 0 (tok 0x20) vs valid, dst-fill CC census 1B..32B overrun + cap-clamp variants (A1-41 red0 control). M. | confirm 16B-before-check + cap-clamped-not-ds-clamped.

## P1 — order / PC / ceiling block

- R-015 | MINOR | GAPH1-O1..O4 + PC census | lldb PC battery host27: break C13/C14/C15/C16 sites (GAPH34 +176..+312 cluster + E1-model sites CR-1096), run W6-71/72/73/74/75/76/77/78 forges, record first-hit PC per cell. M. | total order C13/C14/C15/C16 pinned (logical C16-first check).
- R-016 | MINOR | SGH-09 C3 | lldb reg-trace bounded stop: break 9 candidates (+176 b.hs/+208 b.lo/+220 b.lt/+236 b.hi/+272 b.ne/+284 b.hi/+296 b.lo/+304 b.hi/+312 b.ls), attribute ds-reg (w11 per V3-19 ldur [x26,#1]?), max 2 sessions then stop-as-OPEN. M. | C3 site attributed or bounded-OPEN.
- R-017 | MINOR | CMP-08 tc-8 mechanism | lldb counter trace: T10/T100/T1000 S-11 hit census + first-8 path trace (where do first 8 go?). M. | tc-8 formula mechanized or recorded-structural.
- R-018 | MINOR | GAPH1-L7 + GAPH1-IB | forges: F-lane7 pattern-prefix cell (B-bytes distinct so suffix-from-index bit provable) + ib1/L0=2 truncation cell. S. | E-decode overread byte-proof + truncation verdict.

## P1 — lazy / tie cluster (GAP-13 F1/F2/F5)

- R-020 | MINOR | GAPF1-U1 step5 floor<-1 | M0-tail-shadow-free cells: TRUE-rep0@+1 with rival d<=-2 (recency-controlled per ORDER rule CR-1112). S. | floor value or no-floor.
- R-021 | MINOR | GAPF1-U2 R-vs-H-diff-dist | +1 duels R-vs-H at different dists (recency-fixed): which codes (REP vs NEW) + winner rule. S. | candidacy/code rule extended.
- R-022 | MINOR | GAPF1-U3 3B+rival | L0 len-3 + short rival cells (no-rival all-REP baseline M03/s5d/s5b). S. | rival effect on len-3.
- R-023 | MINOR | GAPF1-U7 067 redo | text-carrier tie cells with HUFFMAN-neutral construction (067 VOID-HUFFMAN redo). S. | tie-break on text carrier.
- R-024 | MINOR | GAPF1-U8 slotxlength + G07B5-E1 | E01 slot x length matrix (slot0..3 x len 2..10) + U3/U2 uniform E01-vs-E05 pairs (litless-block census). M. | slot-length rule + E01-beats mechanism.
- R-025 | MINOR | GAPF1-U10 uncovered-term | trailing-literal coverage sweep (covered vs uncovered term, tokdump verify). S. | p-len2 term rule.
- R-026 | MINOR | 39-OFFBYONE-1 | L=36..42 grid (gap07b5 trap construction p-len=L p+1-len60) + tokdump which-taken + cost-fit vs GAPF1 item-2 (L35..39 LAZY+1 / L40..45 TAKE). M. | reconcile trap 38->39 flip with >39 rule (confound or correction).
- R-027 | MINOR | U-X3-L9bis | isolated L9 bisection zero-background carrier (single short-match probe, L9-vs-L5 take-step). S. | L9 take-step isolated or no-effect.
- R-028 | MAJOR-cluster | GAPF1-U6 L9 mech -> F3 | merge R-002 battery (h).
- R-030 | MINOR | GAPF2-U1 rep-shape L>=13 | tokdump GAPF2 r0.5/L13-14/RAND cells (B2 READY): cascade vs merged-lengthen. S. | mechanism classified.
- R-031 | MINOR | GAPF2-U2 E01 ddist=2 | tokdump P5-E01DD cells (450/439): downstream-flip token-level. S. | confirm + rule.
- R-032 | MINOR | GAPF2-U3 E01 gain+194 | E01 r0.0-L07 footer+tokdump + mode census (HUFFMAN-mode matrix CR-1106). S. | mode-flip proven or dead.
- R-033 | MINOR | GAPF2-U4 seed-flip | N>=20 census take-probability (r0,L3) fixed geometry. S. | probability + boundary.
- R-034 | MINOR | GAPF2-U5 D>4096 | N>=32K multi-block carrier D-ladder 4K..64K (walk per-block takes). M. | dist effect beyond 4096.
- R-035 | MINOR/owner | GAPF2-U6 S3.9c direct | OWNER-LANE (G1.MINMATCH9 forbidden to clean-room): re-run G1.MINMATCH9 construction with footer-delta reads. S owner. | gain-cutoff reconciliation proven.
- R-036 | MINOR | GAPF3-6 Q-run L258 | tokdump GAPF3 Q-run cells + recount to F1 (B2 READY). S. | counts reconciled.
- R-037 | MINOR | GAPF3-10 per8/per64 | tokdump identify single token (t1/d1 match-1592?) + F1/S5.3.a wording. S. | token identified.
- R-038 | MINOR | GAPF3-11 ds1-fuzz | 1B bisection inputs 16827..16835 + budget-spend audit (footer sums). S. | token-granular stop rule.
- R-039 | MINOR | GAPF3-12 L7>L9 | +1/+2-content-controlled pairs (F1-trap-matrix input per CR-1111..1116 builders). M. | preemption rule or cell verdicts.
- R-040 | MINOR | GAPF3-9 E00-scratch words | table-geometry bridge (GAP-05): +0x30/+0xC0 patterned-vs-magic census across corpora + lldb write-site attribution. M. | semantics or INFERRED-weak record.
- R-041 | MINOR | GAPF5-U5 floor 22..39 | Apple-observable floor ladder L22..39 (dumpable carriers, tokdump). S. | floor in 22..39 or gap.
- R-042 | MINOR | GAPF5-U6 S3.9c scope | L9 isolated-gain ladder (GAPF2-style pairs at E09) + E05 control. M. | scope 9-claim to isolated-gain/L9-only or correct.
- R-043 | MINOR | GAPF5-U8 E01-tie leg | E01 tie scan (scan508 inputs at E01) + tokdump (B2 READY, HUFFMAN ok). M. | E01 tie existence/break rule.
- R-044 | MINOR | GAPF5-U9 loose-non-best | construct non-best-rep-tie cells (model-guided V1-nm3 shapes) + tokdump. M. | observability verdict.

## P1 — budget / split cluster (tokdump-READY cells first)

- R-050 | MINOR | T2GE-U-G2 S20 re-foot | t0-cell family + tokdump: final-Flush re-emit trace (foot before/after). S. | re-foot rule.
- R-051 | MINOR | T2GE-U-G3 jitter 224..226 | absorb-case replicates + tokdump lit census. S. | jitter source (re-parse?) or noise record.
- R-052 | MINOR | T2GE-U-G4 B2-cut -2 | B2-cut cells + first-token-spend trace (footer + tokdump t0). S. | -2 attributed.
- R-053 | MINOR | per-token weights (T2SRCE-U1/W + T2GE-U-G5 + SPEND-TRUE-1 + G07B8-ES) | tokdump spend-sum battery: per-token lenbytes-vs-count spend sum vs px=tok+len+lit+5dist across U3/U8/S256/TEXT (gap07b5 W2/W4 carriers). M. | exact weights from spend identity (CR-1019 rule).
- R-054 | MINOR | T2GE-U-G6 T3-cut-live | T3-boundary cells (3-block carriers) + lldb loop-back/shared-exit hits (T2GE L1'/L2' method). M. | T3 cut live values.
- R-055 | MINOR | T2GE-U-G8 + T2SRCE-U7 emit-gate -1 | refusal-trigger hunt: (len+lit+tok+5dist)>>4>3904 carriers (dense short-match low-alpha per CR-1024) + lldb Flush-gate break. M. | live -1 trigger or unreachable record.
- R-056 | MINOR | T2SRCE-U6 L0/L1 loop-back | lldb live: L0 add-only path + L1 back-edge hits on T2GE L1'/L2' cells at E00/E01. M. | loop-back live table complete.
- R-057 | MINOR | G07B1-U1/U5 parity/len ceiling | mixed-parity carriers (room1+5B -> 16388 theory): non-uniform step cells near len-cap + MOK census. M. | len>=16386 verdict + ceiling.
- R-058 | MINOR | G05SE-U3 gate | discriminator (CR-1128): craft non-L00 distc=0-with-lanes (multi-block recents-reuse or L01 small-random hunt), check hi + bitC. M. | L00-path vs distc=0 resolved.
- R-059 | MINOR | U-TRAIL-1 | trail-50..80 on U3/S256 multi-block prefix (W1 redo on spent carrier). M. | flip threshold or no-flip.
- R-060 | MINOR | U3-PUZZLE-1 avg7.41<9 | tokdump W2 U3 cells: len-hist + fresh/rep split + lldb-finder spot. M. | puzzle resolved (len def or finder).
- R-061 | MINOR | T-FORMULA-FIT + G07B7-U4 | B9-followup: apply F1+F3+F4+F6 fixes (CR-1222), refit T1=B0/spend-per-byte on U8/U4/U3/U2/S256 census. L. | predictor residuals + fit table.
- R-062 | MINOR | U256-SLICES-1 | dst-ladder + mixed-COMP+RAW carriers (U256 with compressible head slices). M. | slice visibility or step4-collapse law.
- R-063 | MINOR | TEXT-CUTS-1 | noisy-text fragments + variation ladder to first TEXT split. M. | cut threshold.
- R-064 | MINOR | C9SBE-TEXT-1 (+ OVERSE-U2) | 39/40 x 16383/16384 grid on TEXT/U3-budget-spent carrier (W8 redo off-RUN). M. | C9SBE dynamic visible + rem<=39 branch.
- R-065 | MINOR | G07B34-U2 E00-P8 n* | bisect n in (64,128] E00 P8 (COMP/RAW + modes). S. | exact n*.
- R-066 | MINOR | G07B34-U3 ovh curve | P-dense 4K..9K x seed3, ovh(P)=enc-P fit. M. | non-monotone explained (P5000 dip).
- R-067 | MINOR | G07B34-U4 P7000-well | B9-lane: port 6B/4B/3B + insert-at-visited + skip-parity, predict match-start vs prefix 0..20 (F2 regimes). M. | well+step mechanized.
- R-068 | MINOR | G07B34-U6 AB-pair | 'AB'x n thresh E00 vs E05 (1 cell pair + narrow bisect). S. | coincidence or shared C6 cause.
- R-069 | MINOR | G07B6-U1 SB-max | TEXT bisection 32769+ (SB+1 absorbed precedent R06). S. | SB-max edge.
- R-070 | MINOR | G07B6-U2 Bcap+d | 62448+d census TEXT (d 1..64). S. | Bcap edge.
- R-071 | MINOR | G07B6-U3 margin-exact | comp-vs-raw head-sweep 0..2K (Q18-raw vs Q19-comp margin281B neighborhood). M. | exact trigger.
- R-072 | MINOR | G07B6-U8 run-tail | tail-2..60 sweep SB-run carriers. S. | tail threshold.
- R-073 | MINOR | G07B7-U1 step4 trigger | dst-ladder forensics on isl41/42 pair (enc18047 vs 18043): multi<=n+1 vs <=single-R-5 vs split-dependent. M. | trigger law.
- R-074 | MINOR | G07B7-U2 S>=5 | tokdump L38/S5-boundary cells (B2 READY): keep-floor mechanism. S. | S>=5 mechanized.
- R-075 | MINOR | G07B7-U3 L-matrix | L-threshold matrix across carriers (L-bisect per carrier family A/C/D). M. | matrix or carrier-law.
- R-077 | MINOR | G07B7-U5 S2-+-1 | +-1 variants of S2-1/S2-5 R+C+R canonicals. S. | stability verdict.
- R-078 | MINOR | G07B8-U2 + P10/P11 | E00-flip gen sweep (flip=121 s1-only): other gens flip-points + 106/186 recheck. M. | gen-law or s1-only record.
- R-079 | MINOR | G07B8-U4 + OVERSE-U5b | lldb inner-loop scope: S5.5-test4/S5.3-step4 site hunt from msh_encode_buffer+45952 path (CR-1195 item15). M. | site attributed.
- R-080 | MINOR | G07B8-U6 | multi-block-tail leg 67/109/158 + other gens/levels. M. | window-END rule or leg record.
- R-081 | MINOR | G07B8-U7 | tot65186 other-gens/levels + test4-edge bisect 11..50. M. | anomaly or edge pinned.

## P1 — edges (levels / distance / L1 / E01GE / misc)

- R-082 | MINOR | OVERSE-U1 lc257/258 | lc-ladder carriers hitting R 200..400 (rem sweep; R all-9-or->=3615 precedent). M. | boundary observed or gap-law.
- R-084 | MINOR | OVERSE-N1 b2/b3 equal-len | narrow second/third-block equal-len hunt (overshoot carriers). S. | verdict.
- R-085 | MINOR | OVERSE-N2 alph cutoff | alph 64..256 sweep (COMP/RAW flip between B10-COMP/B13-RAW). M. | cutoff value.
- R-086 | MINOR | OVERSE-N3 tail max-RAW | ds ladder 9..3615 tail-RAW sweep (D01-b1 COMP precedent). M. | max ds still RAW.
- R-087 | MINOR | OVERSE-N4 B08 -26 | tokdump B08 b1 (B2 READY): token census vs L0 +6 baseline. S. | parser reason or record.
- R-088 | MINOR | OVERSE-N5 L5-A64 | alph48/80 sweep (B11 L1=L0 vs B12 L5-DEV precedent). S. | sensitivity threshold.
- R-089 | MINOR | LVLDIVE-U9 collapse condition | chunk16/D>=64 matrix (SEARCH2 repin): exact collapse boundary. M. | condition pinned.
- R-090 | MINOR | ENCPERF2-U2 p+1 miss | p+1-miss anatomy cells (forensics pairs + tokdump). M. | miss classes.
- R-091 | MINOR | ENCPERF2-U3 far-retention | d-ladder retention curve (a64-64K blk1 +0 counts-shift precedent; K3 d=32971). M. | 2^18 vs 2^21 eviction curves.
- R-092 | MINOR | ENCPERF2-U4 count-rule | K2 >=3-of-{1,5,9,13} generality sweep (other fea
...[truncated 4159 chars]

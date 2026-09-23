### Residsweep evidence (RESIDE)
CR-1269 [METHOD] sweep CR-991..CR-1247 = 257 CRs (FINDINGS L2822..L5028, Wallaudit tail incl; writer mid-run CR-1241..1247 captured).
- method: read_file windows only, no search; wall KICKOFF + 03-full + 10-o133/l166-once; 02 lines 1-1001 only.
- sources: tmp/residsweep/RESIDSWEEP.md (368 lines, full extraction + triage) + RESIDUAL-TABLE.md R-001..R-092 exact rows.
- caveat: RESIDUAL-TABLE tail line tool-unreadable (single 4KB+ line, read truncation); R-093+ rows reconstructed from RESIDSWEEP src-mapping, flagged [RC].
- Part A verdict: method record, no clause.
CR-1270 [MEASURED counts] 273 triage rows; carried SO+NP+T = 142 (~140).
- by disposition: CD-full 58 / CD-partial 14 / SO 55 / NP 86 / RO 59 / TERMINAL-OPEN 1.
- MAJOR rows 14: GAP-01, GAPF4-L9, GAPF3-1/2/3/4/5/7, GAPF1-U6, G07B9-F5/U1, GAPF5-U3/U7, ENCPERF2-U1; rest MINOR/RO.
- maps to 109 R-ids (P0 R-001..003; P1 R-010..123 w/ gaps; P2 R-130) + T-001; merges: R-002 finder cluster, R-028 into R-002, R-053 spend-identity, R-078 gen-law.
- Part A verdict: counts record, no clause.
CR-1271 [INFERRED verdict] 0 spec BLOCKER re-confirmed; CR-1039 no-BLOCKER holds (D3 pass criterion met upstream).
- closed-downstream 72 (58 full + 14 partial): LVLPE/LVLDIVE chooser+cost (1112/1077), T1-cut (1069), OVERSE fringe (1195), E01GE bodies (1111..1116), GAP-06/07/08/09/10/12 batteries, HUFFMAN H1/H2+H3/H4 (1089..1094, 1150..1155), R1-R5 conformance (1095..1101), API/ABI (1205..1212), tokdump READY (1157), ties lowest-wins + SP1-refuted (1228/1105).
- still-open 55 + needs-probe 86 -> close list CR-1272..1274; record-only 59 (statics, tooling, superseded, VOID, method notes).
- P0: R-001 writer (GAP-01 citation integrity) + R-002 finder-mechanism cluster (B9-MODEL blocker, not spec) + R-003 L9-short rule (B34/B35 4-cell).
- Part A verdict: no-BLOCKER verdict CONFIRMED; no clause change.
CR-1272 [CLOSE LIST P0 + H1 + order] exact rows R-001..R-018.
- R-001 MAJOR/process WRITER: renumber 2nd/3rd-use IDs CR-347..363/376..383/411..417/463..464/485..489 into fresh CR-991+ block + footnotes + retag AMB-1 (417->CHAIN) + AMB-3 (496->488iii) + CR-948-U6 8->10+ + zero-collision re-audit. Close: zero-dup + AMB resolve. Coordinator-owned; no renumber in tail.
- R-002 MAJOR finder-battery (L): shift-map 1..32, insert-visibility, L-sweep 6/16/32/64@s128, alphabet gradient A4..256 + E00/E01, early-miss pos x D grid, 16q period + 8q rhythm, 4B load curve, T2-lottery battery. Close: skip/insert/hash rules predict F5 delays + lottery/suppression/inversion/gating byte-exact.
- R-003 MAJOR 4-cell L9 (S): len5 x D-16/-18 x d5/d10 L9 gapf4 builder, predict split pre-run. Close: single L9-short rule fits B34+B35+4.
- R-010 count0-HUFF dist0 forge + lit0/tok0 variants (S). Close: general count0-HUFF rule pinned.
- R-011 D01..D05 sb0-HUFFMAN + E04 unaligned-sb3 (S). Close: 6/6 verdicts.
- R-012 dist-HUFFMAN valid-header + HUFFMAN-lit ceiling R~62880 (M). Close: verdict + ceiling shape.
- R-013 C13-proper dist-forge + CopyFirst16-boundary (S). Close: HUFFMAN leg + boundary pinned.
- R-014 1+16 speculative ladder 1B..32B + cap-clamp variants (M). Close: 16B-before-check + cap-clamped-not-ds.
- R-015 lldb PC order C13/C14/C15/C16 on W6-71..78 (M). Close: total order pinned.
- R-016 SGH-09 C3 reg-trace 9 candidates, max 2 sessions (M). Close: attributed or bounded-OPEN.
- R-017 CMP-08 tc-8 T10/T100/T1000 census + first-8 trace (M). Close: mechanized or structural-record.
- R-018 F-lane7 pattern-prefix cell + ib1/L0=2 truncation (S). Close: overread byte-proof + verdict.
- Part A verdict: close list recorded; clauses open until probes run.
CR-1273 [CLOSE LIST lazy/tie + budget] exact rows R-020..R-081.
- R-020 step5 floor<-1 M0-shadow-free TRUE-rep0@+1 (S). R-021 +1 duels R-vs-H recency-fixed (S). R-022 L0 len-3 + short rival (S). R-023 067 text-carrier HUFFMAN-neutral redo (S).
- R-024 E01 slot x len matrix + U3/U2 uniform E01-vs-E05 pairs (M). R-025 trailing-literal covered/uncovered + tokdump (S). R-026 L=36..42 trap grid + tokdump + cost-fit (M). R-027 isolated L9 bisection zero-background (S). R-028 merge R-002(h).
- R-030 tokdump GAPF2 r0.5/L13-14/RAND rep-shape (S). R-031 tokdump P5-E01DD ddist=2 (S). R-032 E01 r0.0-L07 footer + tokdump + mode census (S). R-033 N>=20 take-probability census (S). R-034 N>=32K D-ladder 4K..64K (M). R-035 OWNER-LANE G1.MINMATCH9 footer-delta redo (S owner).
- R-036 tokdump Q-run recount to F1 (S). R-037 tokdump identify single token (S). R-038 1B bisection 16827..16835 + spend audit (S). R-039 +1/+2 content-controlled pairs (M). R-040 +0x30/+0xC0 census + lldb write-site (M).
- R-041 floor ladder L22..39 tokdump (S). R-042 L9 isolated-gain ladder + E05 control (M). R-043 E01 tie scan508 + tokdump (M). R-044 non-best-rep-tie cells + tokdump (M).
- R-050 t0-cell re-foot + tokdump (S). R-051 absorb replicates + lit census (S). R-052 B2-cut first-token-spend trace (S). R-053 spend-sum battery U3/U8/S256/TEXT (M). R-054 T3-boundary 3-block + lldb hits (M). R-055 refusal hunt >>4>3904 carriers + Flush-gate break (M). R-056 lldb L0/L1 loop-back E00/E01 (M).
- R-057 mixed-parity len-cap cells + MOK census (M). R-058 non-L00 distc=0 discriminator (M). R-059 trail-50..80 U3/S256 (M). R-060 tokdump W2 U3 len-hist + split (M). R-061 B9 refit w/ F1+F3+F4+F6 fixes (L). R-062 dst-ladder + mixed COMP+RAW (M). R-063 noisy-text variation ladder (M). R-064 39/40 x 16383/16384 TEXT/U3-spent grid (M).
- R-065 bisect n in (64,128] E00 P8 (S). R-066 P-dense 4K..9K x seed3 ovh fit (M). R-067 B9-lane port 6B/4B/3B + insert-at-visited + skip-parity (M). R-068 AB x n E00 vs E05 pair + bisect (S).
- R-069 TEXT bisection 32769+ (S). R-070 62448+d census d1..64 (S). R-071 head-sweep 0..2K margin neighborhood (M). R-072 tail-2..60 SB-run sweep (S).
- R-073 dst-ladder forensics isl41/42 (M). R-074 tokdump L38/S5-boundary (S). R-075 L-matrix per carrier family (M). R-077 S2-1/S2-5 +-1 variants (S). R-078 E00-flip gen sweep + 106/186 recheck (M). R-079 lldb S5.5-test4/S5.3-step4 site hunt (M). R-080 multi-block-tail 67/109/158 + gens/levels (M). R-081 tot65186 gens/levels + edge bisect 11..50 (M).
- Part A verdict: close list recorded; clauses open until probes run.
CR-1274 [CLOSE LIST edges + P2] R-082..R-092 exact + R-093..R-130 [RC] + sequence.
- R-082 lc-ladder R 200..400 (M). R-084 narrow b2/b3 equal-len hunt (S). R-085 alph 64..256 COMP/RAW sweep (M). R-086 ds 9..3615 tail-RAW sweep (M). R-087 tokdump B08 b1 census (S). R-088 alph48/80 sweep (S). R-089 chunk16/D>=64 collapse matrix (M). R-090 p+1-miss forensics + tokdump (M). R-091 d-ladder retention curve 2^18 vs 2^21 (M). R-092 K2 >=3-of-{1,5,9,13} generality sweep (exact tail text truncated; src ENCPERF2-U4).
- [RC] R-093 ENCPERF2-U5 nested band edges. R-094 ENCPERF2-U6 F015 trigger. R-095 L1PARE-U1 profitability byte-arithmetic. R-096 L1PARE-U2 rep-partial grammar len5@next-VIS. R-097 L1PARE-U3 step3+ beyond 525. R-098 L1PARE-U4 hash-only anchor-flip. R-099 L1PARE-U5 even-VIS S516/P544.
- [RC] R-100 E01GE-fo n=1 fo=10 shape + model (+G07B5-E1). R-101 E01GE-preS0 invalid gate. R-102 E01GE-inv0 invalid+n=0 ff-vs-0.
- [RC] R-103 GAP09-U1 decay-band 52-64M. R-104 GAP09-U2 E01-window >=24M. R-105 GAP09-U3 raw-cap fds17-cap17. R-106 GAP09-U4 entry-gate srclen-half >2G. R-107 GAP09-U5 64M-seed1 gain0. R-108 GAP09-U6 cliff 48-52M.
- [RC] R-109 GAP10-U1 sub-16K micro-cause. R-110 GAP10-U2 +16384 CR-322/323 host27-absent. R-111 GAP10-U4 T@16383-L9 2/6. R-112 GAP10-U5 onset flicker 466..512.
- [RC] R-113 G07B9-U2 rep-min k5..19 x {1,8}. R-114 G07B9-U3 backext B2-lite + crafted. R-115 GAP06-U1 C13 zero-fill ORD-6/8. R-116 GAP06-U2 end-check order C17..C21. R-117 GAP06-U5 u32-overread page-guard. R-118 GAP12-U5 early-abort 21B/9B. R-119 GAP12-U7b empty-substream reserved mode. R-120 GAPH34-GM g/m/f/cE01 counter-shapes.
- [RC] R-121 LVLPE-U3/LVLDIVE-U3 S3.9c -3B-at-9 cell. R-122 DECPERF-U3 encperf2 join. R-123 DECPERF-U4 stage-ns instrumented. R-130 XBLD5 breadth matrix (ENCPERF2-U7, E01GE-xb, GAPH1-XB, GAP06-U8, GAP10-U3, DECPERF-U6).
- sequence: (1) R-001 writer || R-003 4-cell; (2) H1 R-010..014 || R-002 || R-015..018; (3) R-020..044 || R-050..081 (tokdump-READY first: R-030/031/036/037/060/074/087/109/111/114); (4) R-082..123 || R-130 || T-001 owner-lane.
- Part A verdict: close list recorded; [RC] rows need table-tail re-read to confirm probe wording.
CR-1275 [TERMINAL-OPEN] T-001 sole; no new terminal this sweep.
- T-001 = CR-948-U11 hash-const VALUES + hb-step mechanism; byte-identity holds H/S/P on 30 cells (CR-1084); values need owner-lane lldb table capture; black-box bounds via R-002/R-091/R-103.
- watch-list closable (not terminal): R-002 B9-model BLOCKER (battery designed, L) + R-003 (4-cell, S) + R-035 (owner-lane, S).
- Part A verdict: T-001 carried TERMINAL-OPEN; no clause until owner-lane capture.
CR-1276 [RULED OUT sweep-level] no spec impact.
- L5 U6-short divergence-risk retired (P10+thresh6 CR-1077; L9 leg -> R-003). M3 gates VOID. threads safe-determ 3600 ops (CR-1209). STREAMING-ABSENT 0 entries (corroborates APISWE).
- E00-leg rem<=39 negative (lazy leg CLOSED CR-1114-2). sub-16K observability null (W1 CR-1214). identical-needle tie case impossible-by-construction (lowest-wins CR-1228 covers rest).
- B9-F5 as spec-BLOCKER (model-BLOCKER only, -> R-002). second-build breadth as single-build blocker (-> R-130 XBLD5 one runner).
- Part A verdict: none; exclusions recorded.
CR-1277 [PORT-HARNESS MUSTs residsweep] enforceable limbs.
- port MUST PM-R1 memmove-not-memcpy decoder (overlap RAW-PASS/COMP-0). MUST PM-R2 overrun zero-source -> treat-as-reject. MUST PM-R3 H1-harness block R-010..014 before order/PC claims (one build unblocks 6 lanes).
- port MUST PM-R4 tokdump-READY-first ordering + R-053 spend-identity exact weights before budget-law claims. MUST PM-R5 T-001 H/S/P 30-cell pins as regression; MUST NOT hardcode hash VALUES (unobserved) - bound via R-002/R-091/R-103.
- port MUST PM-R6 R-003 gate: no L9 byte-identity claim until B34/B35+4 fit single rule. MUST PM-R7 R-001 zero-dup audit before close-out (coordinator-owned; no tail renumber).
- harness MUST assert close-sequence order (CR-1274) + Host27-single-build flag + MUST NOT port absolute PCs + MUST record R-016/R-035 bounded-OPEN stops.
- harness MUST assert 0-spec-BLOCKER (CR-1039 holds) + T-001 sole terminal + R-002 model-not-spec scoping.
- Part A verdict: enforceable limbs as port MUSTs above; wording/OPEN items per CR-1272..1275.

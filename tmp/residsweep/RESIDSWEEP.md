# RESIDSWEEP — CR-991..tail residual triage (RELAUNCH)

- scope: FINDINGS.md L2822..L5028 = CR-991..CR-1247 (Wallaudit tail incl; writer appended CR-1241..1247 mid-run, captured).
- method: read_file windows only, no search. wall: KICKOFF + 03-full + 10-o133/l166-once. 02 unread (unneeded).
- counts: 257 CRs (CR-991..CR-1247); ~140 OPEN/U/unresolved/deferred/carry items extracted; 0 BLOCKER (spec); 3 P0 (1 writer + 2 probe-MAJOR); 1 TERMINAL-OPEN (T-001).
- legend: CD(x) = closed-downstream by CR-x; SO = still-open; NP = needs-probe; RO = record-only. severities: MAJOR/MINOR.

## A+B. Extraction + triage (ID | src CR:line | one-line | section | disposition)

### LVLPE (CR-991..997)
- LVLPE-U1 | 996:2868 | L9!=L5 trigger boundary | LVLPE | CD(1024+1045..1049+1114-9) partial; residual ENCPERF2-U1..U6 + R-003
- LVLPE-U2 | 995:2857,997:2873 | chooser constants unpinned | LVLPE | CD(1112+1077) L5; L9 leg -> R-003
- LVLPE-U3 | 996:2867-68 | S3.9c -3B-at-9 cell geometry unknown | LVLPE | SO MINOR -> R-121
- LVLPE-U4 | 995:2861 | backext cap-7 UNCONFIRMED | LVLPE | CD(1113+1114-1; cap dead, EXT-to-24)
- LVLPE-U5 | 994:2846 | R-03 lazy-loses +2B quirk | LVLPE | RO (mechanism CD(1048+1112 myopic cost); cell unreplicated)
- LVLPE-U6 | 996:2868 | hash_bits size-dependence | LVLPE | CD(1215+1218 formula/clamp); residual -> R-109..112
- LVLPE-U7 | 996:2868 | multi-block split parity (1 case D-07) | LVLPE | CD(1064..1067 mechanism)
- LVLPE-U8 | 996:2868 | lane reader HUF escapes/suffix | LVLPE | CD(1157 TOKDUMP-READY)
- LVLPE-RD2 | 995:2857 | lazy flip bracket confounded | LVLPE | CD(1112 cost + 1077 P10+)
- LVLPE-RB | 996:2867 | S5.8 rule1 PARTIAL (C-06 diverged) | LVLPE | CD(1112..1116 recency/order)

### OVERSE (CR-998..1003)
- OVERSE-U1 | 1002:2917 | lc257/258 boundary (R never 257/258) | OVERSE | SO MINOR -> R-082
- OVERSE-U2 | 1002:2917 | rem<=39 cap branch | OVERSE | SO MINOR -> merge R-064 (C9SBE-TEXT grid)
- OVERSE-U3 | 1002:2917 | final!=full fringe lc1 vs lc5 | OVERSE | CD(1195-item13 CLOSED)
- OVERSE-U4 | 1002:2917 | L9 scan untouched | OVERSE | CD(1045..1049+1114-9+1181)
- OVERSE-U5a | 1002:2917 | Huffman contents | OVERSE | CD(1056..1062)
- OVERSE-U5b | 1002:2917 | S5.3-step4 site | OVERSE | CD partial(1195-item15 path-proven); residual -> R-079
- OVERSE-N1 | 1002:2917 | narrow b2/b3 equal-len | OVERSE | SO MINOR -> R-084
- OVERSE-N2 | 1001:2910,1002:2917 | alph COMP/RAW cutoff 64..256 | OVERSE | SO MINOR -> R-085
- OVERSE-N3 | 1001:2910 | tiny-tail max ds still RAW 9..3615 | OVERSE | SO MINOR -> R-086
- OVERSE-N4 | 1002:2917 | B08 -26 parser reason | OVERSE | NP MINOR -> R-087 (tokdump READY now)
- OVERSE-N5 | 1002:2917 | L5-A64 sensitivity threshold | OVERSE | SO MINOR -> R-088

### L1PARE (CR-1004..1008)
- L1PARE-U1 | 1007:2954 | profitability byte-arithmetic | L1PARE | SO MINOR -> R-095
- L1PARE-U2 | 1007:2954 | rep-partial grammar len5@next-VIS | L1PARE | SO MINOR -> R-096
- L1PARE-U3 | 1007:2954 | step3+ visits beyond 525 | L1PARE | SO MINOR -> R-097
- L1PARE-U4 | 1007:2954 | hash-only anchor-flip isolation | L1PARE | SO MINOR -> R-098
- L1PARE-U5 | 1007:2954 | even-VIS S step3 S516/P544 unrun | L1PARE | NP MINOR -> R-099

### E01GE (CR-1009..1013)
- E01GE-preS0 | 1012:2994 | pre-S0 invalid gate site | E01GE | SO MINOR -> R-101
- E01GE-inv0 | 1012:2994 | invalid+n=0 ff-vs-0 (2 cells) | E01GE | NP MINOR -> R-102
- E01GE-thr | 1012:2994 | L0 single-threshold exact form | E01GE | CD(1167 T02..T09 sweep)
- E01GE-fo | 1012:2994 | n=1 fo=10 shape + fo model | E01GE | SO MINOR -> R-100
- E01GE-bod | 1012:2994 | L5/L9 parse bodies | E01GE | CD(1111..1116+1076..1082)
- E01GE-xb | 1012:2994 | 2nd Apple build | E01GE | SO MINOR -> R-130 (XBLD5)
- E01GE-big | 1012:2994 | inputs>1M | E01GE | CD(1194-item9 2M/4M)

### T2SRCE (CR-1014..1019)
- T2SRCE-U1 | 1018:3041 | per-token decrement weights | T2SRCE | SO MINOR -> merge R-053
- T2SRCE-U2 | 1018:3041 | 26.5 L5 len -1/-4 addrs | T2SRCE | RO (static cosmetic)
- T2SRCE-U3 | 1018:3041 | T1 cut regs | T2SRCE | CD(1069 U-G6 T1-CLOSED 9419/9414)
- T2SRCE-U4 | 1018:3041 | T3 cut live | T2SRCE | SO MINOR -> R-054
- T2SRCE-U5 | 1018:3041 | cap branches adversarial | T2SRCE | CD(1118+1119 behavior)
- T2SRCE-U6 | 1018:3041 | L0/L1/L9 loop-back live | T2SRCE | SO MINOR -> R-056 (L9 0-hit CD(1017expC); L0/L1 open)
- T2SRCE-U7 | 1018:3041 | emit-gate -1 refusal trigger | T2SRCE | SO MINOR -> merge R-055
- T2SRCE-W | 1019:3051 | per-token weights EXACT | T2SRCE | SO MINOR -> merge R-053

### LVLDIVE (CR-1020..1027)
- LVLDIVE-U1 | 1027:3134 | L9 alpha/len boundary sweep | LVLDIVE | CD partial(1024+1045..1049); residual -> R-094-area (ENCPERF2-U5/U6)
- LVLDIVE-U2 | 1023:3090,1027:3134 | lazy cost-model ladders | LVLDIVE | CD(1112+1077) L5; L9 -> R-003
- LVLDIVE-U3 | 1026:3122,1027:3134 | S3.9c cell UNREPRODUCED | LVLDIVE | SO MINOR -> R-121
- LVLDIVE-U4 | 1026:3122 | backext cap-7 not retested R2 | LVLDIVE | CD(1113+1114-1)
- LVLDIVE-U5 | 1026:3122 | R-03 not replicated | LVLDIVE | RO (mechanism CD(1048+1112))
- LVLDIVE-U6 | 1024:3105,1027:3134 | hash_bits large-file | LVLDIVE | CD(1213..1218)
- LVLDIVE-U7 | 1026:3122 | multi-block splits untested | LVLDIVE | CD(1064..1067+1171..1184)
- LVLDIVE-U8 | 1026:3122 | lane reader HUF tokens | LVLDIVE | CD(1157)
- LVLDIVE-U9 | 1026:3119,1027:3134 | periodic-collapse exact condition | LVLDIVE | SO MINOR -> R-089
- LVLDIVE-U10 | 1027:3134 | CH inlen 400->500 | LVLDIVE | RO (harness artifact)
- LVLDIVE-G | 1025:3112 | gate flip size-dependent P-GATE partial | LVLDIVE | CD(1059 rollback + 1199..1204 step4)
- LVLDIVE-S | 1027:3136 | S5.7.d + S5.8.a-constants | LVLDIVE | CD(1218+1112/1114-16)

### APISWE (CR-1028..1033)
- APISWE-M1M3 | 1032:3172 | cosl/cosmix/touchpad/yzip/zero behav LOW | APISWE | RO (no id link; STREAMSE corroborates)
- APISWE-M4M5 | 1032:3172 | identify arity / 0205/0900 framing | APISWE | RO (verdict unaffected)
- APISWE-M67 | 1032:3172,1033:3179 | scratch floors brackets known | APISWE | RO (reopen triggers defined)
- APISWE-M9M10 | 1032:3172 | 0407 decode-only / B scratchless | APISWE | RO (no id link)
- APISWE-M8 | 1032:3172 | threads OUT-OF-SCOPE | APISWE | CD(1209 M9 3600 ops safe-determ)
- APISWE-U | 1032:3172 | U1-U6 honest-list LOW | APISWE | RO

### OPENSW (CR-1034..1039)
- GAP-01 | 1037:3220,1038:3232 | ID collisions 39 IDs 83 rows + AMB-1..6 | OPENSW | SO MAJOR/process -> R-001 (writer; no renumber in tail)
- GAP-02 | 1038:3233 | DERIVATION + close-out | OPENSW | RO (track-end owner/coordinator; WALLAUD CR-1241..1246 stages it)
- GAP-03 | 1036:3215,1038:3234 | M5/R3.41 breadth ~60 single-build | OPENSW | CD(1083..1088 rows1-4 + 1142..1149 rows5-8+S1..S5); residual T-001 + R-130
- GAP-04 | 1038:3235 | HUFFMAN enforcement + suffix edges | OPENSW | CD partial(1089..1094 H1/H2 + 1150..1155 H3/H4); residual R-010..018 (MINOR edges)
- GAP-05 | 1038:3236 | table-geometry bridge + stale-survey | OPENSW | CD partial(1123..1128 CR-099 CLOSED); residual R-058 + TABSP/EQUIVDIFF stale (owner-lane statics)
- GAP-06 | 1038:3237 | decoder-conformance edges R1-R5 | OPENSW | CD(1095..1101); residual R-115..117 (+U8->R-130, U9 RO, U3 RO)
- GAP-07 | 1038:3238 | budget/split + E01-slice B1-B9 | OPENSW | CD(B1..B8 batteries); B9 partial -> R-002-cluster + R-061 + R-113/114
- GAP-08 | 1038:3239 | distance edges L1/L2 | OPENSW | CD(1129..1132); residual R-011 (6 HUFFMAN cells)
- GAP-09 | 1038:3240 | boundary values V1-V3 | OPENSW | CD(1185..1190); residual R-103..108
- GAP-10 | 1038:3242 | OF-08 hash_bits W1-W3 | OPENSW | CD(1213..1218); residual R-109..112
- GAP-11 | 1038:3242 | M3 gates VOID | OPENSW | RO (VOID closed)
- GAP-12 | 1038:3243 | API/ABI A1-A3 | OPENSW | CD(1205..1212); residual R-118/119
- GAP-13F4 | 1038:3244 | U6-short +8/cost DIVERGENCE-RISK P0 | OPENSW | CD(1077 L5 P10+thresh6); L9 leg -> R-003 MAJOR
- GAP-13F1 | 1038:3244 | lazy-constant trap matrix P1 | OPENSW | CD partial(1111..1116); residual R-020..028
- GAP-13F2 | 1038:3244 | context-ladder gradient P1 | OPENSW | CD partial(1070..1075 gain-cutoff); residual R-030..035
- GAP-13F3 | 1038:3244 | finder census+trace P2 | OPENSW | CD partial(1103..1110 census); residual R-002-cluster + R-036..040
- GAP-13F5 | 1038:3244 | rep-tie proof-via-port P3 | OPENSW | CD(1225..1231 CONSTRUCTION); residual R-041..044
- OPENSW-NB | 1039:3250 | no-BLOCKER verdict | OPENSW | RO (holds; B9-F5 = model-BLOCKER not spec-BLOCKER, see R-002)

### STREAMSE (CR-1040..1044)
- (none) | 1040..1044 | STREAMING-ABSENT, 0 LZMESH stream entries | STREAMSE | RO (corroborates APISWE)

### ENCPERFE (CR-1045..1049)
- ENCPERF2-U1 | 1049:3327 | hash/chain/evict exact | ENCPERFE | SO MAJOR-cluster -> R-002 (T2-lottery battery)
- ENCPERF2-U2 | 1049:3327 | p+1 miss anatomy | ENCPERFE | SO MINOR -> R-090
- ENCPERF2-U3 | 1049:3327 | far-retention curve | ENCPERFE | SO MINOR -> R-091
- ENCPERF2-U4 | 1049:3327 | count-rule generality | ENCPERFE | SO MINOR -> R-092
- ENCPERF2-U5 | 1049:3327 | nested band edges | ENCPERFE | SO MINOR -> R-093
- ENCPERF2-U6 | 1049:3327 | F015 trigger | ENCPERFE | SO MINOR -> R-094
- ENCPERF2-U7 | 1049:3327 | second build host-only | ENCPERFE | SO MINOR -> R-130 (XBLD5)
- ENCPERF2-U8 | 1049:3327 | large-noise rerun | ENCPERFE | RO (method note; tight15 used)
- ENCPERF2-G | 1045:3299 | pred-deck unread + no E00/E01/decode lanes | ENCPERFE | RO (wall limit recorded; decode lanes CD(1232..1240))

### DECOV3E (CR-1050..1055)
- DECOV3-LIM | 1054:3360 | IDA/Binja/rizin absent; ghidra extras; depth2+ | DECOV3E | RO (tooling; depth1 covers task)

### HUFFSRCE (CR-1056..1062)
- HUFFSRCE-D | 1061:3400 | E00 match-finder disable site OPEN | HUFFSRCE | CD(1014 dispatch w5==0 + 1025 cmp#0 L0 branch)

### T2GE (CR-1063..1069)
- T2GE-W | 1064:3428 | per-token weights OPEN | T2GE | SO MINOR -> merge R-053
- T2GE-U1 | 1065:3465 | generator-detail-gap t2src_probe forbidden | T2GE | RO (variant-scoped; mechanism robust)
- T2GE-U2 | 1065:3465 | S20-t0-re-foot final-Flush | T2GE | NP MINOR -> R-050
- T2GE-U3 | 1065:3465 | absorb-re-parse jitter 224..226 | T2GE | NP MINOR -> R-051
- T2GE-U4 | 1065:3437,3465 | B2-cut -2 untraced | T2GE | NP MINOR -> R-052
- T2GE-U5 | 1065:3465 | per-token-weights inherit | T2GE | SO MINOR -> merge R-053
- T2GE-U6a | 1065:3465 | T3-cut-live inherit | T2GE | SO MINOR -> R-054
- T2GE-U6b | 1065:3465 | T1-cut (9419,9414) idx3039 | T2GE | RO (CLOSED)
- T2GE-U7 | 1065:3465 | original-L1-L4 unrun superseded | T2GE | RO (superseded by L1'-L4')
- T2GE-U8 | 1065:3465 | cap-0x4000 / emit-gate--1 inherit | T2GE | CD(cap->1118/1119); emit-gate -> R-055

### GAPF2E (CR-1070..1075)
- GAPF2-U1 | 1075:3502 | r0.5/L13-14/RAND rep-shape mechanism | GAPF2E | NP MINOR -> R-030 (tokdump READY)
- GAPF2-U2 | 1075:3502 | E01 ddist=2 downstream-flip unconfirmed | GAPF2E | NP MINOR -> R-031
- GAPF2-U3 | 1075:3502 | E01 r0.0-L07 gain+194 NOTAKE mode-flip | GAPF2E | NP MINOR -> R-032
- GAPF2-U4 | 1075:3502 | r0.0-L03 seed-flip census N>=20 | GAPF2E | NP MINOR -> R-033
- GAPF2-U5 | 1075:3502 | D>4096 N>=32K multi-block | GAPF2E | NP MINOR -> R-034
- GAPF2-U6 | 1075:3502 | S3.9c direct replication G1.MINMATCH9 lane | GAPF2E | NP owner-lane -> R-035
- GAPF2-T | 1073:3488 | S3.9c-min9 tension recorded | GAPF2E | RO (hypothesis recorded; test -> R-035)

### GAPF4E (CR-1076..1082)
- GAPF4-U6 | 1077:3518 | U6-CLOSED L5 P>=10 thresh6 | GAPF4E | RO (CLOSED; DIVERGENCE-RISK retired L5)
- GAPF4-L9 | 1082:3551 | U-F4-L9 B34/B35 split 4-cell battery | GAPF4E | NP MAJOR -> R-003
- GAPF4-PU | 1082:3551 | U-F4-Pupper unbounded, nominal 12 | GAPF4E | RO (accepted nominal; far16M+ infeasible)
- GAPF4-P8 | 1082:3551 | prior CR-948-U6 update 8->10+ | GAPF4E | RO (writer; fold R-001)

### XBLD3E (CR-1083..1088)
- XBLD3-U11 | 1084:3564 | CR-948-U11 VALUES + hb-step mechanism | XBLD3E | TERMINAL-OPEN -> T-001 (byte-ident holds H/S/P 30 cells)
- XBLD3-CF | 1084:3565 | cap-fail side tok/len>=0x4000 unobserved | XBLD3E | CD(1118+1119 G07B1)
- XBLD3-L9 | 1084:3566 | isolated L9 bisection zero-background | XBLD3E | SO MINOR -> R-027
- XBLD3-FG | 1084:3566-67 | C13-proper + CopyFirst16-boundary forge | XBLD3E | SO MINOR -> R-013 (H1 harness)
- XBLD3-DV | 1085:3570-72 | B270->24A434 deviation confirm | XBLD3E | RO (coordinator confirm; recorded)
- XBLD3-L1 | 1086:3577 | L1 static anchor ipsw skew unacquired | XBLD3E | RO (tooling non-blocking; functional anchor complete)
- (U-X3-sub16K | 1088:3597 | sub-16K observability) | XBLD3E | CD(1214 W1 unobservable)

### GAPH1E (CR-1089..1094)
- GAPH1-O1 | 1094:3656 | U-G1-c14c16 order W6-71 PC baselines | GAPH1E | NP MINOR -> R-015
- GAPH1-O2 | 1094:3656 | U-G1-c13c15 W6-75 PC baselines | GAPH1E | NP MINOR -> R-015
- GAPH1-O3 | 1094:3656 | U-G1-c13c16 W6-76 PC | GAPH1E | NP MINOR -> R-015
- GAPH1-O4 | 1094:3656 | U-G1-c15c16 W6-77/72 PC | GAPH1E | NP MINOR -> R-015
- GAPH1-D0 | 1091:3620,1094:3656 | U-G1-dist0 count0-HUFF general rule | GAPH1E | NP MINOR -> R-010
- GAPH1-L7 | 1091:3621,1094:3656 | U-G1-lane7 byte-proof pattern prefix | GAPH1E | NP MINOR -> R-018
- GAPH1-M11 | 1094:3656 | U-G1-maxlen11 >10 dead-check? | GAPH1E | RO (uncraftable: meta 0..10 only, CR-1090 W1-17)
- GAPH1-D0E | 1094:3656 | U-G1-dist0enc C13 distance0 dead-check? | GAPH1E | CD(1132 W29s0l7 d'=0 REJECT)
- GAPH1-IB | 1094:3656 | U-G1-ibtrunc ib1 L0=2 truncation | GAPH1E | NP MINOR -> R-018
- GAPH1-H4 | 1092:3627,1094:3656 | U-G1-h4 selector/errcode sweep | GAPH1E | CD(1152 H4 per-level census)
- GAPH1-XB | 1094:3656 | U-G1-xbld3 second-build | GAPH1E | SO MINOR -> R-130 (XBLD5)
- GAPH1-PC | 1092:3626 | no PC census (H3 CEILS breaks) | GAPH1E | NP MINOR -> merge R-015/016

### GAP06E (CR-1095..1102)
- GAP06-U1 | 1102:3754 | multi-token C13 zero-fill ORD-6/8 | GAP06E | SO MINOR -> R-115
- GAP06-U2 | 1102:3754 | end-check order C17..C21 | GAP06E | SO MINOR -> R-116
- GAP06-U3 | 1102:3754 | memcpy-vs-memmove immaterial | GAP06E | RO (port MUST memmove)
- GAP06-U4 | 1102:3754 | CLIT undefined | GAP06E | RO (undefined term; bl-log delivered)
- GAP06-U5 | 1098:3696,1102:3754 | u32-overread page-guard R3-10 | GAP06E | SO MINOR -> R-117
- GAP06-U6 | 1102:3754 | valid dist-HUFFMAN / HUFFMAN-lit-ceiling | GAP06E | SO MINOR -> R-012 (H1 harness)
- GAP06-U7 | 1102:3754 | ghost grid beyond D8/L12 | GAP06E | RO (low value)
- GAP06-U8 | 1102:3754 | second-build XBLD3 | GAP06E | SO MINOR -> R-130 (XBLD5)
- GAP06-U9 | 1102:3754 | overrun zero-source | GAP06E | RO (port MUST treat-as-reject)

### GAPF3E (CR-1103..1110)
- GAPF3-1 | 1108:3815 | lottery-rhythm mechanism | GAPF3E | NP MAJOR-cluster -> R-002 (16q vector + spacing rhythm)
- GAPF3-2 | 1108:3816 | T4-rare residual long-tail/shutoff | GAPF3E | NP MAJOR-cluster -> R-002 (4B load curve)
- GAPF3-3 | 1108:3817 | same-content-near suppression | GAPF3E | NP MAJOR-cluster -> R-002 (insert-visibility)
- GAPF3-4 | 1108:3818 | L6-vs-L64-chain inversion | GAPF3E | NP MAJOR-cluster -> R-002 (L-sweep)
- GAPF3-5 | 1108:3819 | 3B-path gating Q/A63 vs A256 | GAPF3E | NP MAJOR-cluster -> R-002 (alphabet gradient)
- GAPF3-6 | 1108:3820 | Q-run counts L258 irreconcilable | GAPF3E | NP MINOR -> R-036 (tokdump recount READY)
- GAPF3-7 | 1108:3821 | A6-vs-C6b early-miss-zone | GAPF3E | NP MAJOR-cluster -> R-002 (pos x D grid)
- GAPF3-8 | 1108:3822 | tie-break direction | GAPF3E | CD(1228 lowest-wins 34/34); identical-needle case RO (impossible-by-construction)
- GAPF3-9 | 1108:3823 | E00-scratch word semantics | GAPF3E | SO MINOR -> R-040 (GAP-05 bridge)
- GAPF3-10 | 1108:3824 | per8/per64 single-match vs terminal | GAPF3E | NP MINOR -> R-037 (tokdump identify READY)
- GAPF3-11 | 1108:3825 | ds1-fuzz flip-window 8B | GAPF3E | NP MINOR -> R-038 (1B bisection 16827..16835)
- GAPF3-12 | 1108:3826 | L7>L9 late-inversion preemption | GAPF3E | NP MINOR -> R-039 (+1/+2 pairs)
- GAPF3-F1 | 1110:3857 | F1 carry cluster (hurt-takes/Q-run/preempt/ko4/over-takes/terminal-dist) | GAPF3E | CD partial(1048 myopic-cost + 1112 cost + 1228 ties); residual Q-run/terminal-dist -> R-036/037

### GAPF1E (CR-1111..1116)
- GAPF1-U1 | 1114:3895 | step5 floor<-1 (M0-tail shadow) | GAPF1E | NP MINOR -> R-020
- GAPF1-U2 | 1114:3897 | R-vs-H-diff-dist order | GAPF1E | NP MINOR -> R-021
- GAPF1-U3 | 1114:3899 | 3B+rival short-path | GAPF1E | NP MINOR -> R-022
- GAPF1-U6 | 1114:3900 | L9 mechanism -> F3 | GAPF1E | SO MAJOR-cluster -> R-028 (merge R-002)
- GAPF1-U7 | 1114:3905 | 067 text-carrier tie VOID-HUFFMAN | GAPF1E | NP MINOR -> R-023
- GAPF1-U8 | 1114:3913 | slotxlength E01-slot | GAPF1E | NP MINOR -> R-024
- GAPF1-U10 | 1114:3909 | uncovered-term p-len2 | GAPF1E | NP MINOR -> R-025
- GAPF1-UX | 1114:3891 | U4/U5/U9 not surfaced in CR text | GAPF1E | RO (owner-lane check GAPF1.md; no CR evidence)

### G07B1E (CR-1117..1122)
- G07B1-U1 | 1119:3972 | len>=16386 mixed-parity cell | G07B1E | NP MINOR -> R-057
- G07B1-U5 | 1119:3972,1120:3978 | len ceiling above 16385 | G07B1E | NP MINOR -> R-057 (same battery)

### G05SE (CR-1123..1128)
- G05SE-M | 1124:4018 | pad mechanism opinion (rule exact) | G05SE | RO (explanatory only; rules exact)
- G05SE-U3 | 1126:4026,1128:4048 | gate L00-path XOR distc=0 | G05SE | NP MINOR -> R-058 (discriminator designed)

### GAP08E (CR-1129..1134)
- GAP08-H | 1133:4082 | 6 HUFFMAN-interaction cells D01..D05+E04 | GAP08E | NP MINOR -> R-011 (H1 harness; no probe run)
- GAP08-K28 | 1131:4070 | sb28-max arithmetic-always-reject unprobed | GAP08E | RO (arithmetic; huge unprobed by design)

### G07B34E (CR-1135..1141)
- G07B34-U1 | 1140:4143 | multi-token regime unmapped | G07B34E | CD(1163..1184 mapping); fits -> R-061
- G07B34-U2 | 1139:4136,1140:4144 | E00 P8 thresh n* in (64,128] | G07B34E | NP MINOR -> R-065 (cheap bisect)
- G07B34-U3 | 1136:4108,1140:4145 | lit-slack ovh(P) non-monotone | G07B34E | NP MINOR -> R-066
- G07B34-U4 | 1139:4137,1140:4146 | P7000-pre well+step mechanism | G07B34E | NP MINOR -> R-067 (B9 lane)
- G07B34-U5 | 1139:4133,1140:4147 | terminator-overrun C21 vs clamp | G07B34E | CD(1099 E2 MATCH-truncate/LIT-C18/remainder-C21)
- G07B34-U6 | 1139:4139,1140:4148 | 'A'x22 vs E05 coincidence | G07B34E | NP MINOR -> R-068 (1 cell pair)

### XBLD4E (CR-1142..1149)
- XBLD4-R1 | 1148:4214 | sb>8 wrap + CEILS + HUFFMAN-order forges | XBLD4E | CD partial(1132 wrap + 1151 CEILS + 1090 W6); residual R-010..016
- XBLD4-R2 | 1148:4215 | tokdump HUFFMAN-lane dump | XBLD4E | CD(1157 READY)
- XBLD4-R3 | 1148:4216 | sb24+ emergence/cutoff L9 64M-2G | XBLD4E | CD(1187 V2 shape); residual R-103/107/108
- XBLD4-R4 | 1148:4217 | MAX-guard lldb + multi-2G | XBLD4E | CD(1188 V3 signed-fused + giants); residual R-106
- XBLD4-R5 | 1148:4218 | LAZY/E01/lattice fits | XBLD4E | CD partial(1111..1131); residual MAJOR-cluster R-002/003 + R-020..044
- XBLD4-R6 | 1148:4219 | ENC29 crash/zeroing/errno/thread | XBLD4E | CD(1205..1212); residual R-118/119
- XBLD4-R7 | 1148:4220 | L1 static Msh anchor skew | XBLD4E | RO (tooling non-blocking)
- XBLD4-DV | 1148:4212 | B270->24A434 deviation | XBLD4E | RO (recorded; coordinator)
- XBLD4-SP | 1148:4213 | spawn stderr-merge caveat | XBLD4E | RO (split.py WARN-free 0)
- XBLD4-CE | 1147:4209 | CEILS-site break not run | XBLD4E | CD(1151 SGH sites; residual R-016)

### GAPH34E (CR-1150..1155)
- GAPH34-SG | 1151:4248,1154:4272 | SGH-09 C3 unattributed 9 candidates | GAPH34E | NP MINOR -> R-016 (reg-trace bounded stop)
- GAPH34-MF | 1151:4251,1154:4273 | MIS-07 1/5 flake no theory | GAPH34E | RO (OPEN-MINOR conditional; rerun 20x iff lane reopens)
- GAPH34-C8 | 1151:4253,1154:4269 | CMP-08 tc-8 mechanism | GAPH34E | NP MINOR -> R-017
- GAPH34-GM | 1154:4275 | g/m/f/cE01 counter-shape mechanisms | GAPH34E | NP MINOR -> R-120
- GAPH34-PU | 1151:4250,1154:4271 | PAL-05/06 UNRUN platform-refused | GAPH34E | RO (platform-blocked; owner-lane iff macOS-26 leg exists)

### G07B2E (CR-1156..1162)
- G07B2-U1 | 1161:4332 | V18-strict qualify-S5.5 | G07B2E | RO (spec wording amendment)
- G07B2-U2 | 1161:4332 | V44 scoped-clause rep-len2 | G07B2E | RO (spec wording amendment)
- G07B2-U3 | 1161:4332 | downstream-fits-open B1/B3/B4/B5/B6/B8 | G07B2E | CD(batteries ran CR-1117..1198)
- G07B2-U4 | 1161:4332 | resv0 all-102 no-counterexample | G07B2E | RO (record-only)

### G07B6E (CR-1163..1170)
- G07B6-U1 | 1165:4366,1169:4403 | SB+-max bisection >=+1 | G07B6E | NP MINOR -> R-069
- G07B6-U2 | 1165:4367,1169:4403 | Bcap+d-max census | G07B6E | NP MINOR -> R-070
- G07B6-U3 | 1169:4403 | comp-vs-raw-margin-exact head-sweep | G07B6E | NP MINOR -> R-071
- G07B6-U4 | 1169:4403 | T-el-osc 9301/9303 no-fit | G07B6E | RO (recorded)
- G07B6-U5 | 1169:4403 | Q07-10B-9299-minus1 no-sweep | G07B6E | RO (recorded)
- G07B6-U6 | 1169:4403 | R02-B3/B4-1B-variance | G07B6E | RO (recorded)
- G07B6-U7 | 1169:4403 | E01-el77-vs-E05-78/79 B8-slice | G07B6E | RO (H-variance class; estimator slack CD(1193-item5))
- G07B6-U8 | 1169:4403 | SB-run-tail threshold 2..60 sweep | G07B6E | NP MINOR -> R-072

### G07B5E (CR-1171..1184)
- G07B5-TR | 1172:4433,1183:4544 | U-TRAIL-1 trail-50..80 U3/S256 | G07B5E | NP MINOR -> R-059
- G07B5-PZ | 1173:4445,1183:4545 | U3-PUZZLE-1 avg7.41<9 | G07B5E | NP MINOR -> R-060 (tokdump READY)
- G07B5-CF | 1174:4457,1183:4546 | CAPS-FAIL-SIDE crafted-0x4000 | G07B5E | CD(1118+1119 G07B1)
- G07B5-SP | 1175:4470,1183:4547 | SPEND-TRUE-1 per-token-spend-sum | G07B5E | NP MINOR -> merge R-053 (tokdump READY)
- G07B5-TF | 1175:4469,1183:4548 | T-FORMULA-FIT finder-port | G07B5E | SO MINOR -> R-061 (B9 partial 45/76)
- G07B5-US | 1177:4482,1183:4549 | U256-SLICES-1 dstladder/mixed | G07B5E | SO MINOR -> R-062
- G07B5-TC | 1178:4492,1183:4550 | TEXT-CUTS-1 noisy-text | G07B5E | SO MINOR -> R-063
- G07B5-C9 | 1179:4500,1183:4551 | C9SBE-TEXT-1 TEXT/U3 grid | G07B5E | NP MINOR -> R-064
- G07B5-39 | 1181:4518,1183:4552 | 39-OFFBYONE-1 trap 38->39 vs >39 | G07B5E | NP MINOR -> R-026 (L36..42 + tokdump)
- G07B5-L9 | 1181:4520,1183:4553 | L9-NONMONO-1 deltas +106/+148/-43 | G07B5E | RO (mechanism CD(1048 myopic+rebalance+cascade))
- G07B5-E1 | 1181:4521,1183:4554 | E01-BEATS-1 uniform -2%/-3.8% | G07B5E | SO MINOR -> merge R-024 (E01-slot mechanism)
- G07B5-W9 | 1180:4501 | W9 token-tail-rejoin | G07B5E | RO (CLOSED none)

### GAP09E (CR-1185..1190)
- GAP09-U1 | 1185:4575,1187:4586 | decay-band mechanism 52-64M | GAP09E | NP MINOR -> R-103
- GAP09-U2 | 1185:4575,1187:4586 | E01-window >=24M > E05-window | GAP09E | NP MINOR -> R-104
- GAP09-U3 | 1185:4575,1188:4593 | raw-cap-exact fds17-cap17 | GAP09E | NP MINOR -> R-105
- GAP09-U4 | 1185:4575,1188:4592 | entry-gate srclen-half >2G | GAP09E | NP MINOR -> R-106 (heavy alloc)
- GAP09-U5 | 1185:4575,1187:4583 | 64M-seed1-outlier gain0 | GAP09E | NP MINOR -> R-107 (reseed census)
- GAP09-U6 | 1185:4575,1187:4586 | cliff 48-52M unbisected | GAP09E | NP MINOR -> R-108

### G07B8E (CR-1191..1198)
- G07B8-U1 | 1193:4625,1196:4650 | item2 fail-side 0x4000 carriers | G07B8E | CD(1118+1119 G07B1)
- G07B8-U2 | 1196:4651 | items10/11 gen-dependence flip=121 s1-only | G07B8E | NP MINOR -> R-078
- G07B8-U3 | 1195:4637,1196:4652 | item12 39-cap S5.8.3-lazy leg | G07B8E | CD(1114-2 39-threshold 11/11)
- G07B8-U4 | 1195:4640,1196:4653 | item15 S5.8.4 code-site inner-loop | G07B8E | SO MINOR -> R-079 (lldb)
- G07B8-U5 | 1195:4641,1196:4654 | item16 pad-bit generation mechanism | G07B8E | RO (rules exact CD(1124/1125); explanatory only)
- G07B8-U6 | 1195:4642,1196:4655 | item17 multi-block-tail leg | G07B8E | NP MINOR -> R-080
- G07B8-U7 | 1195:4643,1196:4656 | item18 tot65186 + test4-edge 11..50 | G07B8E | NP MINOR -> R-081
- G07B8-ES | 1196:4657 | estimator-exact-stop -> B5 | G07B8E | SO MINOR -> merge R-053
- G07B8-OC | 1196:4657 | OVER-clamp-bounds -> GAP-06 | G07B8E | CD(1099 E2)
- G07B8-P10 | 1194:4634 | E00-106B PARTIAL flip F=121 | G07B8E | NP MINOR -> merge R-078
- G07B8-P11 | 1194:4635 | E00-186 PARTIAL-covered flip=121 | G07B8E | NP MINOR -> merge R-078
- G07B8-R39 | 1195:4637 | rem<=39 item12 OPEN E00-leg-negative | G07B8E | CD(1114-2 lazy leg); E00-leg RO (negative result)

### G07B7E (CR-1199..1204)
- G07B7-U1 | 1202:4695 | step4 trigger multi<=n+1 vs single-R-5 | G07B7E | NP MINOR -> R-073 (dst-ladder B4-shared)
- G07B7-U2 | 1201:4689 | keep-floor S>=5 mechanism | G07B7E | NP MINOR -> R-074 (tokdump READY)
- G07B7-U3 | 1202:4695 | L-matrix (GAP-13-F1) | G07B7E | SO MINOR -> R-075
- G07B7-U4 | 1201:4691 | budget-fit (B3/B5) | G07B7E | SO MINOR -> merge R-061
- G07B7-U5 | 1201:4690 | S2-+-1 R+C+R | G07B7E | NP MINOR -> R-077
- G07B7-U6 | 1202:4695 | wall no-action | G07B7E | RO (no-action)
- G07B7-U7 | 1202:4695 | level-parity B8 E01-slice | G07B7E | CD(1191..1198 B8)
- G07B7-U8 | 1202:4695 | C7 scope GAP-06/GAP-04 | G07B7E | CD(1098 R3 C7-strict)

### GAP12E (CR-1205..1212)
- GAP12-U1 | 1207:4726 | no-ASLR leg NOT RUN moot | GAP12E | RO (moot; crash-prob not reproduced)
- GAP12-U2 | 1207:4727 | zeroing-watchpoint lane SUPERSEDED | GAP12E | RO (superseded; 0 DIFF globally)
- GAP12-U5 | 1209:4736 | early-abort staged fail-prefixes 21B/9B | GAP12E | NP MINOR -> R-118
- GAP12-U7b | 1208:4733 | empty-substream reserved mode untested | GAP12E | NP MINOR -> R-119
- GAP12-M4 | 1208:4731 | 1+16 speculative copy INFERRED 2-ev | GAP12E | NP MINOR -> R-014 (H1 ladder)
- GAP12-M12 | 1209:4740 | tiny size-T non-monotonic model | GAP12E | RO (GAP-07 owns; F6 recorded)

### GAP10E (CR-1213..1218)
- GAP10-U1 | 1218:4821 | micro-cause sub-16K null | GAP10E | NP MINOR -> R-109 (tokdump READY)
- GAP10-U2 | 1218:4821 | +16384 CR-322/323 absent host27 | GAP10E | NP MINOR -> R-110 (XBLD3-row or spec-query)
- GAP10-U3 | 1218:4821 | second-build breadth host27-only | GAP10E | SO MINOR -> R-130 (XBLD5)
- GAP10-U4 | 1218:4821 | T@16383-L9 2/6 content-dependent | GAP10E | NP MINOR -> R-111 (tokdump rerun)
- GAP10-U5 | 1218:4821 | onset monotonicity flicker unchecked | GAP10E | NP MINOR -> R-112 (466..512 sweep cheap)

### G07B9E (CR-1219..1224)
- G07B9-F5 | 1221:4851 | FINDER-SKIP +1..+5 model-BLOCKER | G07B9E | SO MAJOR-cluster -> R-002 (shift-map battery CR-1222)
- G07B9-U1 | 1224:4887 | skip trigger shift-map | G07B9E | NP MAJOR-cluster -> R-002
- G07B9-U2 | 1224:4887 | rep-min exact+dist k5..19 x {1,8} | G07B9E | NP MINOR -> R-113 (30-cell ladder)
- G07B9-U3 | 1224:4887 | backext B2-lite + crafted cell | G07B9E | NP MINOR -> R-114 (tokdump READY)
- G07B9-U4 | 1224:4887 | hash_bits observability | G07B9E | CD(1215 W2Xb discriminator)
- G07B9-U5 | 1224:4887 | lazy margins LAZY2 traps | G07B9E | CD(1112 cost + 1114-3/4/5 edges)
- G07B9-U6 | 1224:4887 | H8 replacement real estimator | G07B9E | CD(1059 mode tests + 1194-item7 S5.5)

### GAPF5E (CR-1225..1231)
- GAPF5-U1 | 1231:4950 | take-cost S5.8.4-8 | GAPF5E | CD(1112 + 1077 L5 cost)
- GAPF5-U2 | 1231:4950 | skip-parity exact | GAPF5E | CD(1105 skip=1 + 1221-F2 SP1-refuted)
- GAPF5-U3 | 1231:4950 | hash-hit/insert granularity | GAPF5E | SO MAJOR-cluster -> R-002 (merge finder cluster)
- GAPF5-U4 | 1231:4950 | Huffman/suffix observability B2 | GAPF5E | CD(1157 READY)
- GAPF5-U5 | 1231:4950 | Apple-observable floor 22..39 | GAPF5E | NP MINOR -> R-041 (floor ladder)
- GAPF5-U6 | 1228:4919,1231:4950 | S3.9.c scope 9-claim | GAPF5E | NP MINOR -> R-042 (L9 isolated-gain ladder)
- GAPF5-U7 | 1231:4950 | V3/V4 hash-hit gap | GAPF5E | SO MAJOR-cluster -> R-002 (merge finder cluster)
- GAPF5-U8 | 1231:4950 | level generality H4 | GAPF5E | CD(decode-leg 1152); E01-tie leg -> R-043 (tokdump READY)
- GAPF5-U9 | 1231:4950 | loose-non-best observability | GAPF5E | NP MINOR -> R-044
- GAPF5-U10 | 1231:4950 | duplicate definition | GAPF5E | RO (definitional)

### DECPERFE (CR-1232..1240)
- DECPERF-U1 | 1237:4989 | 16M cliff noise-vs-shape | DECPERFE | RO (CLOSED T3 refutes)
- DECPERF-U2 | (none) | U2 never surfaced in CR text | DECPERFE | RO (no CR evidence)
- DECPERF-U3 | 1236:4986,1240:5018 | encperf2 quantitative join pending | DECPERFE | NP MINOR -> R-122 (analysis; keys recorded)
- DECPERF-U4 | 1239:5010,1240:5018 | stage-ns inferred-soft | DECPERFE | NP MINOR -> R-123 (instrumented port/HW)
- DECPERF-U5 | 1238:5002 | mixed<text mechanism | DECPERFE | RO (CLOSED G8)
- DECPERF-U6 | 1240:5018 | single-build 26A428 breadth | DECPERFE | SO MINOR -> R-130 (XBLD5)
- DECPERF-U7 | 1232:4959,1240:5018 | tail-noise source unpinned | DECPERFE | RO (mitigated medians+mins; perf-only)
- DECPERF-U8 | 1240:5016-18 | encode-side E09-90us | DECPERFE | RO (out-of-scope noted; encode-side)

### WALLAUE (CR-1241..1247, concurrent append)
- WALLAUD | 1241..1247 | WALL-AUDIT-PASS 0 breach 5 benign | WALLAUE | RO (unresolved none-for-wall-status; silent-dir backfill cosmetic owner-lane)

## C. Verdict
- spec BLOCKERs: 0 (CR-1039 no-BLOCKER holds; D3 pass criterion met upstream).
- P0: R-001 (GAP-01 writer; citation integrity) + R-002 (finder-mechanism cluster; B9-model BLOCKER) + R-003 (L9-short rule; L9 byte-identity risk).
- P1: R-010..R-123 probe battery per RESIDUAL-TABLE.md (H1-harness block first: R-010..014 unblock 6 lanes in one build).
- P2/breadth: R-130 XBLD5 matrix (6 lane breadth items, one runner).
- TERMINAL-OPEN: T-001 = CR-948-U11 hash-const VALUES + hb-step mechanism (byte-identity holds H/S/P on 30 cells per CR-1084; values need owner-lane lldb table capture; black-box bounds via R-002/R-091/R-103).
- close sequence: (1) R-001 writer || R-003 4-cell; (2) H1-harness block R-010..014 || R-002 finder battery || R-015..018 order/PC; (3) R-020..044 lazy/tie cluster || R-050..081 budget cluster (tokdump-READY cells first: R-030/031/036/037/060/074/087/109/111/114); (4) R-082..123 edges || R-130 XBLD5 || T-001 owner-lane.
- files: this report + RESIDUAL-TABLE.md (prioritized close list with exact probe designs).



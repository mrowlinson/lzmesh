# OPENSWEEP — coverage sweep probe (LZMESH-cleanroom FINDINGS.md + KICKOFF scope)

Style: terse fragments. Depth maximum.
Date: 2026-09-17. Role: opensweep (OPEN-ITEMS + GAP AUDIT).
Scope: every unresolved/OPEN item in FINDINGS.md + every KICKOFF scope clause not yet evidenced.

## Method notes (wall)
- READ-ALLOW obeyed: KICKOFF full (151 lines, 2 windows); 03 full (1200 lines, 10 windows);
  02 lines 1-1001 (8 windows, stopped at Part B fence line 1001); FINDINGS full (2818 lines,
  sequential windows); docs/10 ONE window offset 133 limit 166 (single call, never repeated).
- LIMIT: docs/10 window output got compacted before review; re-read forbidden (no 2nd window
  under any circumstance). 10-content NOT used. No verdict depends on it.
- LIMIT: FINDINGS lines 1-758 first-read outputs compacted; re-read in small windows below.
  Catalog marks re-read sections explicitly.
- No search/grep/rg on LZMESH docs. No commits. Writes only under tmp/opensweep/.
- FINDINGS line numbers below = 1-based read_file lines at time of read.

## (c) ID-collision audit — EXACT enumeration
39 colliding IDs; 83 rows involved. 34 double-booked + 5 triple-booked.

### C-01..C-17: CR-347..363 double (ADJUDICATION vs DROPE/HUFFM)
- C-01 CR-347: (i) ADJUDICATION B1b-C02-RULE SIDE-A FALLBACK (L866);
  (ii) DROPE §0 walk-first framing (L926).
- C-02 CR-348: (i) ADJUDICATION B1b-C12-MIN (L868); (ii) DROPE notail-rows (L928).
- C-03 CR-349: (i) ADJUDICATION B1b-C20-WORD (L870); (ii) DROPE k-rows (L930).
- C-04 CR-350: (i) ADJUDICATION B1b-C33-D0MIN (L872); (ii) DROPE §3 valid-ff control (L932).
- C-05 CR-351: (i) ADJUDICATION B1a-C18 fresh-min (L874); (ii) DROPE §4-E2/E3/E3b (L934).
- C-06 CR-352: (i) ADJUDICATION B1a-C19 E01-new (L876); (ii) DROPE §4-E4/E5/E6 (L936).
- C-07 CR-353: (i) ADJUDICATION B1a-C23 true+1 (L878); (ii) DROPE §5-R1 comp-entry gate (L938).
- C-08 CR-354: (i) ADJUDICATION B2a-C13 fresh-3v7 (L880); (ii) DROPE §5-R2/R3/R4 (L940).
- C-09 CR-355: (i) ADJUDICATION B2b-C1 threshold-3v7 (L882); (ii) DROPE §5-R5 (L942).
- C-10 CR-356: (i) ADJUDICATION B2b-C2 chain-vs-slot (L884); (ii) DROPE §6 S4.8 verdict (L944).
- C-11 CR-357: (i) ADJUDICATION A-C19b offsets (L886); (ii) DROPE §7 U1-U5 (L946).
- C-12 CR-358: (i) ADJUDICATION A-C22 T2-effective (L888); (ii) HUFFM §0 header (L950).
- C-13 CR-359: (i) ADJUDICATION A-C23b addr-0x370 (L890); (ii) HUFFM §1 main max-bits (L952).
- C-14 CR-360: (i) ADJUDICATION A-C24 ret-offset (L892); (ii) HUFFM §1 len>10 dead code (L954).
- C-15 CR-361: (i) ADJUDICATION A-C25 copy-loops (L894); (ii) HUFFM §2 Kraft (L956).
- C-16 CR-362: (i) ADJUDICATION A-C27 HEAD-touch (L896); (ii) HUFFM §3 meta 6/7 (L958).
- C-17 CR-363: (i) ADJUDICATION A-C28 gap-coords (L898); (ii) HUFFM port-harness (L960).
- CR-364..375 ADJUDICATION-only (L902-923). No second use found. Clean.

### C-18..C-25: CR-376..383 double (C14ADJ vs TABSP/HASHM)
- C-18 CR-376: (i) C14ADJ VERDICT BOTH-PARTLY (L964); (ii) TABSP §0+§1 map (L982).
- C-19 CR-377: (i) C14ADJ pure-suffix 41 lanes (L966); (ii) TABSP §3 LUT (L984).
- C-20 CR-378: (i) C14ADJ mixed 31 lanes (L968); (ii) TABSP §3 fixed-512B (L986).
- C-21 CR-379: (i) C14ADJ encoder verdict REPEATDIST (L970); (ii) TABSP §2 shared slot (L988).
- C-22 CR-380: (i) C14ADJ AMENDMENT REPEATDIST-len (L972); (ii) TABSP §1+§4 S+slack+zero-HUFF (L990).
- C-23 CR-381: (i) C14ADJ AMENDMENT UCLOSER-stale (L974); (ii) TABSP port-harness OPEN-1..5 (L992).
- C-24 CR-382: (i) C14ADJ unresolved E/sum16-24/F-lane7 (L976); (ii) HASHM §0 walk-first (L996).
- C-25 CR-383: (i) C14ADJ (L978 — wait, see note); (ii) HASHM §0 min-match (L998).
- NOTE C-25: L978 CR-383 = C14ADJ "Unresolved needs-more" is actually L978? Recheck:
  C14ADJ rows: L964 CR-376, L966 CR-377, L968 CR-378, L970 CR-379, L972 CR-380,
  L974 CR-381, L976 CR-382, L978 CR-383. Yes. TABSP rows: L982 CR-376 … L992 CR-381.
  HASHM rows: L996 CR-382, L998 CR-383. So C-24 second use = HASHM §0 walk-first;
  C-25 second use = HASHM §0 min-match. Confirmed.

### C-26..C-32: CR-411..417 double (IDXH vs CHAIN)
- C-26 CR-411: (i) IDXH §0 host (L1062); (ii) CHAIN global 69/69 (L1090).
- C-27 CR-412: (i) IDXH §1 decode (L1064); (ii) CHAIN §a single-match (L1092).
- C-28 CR-413: (i) IDXH §1 encode (L1066); (ii) CHAIN §b chained (L1094).
- C-29 CR-414: (i) IDXH §1 sim-xcheck (L1068); (ii) CHAIN §c spill (L1096).
- C-30 CR-415: (i) IDXH §2 table bytes (L1070); (ii) CHAIN §d xblock (L1098).
- C-31 CR-416: (i) IDXH §3 decode-hist (L1072); (ii) CHAIN §e zero-length (L1100).
- C-32 CR-417: (i) IDXH §3 encode-hist (L1074); (ii) CHAIN port-harness (L1102).
- IDXH CR-418..423 unique (L1078-1086). CHAIN ends at 417. Clean.

### C-33..C-34: CR-463..464 double (COPYE vs HUF2-universal)
- C-33 CR-463: (i) COPYE totals 50/50 (L1194); (ii) HUF2 UNIVERSAL Kraft gate (L1215).
- C-34 CR-464: (i) COPYE U1 L-sweep (L1196); (ii) HUF2 port-harness (L1217).
- COPYE CR-465..471 unique (L1198-1210). Clean.

### C-35..C-39: CR-485..489 TRIPLE (CHNEM vs AM3C vs CHNEL)
- C-35 CR-485: (i) CHNEM totals 28/28 (L1253); (ii) AM3C provenance 341 cells (L1263);
  (iii) CHNEL design 2-token (L1281).
- C-36 CR-486: (i) CHNEM §A mid-C13 (L1255); (ii) AM3C mandated sweep (L1265);
  (iii) CHNEL headline 44/44 (L1283).
- C-37 CR-487: (i) CHNEM §B HUFFMAN chains (L1257); (ii) AM3C near-vs-far (L1267);
  (iii) CHNEL confirm cells (L1285).
- C-38 CR-488: (i) CHNEM §C budget (L1258); (ii) AM3C triple-contest (L1269);
  (iii) CHNEL port-harness (L1287).
- C-39 CR-489: (i) CHNEM port-harness (L1259); (ii) AM3C start-vs-mid (L1271);
  (iii) CHNEL lit_run-DOES (L1289).
- AM3C CR-490..492 unique (L1273-1277). Clean.

### Verified-clean ranges (no second use found in full read)
- CR-001..346: pending re-read confirm for 001..~299 (lines 1-758); CR-300..346 clean in-context.
- CR-364..375, CR-384..410, CR-418..462, CR-465..484, CR-490..990: unique, sequential.
- New-style sub-header CRs (924-990: L1SRCE/MINLENE/E01BE/Q1F5E/SW3QE/T1TE/R3DE/E01SRCE/
  T2TE/C9SBE/T1SRCE): unique, sequential. No collision.

### Ambiguous inbound references (numeric ref resolves to >1 row)
- AMB-1: "closes CR-417 far-cross-block OPEN limb" (CR-482/484 CHNEA, CR-485i CHNEM
  "closes CR-417 mid-C13 + HUFFMAN-chains + subblock-budget") → content = CHAIN CR-417
  (IDXH CR-417 is encode-hist, unrelated). Content-disambiguated, ID ambiguous.
- AMB-2: "AMEND CR-411 + CR-417 CHAIN lit-run-rejects limbs" (CR-488iii CHNEL) →
  explicitly tagged CHAIN. OK but ID ambiguous.
- AMB-3: "AMENDS CR-488 max-extra-37 limit" (CR-496 LITR2) → content = CHNEL CR-488iii.
  Triple-ambiguous ID. Flag.
- AMB-4: self-narrows inside ADJUDICATION (CR-372→CR-347, CR-373→CR-362, CR-374→CR-363,
  CR-375→CR-370/361) carry explicit section tags (B1b-C02 etc). Unambiguous. OK.
- AMB-5: no inbound numeric refs found in-context to CR-347..363 DROPE/HUFFM senses,
  CR-376..383 either sense, CR-463/464 either sense, CR-485..489 except AMB-3.
  (Coordinator follow-up: machine grep FINDINGS for `CR-34[7-9]`, `CR-35[0-9]`, etc.
  opensweep lane did window reads only, no grep.)
- AMB-6:CR-488iii "AMEND CR-411 + CR-417 CHAIN" also collides with CHAIN CR-411's own
  "69/69 AGREE" claim — no conflict, same row. Note only.

### Remediation design (writer task, not this lane — WRITE-ALLOW forbids FINDINGS edits)
- Renumber 2nd/3rd uses into fresh block CR-991+ in FINDINGS order; footnote at each
  1st-use row; rewrite AMB-1/AMB-3 refs with explicit section tags. Entered as GAP-01.

## (b) KICKOFF scope checklist — clause → evidenced (CR ids) or GAP
KICKOFF source: /Users/mrowlinson/Projects/LZMESH/KICKOFF-CLEANROOM.md (151 lines).
Legend: EVIDENCED (strong: 2+ independent measurements) / evidenced (single) / GAP (id).

### Deliverables
- D1 Clauses in docs/02, each exactly one provenance tag — EVIDENCED-as-staged.
  All ~990 CRs carry [MEASURED]/[SYMBOL]/[INFERRED+chain+strength] tags; Part A verdict
  per CR maps to S-clauses. Downstream transcription to 02 owned by writers. No gap here.
- D2 DERIVATION.md, same-commit updates — GAP-02 (MINOR/process). Zero CRs mention
  DERIVATION.md. Owned by coordinator/writers; flag for track-end audit.
- D3 Pass criterion: impl written only from spec decodes Apple real output —
  EVIDENCED. CR-341 (blind-build 0-forbidden-contacts), CR-342 (76-AGREE/1-narrowed/
  0-DIVERGE over 1000+ cases), CR-344/345 (ENC+DEC per-area), CR-346 (Apple-arbiter,
  zero tiebreaks needed), CR-472..479 (ENC-029 CLOSED, CR-478). Residual: single-build
  caveat on ENC29 scope (CR-478 U4) → folded into GAP-03.

### Derivation scope ("everything else is yours to derive")
- S1 semantics of two u16le (compressed header) — EVIDENCED. CR-332(HF order/counts
  = S2.5 footer), CR-348/351/353(DROPE: fo/bo gates C6/C7/R1), CR-448(C26P C7 strict
  lt), CR-482(A2 bo/fo per-cell), CR-551?/CR-553(COMPRAW fo-lt-ds gate),
  CR-608/612(COMPM enc=lit+33 fo=lit+22), CR-744?/CR-803(COMPG T2 gate),
  CR-903(E00HUFF fo math), CR-965/966(E01SRC tier-1 D-vs-fo, tier-2 outpos-vs-n),
  CR-052 (C1-C12 matrix), CR-053 (walk exact 2nd measurement), CR-096/209/212 (C7 gate),
  CR-214/215 (cursor/bo bounds), CR-224 (footer C4-C12). No open item on core semantics;
  residuals: strict-index u32 overread (CR-484), fo/litc u16 forge caps (CR-624/656).
- S2 internal structure of compressed block — EVIDENCED. CR-376..381(TABSP map/shared
  slot/LUT/Kraft), CR-376..383(C14ADJ suffix accounting), CR-435..442(HUFF2 per-block
  scope), CR-520..530(DECOV 100% codec decompiled), CR-614..621(DECO2 reject-map),
  CR-531..541(SUFLANE), CR-542..547(BOTHE order), CR-713..719(CEILS predicate),
  CR-745..750(CEILP 24/24), CR-622..627/655..660/670..675 (LITRC/E/M ceiling),
  CR-776..786(APIFM reject matrix), CR-901..906(E00HUFF), CR-907..912(Q1E),
  CR-942..948(Q1F5E 250/250 HUFFMAN verify). Residuals: OPEN-2..5 TABSP (CR-381),
  HUFF2 intra-block/suffix/REPEAT (CR-442), C14 E-decode/sum16-24 (CR-383), multi-dist
  lane wrap (CR-536) → GAP-04 cluster.
- S3 entropy-coder parameterization + transmitted tables — EVIDENCED. CR-358..363
  (HUFFM: 11-symbol meta, max-10, Kraft enforced), CR-392..399 (HUFFN: Kraft-iff-1024,
  k1/k2/k3, dummy completion), CR-457..464 (HUF2: lengths/distances/meta/max10/flat),
  CR-435..442 (HUFF2: last-wins, no carryover), CR-379(TABSP: shared slot last-wins),
  CR-901 (E00HUFF: 37 Kraft-exact tables), CR-942..947 (Q1F5E: LUT-shape closed).
  Non-fire side: CR-378 (no bucket/CDF/range/stretch), CR-426/502/524/614/615
  (zero accel/ANS ISA; HWACC Eqs), CR-377 (MSB-contiguous-LUT falsified).
  Residuals: >10-reject limb unrepresentable (CR-359/360/461 — unobservable by
  construction, correctly NO-VERDICT); meta-6/7 forced unbalanced (CR-399 U2);
  check placement early-vs-late (CR-361 U2). → GAP-05 (minor; mostly unobservable).
- S4 match + length encodings — EVIDENCED. CR-400..410 (COPYA/B 378+131 cells
  memmove-exact + C13 boundary), CR-463..471 (COPYE closes COPYB U1-U5/U7),
  CR-411..417 (CHAIN 69/69 + LEN32), CR-480..489 x3 (CHNEA/M/L), CR-493..497
  (LITR2 0..260), CR-513..519 (LITR3 rep0/sb>0/C13-after), CR-451..456 + CR-676..691
  + CR-751..762 (FRSF/FRSF2/FRSF3/FRSF4 fresh filter), CR-763..769 (DSYML ladder),
  CR-770..775 (BNDPO encoder-only), CR-505..512/692..712/874..881/959..963
  (REP slots/minima/rep3-dead), CR-929..934 (MINLENE gates), CR-949..953 (SW3QE C13
  42/42). Residuals: LEN32 lit-run side (CR-417/517 U-LEN33), rep1-3 both-esc
  (CR-547), multi-token C13/C15 ordering (CR-953/906-U1), R>260→65534 done except
  REPEAT/HUFFMAN-lit R-ceiling (CR-627/660/675-U1/U2). → GAP-06.
- S5 encoder block-splitting rule — EVIDENCED. CR-472..479 (ENC29 cliff/want), CR-837..
  866 (ENCB/SPLIT/SPLITR: budgets 16384/32768/62448, terminator, S5.4.d sum>=62480
  GLOBAL, split-machine 6/6 fresh), CR-882..895 (BUDC/B1DER: sites S01-S10, doubling,
  B1-derived-only), CR-976..990 (C9SBE/T1SRCE: TEST2 +9, INIT/RECOMP/CUTHEAD/end-gate,
  est-enc cost exact), CR-954..958/970..975 (T1TE/T2TE boundaries), CR-919..923
  (SM66E L0 split-machine), CR-607..613/628..634/720..744/801..829/867..873
  (COMPRAW chain: gate 8193, T2 formula, C(P), lattice). Residuals: lattice origin
  + m(P) map (CR-873), prefix(P) dense map (CR-819/829), overshoot predictor
  (CR-866-U2), window END 67..158 (CR-857/866-U1), HUFFMAN-lane tokdump (CR-846-U1),
  T2TE U1-U8, C9SBE U4/U6, T1SRCE U1-U5. Core rule closed; residuals are
  second-order predictors. → GAP-07.
- S6 distance representation — EVIDENCED. CR-376..383 (C14 read-write split,
  written-iff-fits), CR-531..541 (SUFLANE: large-d xblock, rep xblock, HUFFMAN suffix,
  odd-d sval≠0, LSB-first kill), CR-758..762 (FRSF4 same-sb filter), CR-763..769
  (DSYML sb8..18 formula-exact), CR-770..775 (BNDPO encoder-only + sb18..23),
  CR-874..881 (REP3S 4-slot-unused), CR-949..953 (SW3QE C13 strict d≤w),
  CR-942 (Q1F5E hash consts), CR-929 (MINLENE maxDistance filter).
  Residuals: lane>0 i≥1 (CR-541), sb24..31 / d>64M (CR-775), multi-dist lane wrap
  (CR-536), sb0-HUFFMAN (CR-536), U-sb3 ACCEPT (CR-519). → GAP-08.
- S7 reserved bits accept/ignore/reject — EVIDENCED (core). CR-333 (flags hi nibble
  ignored, T4 ACCEPT — CORRECTS S2.5.b TBC OF-03), CR-617 (flags[15:12] never read,
  masks &7 — static), CR-618 (flags-high decodes content-identical — behavioral),
  CR-332/304 (reserved modes 3..7 → Fetch -1 / decode 0), CR-621 (MUST-NOT-read
  flags[15:12]). OF-02 (bit31/MAX): CR-635..642 (MAX guard exact 2/2, ramp 4/4,
  decode 5/5). OF-04 (index_bits ≤23): CR-617 (1..23 enforced). OF-05 (max distance):
  partial — BNDPO to sb23/64M (CR-773), S3.11 field to 2^35 untested → GAP-09.
  OF-08 (hash_bits steps): NO behavioral effect found (CR-323 CORRECT toward
  no-dependence; CR-565 32K..80K identical; CR-603 OF-08 untriggered 2K-16K;
  CR-846-U4/857-U4 not hit) → GAP-10 (formula-wrong vs effect-nil, CR-323 U5).

### Method requirements
- M1 acquisition (symbolized non-PAC sim target; ~54 = bad route) — EVIDENCED.
  CR-520 (4-text identities), CR-586/662/913 (own acquisition B265/B270/host,
  UUIDs+shas), CR-006/007/008/009/010/011 (F-gates + cache-only route), CR-059/060/061/062
  (host census, 4-build census, IPSW hunt). Host-cache-worst-target lesson
  recorded (CR-503 malformed-host limitation, CR-530 U-DC3, CR-594 U1).
- M2 table attribution before disassembly — EVIDENCED. CR-521 (census, 100.00%
  tiling), CR-527 (4-tables ×3 + xrefs), CR-415 (host runtime table bytes),
  CR-002/007/014..018/026..029/032/033/060/061 (inventory + byte-compare + holds-both).
- M3 §4 failure modes + positive controls — EVIDENCED. CR-007 (F1 PASS both),
  CR-008 (F2 PASS both), CR-010 (F3 PASS), CR-059 (F3 host), CR-032 (F1/F2 a64e),
  CR-009/060 (positive controls ×1), CR-432 (tooling audit), CR-521/524 (controls
  24/24). GAP-11 VOID (closed on re-read).
- M4 static = hypothesis until codec confirms — EVIDENCED. CR-324..334 (EQUIVDIFF
  direct-vs-functional, U1-U12), CR-525/526/619 (decomp + hit-scaling live),
  CR-713..719 (CEILS static+dynamic), CR-874..881 (REP3S static+lldb),
  CR-924..934 (L1SRC/MINLENE disasm 1:1 + lldb), CR-954..990 (T1TE/R3DE/E01SRCE/
  T2TE/C9SBE/T1SRCE predictions-first + lldb).
- M5 validate vs ≥2 Apple builds — PARTIAL → GAP-03 (MAJOR, systematic).
  Covered cells: CR-585..594 (XBLD 68/68 SAME host+B265+B270), CR-661..669 (XBLD2
  36/36 SAME), CR-913..918 (XB3E 11/11 SAME), CR-414 (IDXH sim-xcheck),
  CR-528 (xdiff 4-text), CR-616 (host transfer IDENTICAL), CR-947/976..982
  (Pal==Msh 10+ sites). BUT ~60 probes carry single-build/R3.41-open residuals
  (see catalog: CR-315/357/405/410-U6/417/442/450-U?/456-U?/464-U-H2-1/471/477/
  478-U4/484/489/497/504-U-HW4-R/512/519-U-build2/530-U-DC?/536/541/547/556?/
  569-U9/575-U4/584?/594-U6/605-U11/613?/621?/627-U3/634?/642-U5/653/654/660-U3/
  669/675-U3/691/695/703/712/719?/728?/736/744/750/757/762/769/775/786/800-U7/
  808?/819?/829?/836?/845?/857?/866?/873?/881-U2/887-U6/895-U6-U8/900?/906-U7/
  912-U11/918/923?/928?/934?/941/948-U11/953/958?/963-U-05/969/975?/982?/990?).
  XBUILD series proves parity where tested; the gap is breadth, not signal.

### Working rules
- W1 scratch discipline — evidenced (process). CR-341/434/750/906/912/918/923 wall
  lines; tmp/ writes only. Track-end clean = coordinator close-out item (GAP-02 note).
- W2 Ghidra/ipsw present (Cellar) — evidenced. CR-432/523 (Ghidra 12.0.4 Cellar,
  r2ghidra installed, capstone/unicorn).
- W3 no cosmix/cosl chase — evidenced (negative). Zero CRs chase cosmix/cosl;
  CR-430/431 (sysctl/strings sweeps note Brotli owners, codec excluded).
- W4 tiebreak = observable behavior only — EVIDENCED. CR-346 (Apple-arbiter, zero
  tiebreaks needed), CR-344/345 (byte-identity convergence), CR-856..866 (naive
  budget-only port fails collapse vectors — behavior gates).

### 03 stage exit artifacts (KICKOFF: "03 gives the order")
- Stage 0 TARGETS.md — EVIDENCED (CR-520/586/662/913 + CR-006..011/059..062).
- Stage 1 table-inventory + Msh tables — EVIDENCED (CR-415/521/527 + CR-014..018/
  026..029/032/033/115..117).
- Stage 2 coder family + fired/non-fired + permutation — EVIDENCED (fired: Kraft
  exact CR-361/392..399/457..464/901/947; non-fired: CR-378/426/502/524/614/615;
  permutation: 11-symbol meta CR-358, group-bitmap CR-358/361). Minor: §6.6-6.9
  non-fire checklist consolidation → GAP-05 note.
- Stage 3 dispatch + copy-loops + cursor + scratch dumps — EVIDENCED (CR-360/361/
  326..329/400..410/463..471/376..381/378-forward-reader).
- Stage 4 SETTLED/OPEN clauses — EVIDENCED (FINDINGS itself; OPEN list = this sweep).
- Stage 5 second-build diff + holds-on-both — PARTIAL → GAP-03 (same as M5).
- Stage 6 divergence list vs port behavior — EVIDENCED (CR-341..346 + CR-478 closure).

## (a) OPEN / U-item / unresolved / deferred catalog (CR id + one-line + section)
Sections in FINDINGS order. Suffix: [RESOLVED→CR-xxx] = closed downstream in FINDINGS;
[STILL-OPEN] = no downstream closure found. Collision senses tagged i/ii/iii.

### GHIDRADEC Stage-1 SEMANTICS (L759-770)
- CR-300 OPEN F1 flush-const ground; no Part A counterpart. [STILL-OPEN]
- CR-301 OPEN Huffman count0/len0 guard behavior (expect -1 or 0 TBD). [STILL-OPEN]
- CR-302 OPEN EncodeIO-ret→mode mapping 0/1/2. [STILL-OPEN]
- CR-303 OPEN Flush x1 clamp + x2-x5 loop-carried values. [STILL-OPEN]
- CR-304 OPEN Fetch F1-x2 origin + reserved-mode (3..7) reject dynamic. [STILL-OPEN]
- CR-305 OPEN A1-x3 single origin + mode-pack addrs + EncodeIO→Append ret correlate. [STILL-OPEN]

### ENCNULL (L772-792)
- CR-306/307/308/311 clean (CONFIRM/CORRECT, no residuals).
- CR-309 OPEN crash-probability mechanism per U7 (E09 onebyte SIGBUS/silent-zeroing). [STILL-OPEN]
- CR-310 OPEN clobbered-src anatomy (U4) + write sequence (U3). [STILL-OPEN]
- CR-312 OPEN decode byte layout per U5. [STILL-OPEN]
- CR-313 OPEN NULL-path allocation mechanics per U1. [STILL-OPEN]
- CR-314 OPEN heap damage past 8KB guard (U2) + overflow sequence (U3). [STILL-OPEN]
- CR-315 OPEN zeroing mechanism + crash prob (U7) + second build (U6/R3.41). [STILL-OPEN]

### L9DIFF (L794-810)
- CR-316/317/320 clean.
- CR-318 OPEN +1len3 per U1 (p-len2 finder floor unknown, never-observed). [STILL-OPEN]
- CR-319 OPEN L5 threshold below +3 (U2 blind) + cost formula + +2 (U6). [STILL-OPEN]
- CR-321 OPEN s3 chain-walk-vs-head proof per U3 (single instance 1/2914). [STILL-OPEN]
- CR-322 OPEN +16384 cause (lazy-chooser state INFERRED-weak). [STILL-OPEN]
- CR-323 OPEN S5.7.d wrong-vs-nil per U5 + growth mechanism per U4. [STILL-OPEN]

### EQUIVDIFF (L812-834)
- CR-324 OPEN lane-writer init vs S3.3/S5.6 (impl ground). [STILL-OPEN]
- CR-325 OPEN flush-compaction sum value (no Part A clause). [STILL-OPEN]
- CR-326 OPEN tail/clamp split (16B-loop vs CLIT-memcpy). [STILL-OPEN]
- CR-327 OPEN T-use/T1-mapping + T1/T2/T3 values (U11) + C9B loop-body audit (U4). [STILL-OPEN]
- CR-328 OPEN U1 (C3A/C6A A-side + discriminator) + U2 (C4 direct) + U3 (C8 tails + split). [STILL-OPEN]
- CR-329 OPEN overlap UB + in-place src==dst (U8) + CLIT bl-target. [STILL-OPEN]
- CR-330 OPEN U5 (extras 1/2/3/6 direct) + U10-sim (full-22 bounds audit). [STILL-OPEN]
- CR-331 OPEN V1 purpose + E+0x90 overwrite PC (U6) + V2/V3 purposes. [STILL-OPEN]
- CR-332 OPEN ret-to-mode + reserved-reject + x1-clamp + x2-x5 + F1-x2 + A1-x3 + x4-pack/w5 (U7). [STILL-OPEN]
- CR-333 clean (CONFIRM S2.7/S3.13/S2.8/S2.4/S2.1/S4.5/S4.6/S2.5.b; CORRECT OF-03→ignore).
- CR-334 OPEN U1-U12 direct-shape residuals (none blocks EQUIV). [STILL-OPEN]

### LAZYPEN (L836-848)
- CR-335 OPEN true-Kstar below floor per Q1b. [STILL-OPEN]
- CR-336 OPEN plus2-rep literal per Q2. [STILL-OPEN]
- CR-337 OPEN gate closed-form per Q1a. [STILL-OPEN]
- CR-338 OPEN COLD-1 LIST>2000 + COLD-2 hot-extent/hole-edges/reentry + Q1a O0-grid. [STILL-OPEN]
- CR-339 OPEN step5-vs-6-ORDER (fresh-only vs rep-only untested). [STILL-OPEN]
- CR-340 OPEN bwd-ext-7/39 + L9-full-search-at-plus1 + Q1a/Q1b/Q2-rep/OPEN-1/COLD-1-2/tie-break. [STILL-OPEN]

### DIVERGENCE Stage-6 (L850-862)
- CR-341 OPEN method ground (no Part A clause). [STILL-OPEN/record]
- CR-342 clean (76-AGREE/1-narrowed/0-DIVERGE).
- CR-343 OPEN ENC-029 dst-fit quirk (NARROWED-UNRESOLVED sole-open). [RESOLVED→CR-478]
- CR-344/345 clean (ENC/DEC convergence).
- CR-346 OPEN tiebreak-rule ground (no Part A clause). [STILL-OPEN/record]

### ADJUDICATION (L864-923) [senses i]
- CR-347i/348i/349i/351i/352i/353i/354i/355i/356i clean (CONFIRM/CORRECT verdicts).
- CR-350i OPEN 16383 hash-step retest w/ ALPHA corpus. [STILL-OPEN]
- CR-357i/359i/360i/365i/366i/367i/368i/369i/370i OPEN structure/impl/prov ground, no Part A counterpart. [STILL-OPEN/record]
- CR-358i OPEN x23 distribution (liveness settled, D2 redundant). [STILL-OPEN]
- CR-361i loop inventory settled (extends CR-023). [CLOSED w/ note]
- CR-362i HEAD-written settled P2. [CLOSED]
- CR-363i OPEN coords non-portable (mechanism settled). [STILL-OPEN]
- CR-364i OPEN substream identity (tail grammar settled). [STILL-OPEN]
- CR-371i end-state values settled. [CLOSED]
- CR-372i OPEN S5.3-step4 absolute phrasing (N-C02 crafted +1..+4B probe design). [STILL-OPEN]
- CR-373i OPEN V3/LN untouched exact reference (N-C27 owner-lane rerun). [STILL-OPEN]
- CR-374i OPEN P2 perm relocation same-corpus search (N-P2O4). [STILL-OPEN]
- CR-375i OPEN sim-absolute PCs (N-SD-sim, no simctl-run). [STILL-OPEN]

### DROPE (L924-946) [senses ii]
- CR-347ii OPEN 6-vs-4 count (§0 claimed 6 tabulated 4). [STILL-OPEN]
- CR-348ii/349ii/350ii/351ii/352ii/354ii/355ii/356ii clean (CONFIRM/CORRECT R1-R5/C7/S4.8).
- CR-353ii OPEN R1 mechanism C7-vs-1B-lookahead (U1, footer-corruption discriminator). [STILL-OPEN]
- CR-357ii OPEN U1-U5 (R1-mech, raw pos-advance, boundary-exact RAW, trailing-garbage, 2nd build). [STILL-OPEN]

### HUFFM (L948-962) [senses ii]
- CR-358ii clean (CONFIRM S2/S3.3/S3.8/11-meta; CORRECT 4-bit/16-meta).
- CR-359ii OPEN S3.7.a >10-reject limb (11..15 UNREPRESENTABLE, NO VERDICT). [STILL-OPEN/unobservable]
- CR-360ii OPEN rejection-branch presence/mechanism per U1 (lldb mem-patch or SYMBOL). [STILL-OPEN]
- CR-361ii OPEN check placement early-vs-late per U2. [STILL-OPEN]
- CR-362ii clean (meta 6/7 ACCEPT; CORRECT decoder-meta≤5-check).
- CR-363ii OPEN >10-reject + U2 placement + U3 stale-carryover (+U4 pad no-impact). [STILL-OPEN]

### C14ADJ (L962-978) [senses i]
- CR-376i..382i clean (read-write split settled, amendments fenced).
- CR-383i OPEN E-decode + sum16/24-omit + F-lane7 + tolerance-forge + 2nd build + framing 32 checks. [STILL-OPEN]

### TABSP (L980-992) [senses ii]
- CR-376ii/377ii/378ii/379ii clean (map/LUT/Kraft/shared-slot settled).
- CR-380ii OPEN slack purpose (carries OPEN-1). [STILL-OPEN]
- CR-381ii OPEN-1 slack + OPEN-2 non-lit maxlen<10 + OPEN-3 build-order + OPEN-4 multi-lifetime + OPEN-5 suffix-footprint. [STILL-OPEN]

### HASHM (L994-1014)
- CR-382ii/383ii clean (walk/min-match-3 measured).
- CR-384 OPEN hash-key width per U4. [STILL-OPEN]
- CR-385 OPEN exact hash/slot fn per U4. [PARTIAL→CR-942 consts; slot/insert closed CR-943]
- CR-386 OPEN head-miss mechanism per U1. [STILL-OPEN]
- CR-387 OPEN truncation/slot fn per U4. [PARTIAL→CR-942/943]
- CR-388 OPEN lottery odds per U5. [STILL-OPEN]
- CR-389 OPEN exact odds per U5. [STILL-OPEN]
- CR-390 clean (taxonomy CONFIRM).
- CR-391 OPEN U1-U7 (head-miss, short-query≤16, N>64, hash/slot, odds, dist-values, tail-clamp). [PARTIAL→U4 via CR-942/943]

### HUFFN (L1016-1032)
- CR-392..398 clean (Kraft-iff-1024 all shapes, k1..k8, over/under, dummy, tokens, edges).
- CR-399 OPEN U1-U5 (len/dist degenerate, meta6-7 unbalanced, max10-vs-11 closed-by-construction, 0-only codes, enc-floors-decoder-ignores). [STILL-OPEN]

### COPYA (L1034-1046)
- CR-400..404 clean (378/378 memmove-exact, L1 unencodable, controls, edges).
- CR-405 OPEN slice-exterior (suffix≠0, lit_run>0+match, len-extra-0xFF L≥262, d>32 L>64, 2nd build). [PARTIAL→suffix/lit_run/d16M closed CR-463..471/531..541]

### COPYB (L1048-1058)
- CR-406..409 clean (131/131, d-sweep, C13 boundary, fingerprint).
- CR-410 OPEN U1-U8. [RESOLVED→CR-463..471 for U1-U5+U7; U6 recorded-caveat CR-469; U8 encoder-direction STILL-OPEN]

### IDXH (L1060-1086) [senses i]
- CR-411i/412i/413i/415i/416i/417i/422i OPEN ground records (host/desc/hist/layout). [STILL-OPEN/record]
- CR-414i OPEN cross-build ground (R3.41 support). [STILL-OPEN/record]
- CR-418 clean (L5/L9 disjoint paths CONFIRM).
- CR-419 OPEN WHY-16 semantic per TBL D4 (liveness settled). [STILL-OPEN]
- CR-420 clean (T2 ge8 NEVER).
- CR-421 OPEN index-range ground w/ U1-U3-U5 caveats. [PARTIAL→CR-643..654: U1/U2 CONFIRM, U4 cause, U5 STRENGTHEN; U3 EXTEND→CLOSED CR-832]
- CR-423 OPEN U1-U5 per IDXHIST. [PARTIAL same as CR-421]

### CHAIN (L1088-1102) [senses ii]
- CR-411ii OPEN clamp + LEN32 limbs as port MUSTs. [STILL-OPEN]
- CR-412ii/413ii/414ii/415ii clean (no cap to 16M/128, spill clamp, xblock C13).
- CR-416ii OPEN LEN32 u32 cap as port MUST (2^32-1 ACCEPT / 2^32 REJECT). [STILL-OPEN]
- CR-417ii OPEN far-xblock + HUFFMAN-chains + lit-overflow + mid-C13 + subblock + 2nd-build + scratch-stress.
  [PARTIAL→far-xblock CR-482; mid-C13/HUFFMAN/subblock CR-485i..489i; lit-overflow partial CR-494..519]

### HWACC (L1104-1126)
- CR-424..433 OPEN new ground records (no-accel 7 legs). [STILL-OPEN/record]
- CR-434 OPEN U-HW1..U-HW5. [RESOLVED→CR-498..504; residuals U-HW1-R/U-HW2-R/U-HW4-R in CR-504]

### HUFF2 (L1128-1144)
- CR-435..441 clean (last-wins, kraft-reject, wrong-table, ABA-reload, after-raw).
- CR-442 OPEN intra-block 2nd-HUFF + suffix-bits + REPEAT-after-HUFF + reserved + selectors + 2nd-build + errcodes. [STILL-OPEN]

### C26P (L1146-1162)
- CR-443 OPEN E01-beats mechanism per C26P-U5. [STILL-OPEN]
- CR-444/445/447/448/449 clean (cliff/staging/T=1/C7/degenerates).
- CR-446 OPEN overshoot-past-ret new ground + trigger rule (U2) + large-output content (U1-minor). [STILL-OPEN]
- CR-450 OPEN U1/U2/U4/U5 (overshoot content/trigger, NULL-ptr rules, E01-mech). U3 RECORDED-not-open; U6 VOID. [STILL-OPEN]

### FRSF (L1164-1176)
- CR-451/452/454/455 clean (fresh-3, grid 384/384, L5=L9, lazy defer/take).
- CR-453 OPEN profitability-gate new ground (byte-negative emission, no Part A clause). [STILL-OPEN]
- CR-456 OPEN U1-U7. [PARTIAL→U3 closed CR-512; U4 closed CR-683; rest STILL-OPEN]

### HUF2 (L1178-1190) + HUF2-universal (L1214-1217) [CR-463/464 senses ii]
- CR-457..462 clean (U1 lengths/distances, U2 meta_max, max10, flat).
- CR-461 OPEN 11/12 unrepresentable (same status HUFFMAX U1). [STILL-OPEN/unobservable]
- CR-463ii clean (UNIVERSAL Kraft-1024 verdict).
- CR-464ii OPEN U-H2-1..U-H2-5 (2nd build, UNCraftABLE-arithmetic, ≠0-suffix, tok/suffix interplay, CONSISTENCY heads). [STILL-OPEN]

### COPYE (L1192-1210) [CR-463/464 senses i]
- CR-463i..468i/470i clean (closes CR-410 U1-U5+U7).
- CR-469i OPEN CR-410-U6 recorded-with-caveat (single-build holds-on-both). [STILL-OPEN]
- CR-471i unresolved: 2nd build, hand-HUFFMAN headers, ≠0 suffix, d>2^24, L2/L3 edge, lane interleave dc>1, small-L C6 reject-side. [PARTIAL→≠0-suffix/d-large closed CR-531..541]

### ENC29 (L1219-1236)
- CR-472/473/474/476 clean (cliff universal, want table, staging, two-call).
- CR-475 OPEN overshoot origin per Unresolved-2 (src-tail3/c0/n-4 + 9B variants). [STILL-OPEN]
- CR-477 OPEN NULL crash-mechanism paradox (U1) + 0xE00 + 2nd-build. [STILL-OPEN]
- CR-478 OPEN U1-U5 (NULL paradox, overwrite origin, 0xE00, single-build, 16-inputs mismatch). ENC-029 CLOSED for scope. [STILL-OPEN residuals]
- CR-479 port MUSTs; OPEN single-build + 0xE00 + paradox + origin. [STILL-OPEN]

### CHNEA (L1237-1247)
- CR-480/481/482/483 clean (far xblock 5/5 ACCEPT-EXACT d16..4096).
- CR-484 OPEN ≠0-suffix + d>4096 + rep1-3 + HUFFMAN-dist + raw-restore + reserved + 2nd-build + strict-index.
  [PARTIAL→≠0-suffix CR-541; d>4096 CR-532; rep1-3 CR-533; HUFFMAN-dist CR-534; raw-restore/reserved/2nd-build/strict-index STILL-OPEN]

### CHNEM (L1249-1259) [senses i]
- CR-485i/486i/487i/488i clean (mid-C13 AFTER-lit, HUFFMAN chains 12/12, budget encoder-only).
- CR-489i OPEN dist>8 + HUFFMAN-general + 3-chain + reserved + 2nd-build. [STILL-OPEN]

### AM3C (L1261-1277) [senses ii]
- CR-485ii..490ii clean (341/341, no-fresh-L≥9, near-wins, triple-min, start=mid, neutrality).
- CR-491ii OPEN finder mechanism + Q1-skip rule. [PARTIAL→existence CLOSED CR-595/605; exact rule OPEN CR-605]
- CR-492ii OPEN U1-U9. [PARTIAL→U5 closed CR-512; U6 closed CR-574; U7 closed CR-547; U8 NARROWED CR-556; U1-existence closed CR-595]

### CHNEL (L1279-1289) [senses iii]
- CR-485iii/486iii/487iii clean (R0..40 ACCEPT, no gate).
- CR-488iii OPEN 2to32 limb (max extra 37 here). [STILL-OPEN]
- CR-489iii OPEN U1-U4. [PARTIAL→U1 closed CR-496 (R→260); U3 closed CR-514; U4 closed CR-515/516; U2 2nd-build STILL-OPEN]

### LITR2 (L1291-1301)
- CR-493/494/495/496 clean (13/13 R41..260 incl ff+u32 long; no-gate 0..260).
- CR-497 OPEN LITR2-U1..U5 (R>260 → closed CR-625/657 ceiling 62815/62816; big-cap; 2nd-build; full-content → closed CR-622+; parity) + CHNEL-U3/U4 (closed). [PARTIAL→U2/U3/U5 STILL-OPEN]

### HWAC2 (L1303-1317)
- CR-498/499/500/501/502 clean (U-HW1..U-HW4 CLOSED).
- CR-503 OPEN limitation (ipsw reliance; 2nd symbolized 27.0 build needs device IPSW). [STILL-OPEN]
- CR-504 residuals U-HW1-R (trigger unknown) + U-HW2-R (8M uptick) + U-HW4-R (2nd 27.0 build). [STILL-OPEN]

### REPS (L1319-1335)
- CR-505/506/508/510/511 measured (rep1/2 MIN4, fresh-3, decoder L2, levels spot).
- CR-507 OPEN rep3-ever at other Dt. [RESOLVED→CR-692 Dt8/12/28 + CR-704..712 + CR-874..881 + CR-959..963 (never)]
- CR-508 OPEN rep0-L2 isolated re-probe. [RESOLVED→CR-698]
- CR-509 OPEN exact 0v1 + 1v2. [RESOLVED→CR-693/694]
- CR-511 OPEN full L1/L9 ladders (spot-only). [STILL-OPEN]
- CR-512 unresolved carried. [PARTIAL→rep0/rep3/ties/HUFFMAN closed CR-692..703; CONSISTENCY heads + single-host STILL-OPEN]

### LITR3 (L1337-1351)
- CR-513/514/515/516/518 clean (U3 rep0 5/5, U4 C13-after rule, C13 straddle).
- CR-517 OPEN LEN33+ escape side (U-LEN33, L33/L34 unprobed). [STILL-OPEN]
- CR-519 OPEN U-sb3 + U-CHNEM + U-LEN33 + U-U4L16 + U-rep13 + U-build2 + U-dirty. [STILL-OPEN]

### DECOV (L1353-1375)
- CR-520/521/522/523 OPEN prov/impl/method ground records. [STILL-OPEN/record]
- CR-524 clean (zero-accel-ISA word-level; CORRECT otool-blindness F-DC1).
- CR-525 OPEN new ground otherwise (decomp rollup 28). [STILL-OPEN/record]
- CR-526 OPEN impl ground (7-missed-routines named). [STILL-OPEN/record]
- CR-527 OPEN exact-sizes U-DC4 (rep_distance8/maxDistance upper bounds). [STILL-OPEN]
- CR-528/529 clean (xdiff scalar-class; decomp 100% CLOSED).
- CR-530 OPEN U-DC1..U-DC5. [PARTIAL→U-DC1/2/3 closed CR-614..618; U-DC4/U-DC5 STILL-OPEN]

### SUFLB (L1377-1389)
- CR-531/532/533/534/535 clean (12/12: large-d xblock, rep xblock, HUFFMAN suffix 0-and-1).
- CR-536 OPEN multi-dist lane wrap (9+ dists) + sb0-HUFFMAN + ib tails (§c scope). [STILL-OPEN]

### SUFLA (L1391-1401)
- CR-537/538/539/540 clean (sval 1/5/61, LSB-kill, C13-after equality).
- CR-541 OPEN lane>0 (i≥1 untested) + even-d + HUFFMAN-dist + 2nd-build (+odd-d label). [PARTIAL→HUFFMAN-dist closed CR-534; rest STILL-OPEN]

### BOTHE (L1403-1415)
- CR-542..546 clean (lit-first 14/14, ff combos, new_dist, edges; closes CR-492-U7).
- CR-547 unresolved: multi-token both-esc + HUFFMAN-mode order + cursor-exhaustion precedence + 2nd-build + rep1-3 both-esc + sb>8 lanes. [STILL-OPEN]

### COMPR (L1418-1435)
- CR-548 clean (215 encodes method).
- CR-549 OPEN 300B pos-flip (NOT reproduced). [SUPERSEDED→threshold @38B CR-553/554 + COMPT non-monotonic]
- CR-550 OPEN size-threshold location. [RESOLVED→CR-553 38/39 e05 + 273/274 e00; refined CR-577 5-flip]
- CR-551 OPEN sea-threshold interaction. [PARTIAL→CR-611 suffix-tracks, CR-720..728 poison]
- CR-552/553/554 clean (level splits, thresholds, flicker lists).
- CR-555 mechanism: OPEN exact per-pos attribution (unresolved-2). [PARTIAL→CR-608..613/720..728]
- CR-556 unresolved 1..5. [PARTIAL→COMPT/COMPM/COMPV/COMPP/COMPX/COMPCH/COMPG/COMPM2/COMPF/COMPL]

### ENCP (L1437-1463)
- CR-557 OPEN invalid-timing-zero new ground. [STILL-OPEN]
- CR-558 OPEN per-level-sha table new ground. [STILL-OPEN/record]
- CR-559 OPEN scratch-delta-widths hint-only. [STILL-OPEN]
- CR-560 OPEN L9-vs-L5 divergence map new ground. [STILL-OPEN]
- CR-561 OPEN S5.8-constants per U1. [STILL-OPEN]
- CR-562 OPEN per-byte-anatomy new ground (no Part A timing clause). [STILL-OPEN/record]
- CR-563 OPEN knees/overheads new ground. [STILL-OPEN/record]
- CR-564 OPEN rep-slots per U4/U5. [RESOLVED→REPS/MINLENE]
- CR-565 OPEN U2 (masked p+1) + U3 (p+2) + U4 (backext) + U10 (Q1 identity). [STILL-OPEN]
- CR-566 OPEN hash-width/fn/cap exact per U5. [RESOLVED→CR-942 consts + CR-943 stride/insert]
- CR-567 OPEN threading new ground. [STILL-OPEN/record]
- CR-568 port MUSTs; OPEN lazy-constants per U1. [STILL-OPEN]
- CR-569 OPEN U1-U10 per ENCPERF. [PARTIAL→U4/U5 via REPS/CR-942; rest STILL-OPEN]

### LANEP (L1465-1477)
- CR-570/571/572 OPEN phenomenon/mechanism ground records. [STILL-OPEN/record]
- CR-573/574 clean (writer-quirk verdict; closes AM3C-U6; port MUSTs + hazard).
- CR-575 OPEN U1-U5 (PADDING trigger, AM3C-U6 exact cells, static routine, single-build, ib/maxlen/batch). Symbol-zero 60/60 2nd ground. [STILL-OPEN]

### COMPT (L1479-1497)
- CR-576 clean (557 encodes, repro).
- CR-577 OPEN 41/47 hole trigger (mechanism clause). [RESOLVED→CR-607..613 + CR-721 3-mer; rule REFUTED CR-733 → CHAOS CR-742]
- CR-578 OPEN exact per-pos trigger (salt-and-pepper ill-posed). [PARTIAL→CR-610/611 + COMPP/COMPCH chaos verdict]
- CR-579 clean (hysteresis NONE).
- CR-580 OPEN COPY pos-dependence trigger. [STILL-OPEN]
- CR-581 clean (level splits, e09=e05).
- CR-582 OPEN lazy trigger + RAW-attempt size. [PARTIAL→CR-607..613/720..744]
- CR-583 OPEN t3-mode trigger at 53/59. [PARTIAL→CR-610 T3 case + CR-721..728]
- CR-584 OPEN U1-U6. [PARTIAL→U1/U4 via COMPP; U2/U3/U5/U6 STILL-OPEN]

### XBLD (L1499-1519)
- CR-585/586 OPEN method/prov ground records. [STILL-OPEN/record]
- CR-587..593 clean (Kraft/copy/cliff/bothesc/litrun/census/scratch holds-on-both).
- CR-594 OPEN U1-U6 (sim-cache bytes, host-nexexec, reject attribution, E00-106B, E01=E05=E09 split, other-verdicts single-build). [STILL-OPEN]

### Q1F (L1521-1545)
- CR-595/596 clean (take/skip reproduced, seed-insensitive).
- CR-597 OPEN S5.7.c hash-count/width exact. [RESOLVED→CR-942]
- CR-598 OPEN exact widths + hash family (U1). [RESOLVED→CR-942]
- CR-599 OPEN exact cap model (U2). [STILL-OPEN]
- CR-600 OPEN exact probes/chain (ENCPERF U5 stands). [PARTIAL→CR-942/943 single-probe/insert-at-visited]
- CR-601 OPEN tie-break beyond periodic (U4). [STILL-OPEN]
- CR-602 OPEN absolute-input identity (U5). [RESOLVED→CR-946 CLOSED-negative]
- CR-603 OPEN band formula (U3). [STILL-OPEN]
- CR-604 OPEN exact fns/predicate per CR-605. [PARTIAL→fns closed CR-942; predicate OPEN]
- CR-605 OPEN U1-U11. [PARTIAL→U1/U5/U8/U9 closed (CR-942/946/947/547); U11 TERMINAL-OPEN other-lane CR-948; rest STILL-OPEN]
- CR-606 port MUSTs; OPEN single-build caveat R3.41. [STILL-OPEN]

### COMPM (L1547-1561)
- CR-607 OPEN exact hash-state trigger per U1. [RESOLVED-as-3-mer CR-721; rule REFUTED CR-733; CHAOS CR-742]
- CR-608 clean (299 cells, left-7 baseline, T3 +7B case).
- CR-609 OPEN gate exact form per U2. [STILL-OPEN]
- CR-610 OPEN left-1..8 distribution (U5) + T3 trigger (U4). [PARTIAL→T3 via CR-721..728]
- CR-611 OPEN exact trigger per U1. [SAME as CR-607]
- CR-612 OPEN gate exact form + RAW-attempt size (U2/U3). [STILL-OPEN]
- CR-613 OPEN U1-U5. [PARTIAL→U1/U4 via COMPP; U2/U3/U5 STILL-OPEN]

### DECO2 (L1563-1579)
- CR-614/615 OPEN new ground otherwise (U-DC1 6-legged closure). [STILL-OPEN/record]
- CR-616 clean (U-DC2 CLOSED, host transfer).
- CR-617 OPEN flags-high-ignored new ground. [STILL-OPEN/record]
- CR-618 clean (U-DC3 37/38; CORRECT S4.5 forged-size DOWN/UP).
- CR-619/620 clean (7-missed all LIVE; headline 100% CLOSED).
- CR-621 OPEN Q-DC2-1 (tree/enclen 391-vs-446 asymmetry) + Q-DC2-2 (F-DC2-2 spec query) + residuals (no-AMX-assembler, 270sim-never-acquired). [STILL-OPEN]

### LITRC (L1581-1593)
- CR-622 OPEN method ground. [STILL-OPEN/record]
- CR-623 clean (R→4096 ACCEPT, no u8/u12 gate).
- CR-624 OPEN decoder verdict R65535+ (u16-capped forge). [STILL-OPEN/unforgeable-single-block]
- CR-625 clean (ceiling 62815/62816 FOUND).
- CR-626 OPEN layout alternatives + non-RAW modes. [STILL-OPEN]
- CR-627 OPEN U1-U7 (REPEAT/HUFFMAN ceiling, big-cap, 2nd-build, layout-alt, R65535+ multi-block, ret0 code, R1000000 moot). [STILL-OPEN]

### COMPV (L1595-1609)
- CR-628 OPEN model-v1 truth per score (15/18 exact). [PARTIAL→v2 pos-baseline CR-632/633]
- CR-629 OPEN pos-baseline per forensics. [PARTIAL→CR-632 left12 vs left7]
- CR-630/631 clean (A01-A12 + C01-C03 all HIT).
- CR-632 OPEN left(P) function. [STILL-OPEN]
- CR-633 OPEN hash-state bit. [STILL-OPEN]
- CR-634 OPEN U1-U6 (left(P), B01/B02 attempt, poison-vs-left, gate form, left upper bound, e00 COMP). [STILL-OPEN]

### MAXSZ (L1611-1627)
- CR-635..641 clean (env, ramp, MAX edge exact, decode 5/5, cliffs 18/18, E09 census, MUSTs).
- CR-642 OPEN U1-U5 (MAX+1 non-zeros, forged-ds caps, E01<E05 gap, multi-block giants, single-build). [STILL-OPEN]

### IDXH2 (L1629-1653)
- CR-643 clean (method CORRECT; closes IDXHIST-U1).
- CR-644/645 clean (U1/U2 CONFIRM; T4-1-max-5→6-live-rare CORRECT).
- CR-646 EXTEND U3 (n=15+18, new 5/7/12); OPEN full 1..15 at B. [RESOLVED→CR-832]
- CR-647/648/649 clean (U4 cause FOUND; U5 STRENGTHEN; T1-T3 slices).
- CR-650 OPEN guard-3 edge (no PC/mapping; S5.8.3 unknown site). [STILL-OPEN]
- CR-651 clean (w-in-8 floor candidate).
- CR-652 OPEN T4-3/6 + T4-5/5-6 rare-or-capped (needs CR-834 follow-up). [STILL-OPEN]
- CR-653 OPEN provenance; single-build caveat holds (R3.41). [STILL-OPEN]
- CR-654 OPEN U3-full/U5-strict/Num3/T4-rare/sim. [PARTIAL→U3-full closed CR-832; rest STILL-OPEN]

### LITRE (L1655-1667)
- CR-655 OPEN method ground. [STILL-OPEN/record]
- CR-656 OPEN decoder verdict R65535+ single-block (multi-block per U5). [STILL-OPEN]
- CR-657 clean (Pal edge 62816 single+ multi-confirm).
- CR-658 clean (heatsink-ramps used-method).
- CR-659 MUSTs (bbc MUST-not-emit R≥62816; port cap 65534/62816).
- CR-660 OPEN U1-U6. [STILL-OPEN]

### XBLD2 (L1669-1687)
- CR-661/662 OPEN method/prov ground records. [STILL-OPEN/record]
- CR-663/664/665 clean (budget-doubling, split-machine, terminator holds-on-all-3).
- CR-666 OPEN knees new ground (holds-on-all-3). [STILL-OPEN/record]
- CR-667 OPEN threading new ground (holds-on-all-3). [STILL-OPEN/record]
- CR-668 port MUSTs (3 lax only; budget gates strict).
- CR-669 OPEN U1-U5 (ENCPERF inputs un-acquired, b270 cache bytes, timing informal, E01 unprobed, sampler single-shot). [STILL-OPEN]

### LITRM (L1689-1701)
- CR-670 clean (9 cells, w=litc exact 5/5, borderline ACCEPT).
- CR-671 OPEN ds ceiling above 67833 (U1). [STILL-OPEN]
- CR-672/673/674 clean (71341 cross-mid ACCEPT, 72365 ACCEPT, MUSTs).
- CR-675 OPEN U1-U6 (ds ceiling, REPEAT/HUFFMAN, 2nd-build, layout-alt, 1tok-supplement, ret0/oversize). [STILL-OPEN]

### FRSF2 (L1703-1735)
- CR-676 OPEN L6+ mechanism (no edges ≤2M). [RESOLVED→CR-752 no-edges to 2^30]
- CR-677 OPEN L6+ upper bound beyond 2M. [EXTENDED→CR-752/773 to 2^26/2^30]
- CR-679 OPEN smooth cost model (d64-gap1-take +48 unfitted). [STILL-OPEN]
- CR-680 OPEN finder selection mechanism. [STILL-OPEN]
- CR-681/683/684/685/686/687/688/689/690 clean (rep shape, U4 lane, min6 slots, L0/L1 rules).
- CR-682 OPEN rep3-ever other placements. [RESOLVED→CR-692/704..712/874..881/959..963 (never)]
- CR-678 OPEN L8 anomaly mechanism (puzzling high-priority). [STILL-OPEN]
- CR-691 OPEN U2/U5/U6/U7 + finder mechanism. [STILL-OPEN]

### REP3D (L1737-1745)
- CR-692 clean (rep3 never Dt8/12/28).
- CR-693/694 clean (0v1 strict +1, 1v2 strict +2).
- CR-695 unresolved carried. [PARTIAL→rep3-L9+/ties/rep0L2/HUFFMAN closed CR-696..712; levels/2nd-build STILL-OPEN]

### REPM (L1747-1763)
- CR-696 OPEN method ground otherwise. [STILL-OPEN/record]
- CR-697/698/699/700/702 clean (rep3-never HUFFMAN 48, rep0-L2 take, rep1/2 +1, rep3-never-shadow).
- CR-701 OPEN rep3 L>8 in HUFFMAN (shadow-setup blocked-visibility). [STILL-OPEN]
- CR-703 unresolved: rep3-L>8-HUFFMAN + E00/E01/E09-in-HUFFMAN + tie-full-rule + dist-HUFFMAN-isolated. [STILL-OPEN]

### REP3N (L1765-1783)
- CR-704 OPEN HUFFMAN-block sweep (RAW-only here). [PARTIAL→CR-696..703 RAW-shade; full-HUFFMAN STILL-OPEN]
- CR-705/706/707/708/711 clean (never L4..32/never-shadow/never-highslot/short-only/L2-degenerate).
- CR-709 OPEN L2/L3 D8/28 distinct C6-ok craft (MINOR, 0x110 craft blocked). [STILL-OPEN]
- CR-710 OPEN method ground otherwise. [STILL-OPEN/record]
- CR-712 OPEN all (HUFFMAN sweep, L0, L2/L3 craft, term-clamp, D8-first-L12 ghost). [STILL-OPEN]

### CEILS (L1785-1799)
- CR-713 clean (walk-determinism).
- CR-714 OPEN Part A mechanism (no pred clause). [STILL-OPEN]
- CR-715 OPEN impl ground (fo-margin dr/dc 32/33). [STILL-OPEN]
- CR-716 OPEN exact carve order. [RESOLVED→CR-718]
- CR-717/718 clean (MODE counts 18/18; pred EXACT same-block 2/2).
- CR-719 OPEN U1-U4 (0xb7/0x11 compares, Pal 65407 boundary, signed-vs-hs, misaligned-scratch). [STILL-OPEN]

### COMPP (L1801-1819)
- CR-720 OPEN method ground. [STILL-OPEN/record]
- CR-721 clean (3-mer rule, resolves COMPRAW3-U1). [RULE REFUTED→CR-733; CHAOS→CR-742]
- CR-722 OPEN lazy-take mechanism per CR-723. [PARTIAL→U1/U2]
- CR-723 clean (U1/U2 CLOSED toward both-TRIVIAL+suffixed-null).
- CR-724 OPEN trigger-phasing mechanism (%6). [STILL-OPEN]
- CR-725 OPEN %6 phasing + l0-band mechanism. [STILL-OPEN]
- CR-726 clean (U3/U5 CLOSED toward insufficiency/position).
- CR-727 OPEN %6 phasing mechanism. [STILL-OPEN]
- CR-728 OPEN U1-U5. [PARTIAL→U1/U2 via COMPX/COMPCH; U3/U4/U5 carried CR-736/744]

### COMPX (L1821-1837)
- CR-729/730 OPEN method/candidate-inventory ground. [STILL-OPEN/record]
- CR-731 clean (R1 DEAD + R3/R4/R5 %6 refuted; CHAOS-lean).
- CR-732 OPEN score ground (C9-TITAN sole survivor). [STILL-OPEN]
- CR-733 S3.9.c min9 scope STAYS OPEN (single-case take). [STILL-OPEN]
- CR-734 clean (R1 DEAD, T2-slate STOP).
- CR-735 OPEN trigger-difference mechanism. [STILL-OPEN]
- CR-736 OPEN U1-U4 (take trigger, short-hash widths, T2 formula, multi-candidate takes). [PARTIAL→widths closed CR-942/943]

### COMPCH (L1839-1855)
- CR-737 trigger OPEN per CR-742. [PARTIAL→finder-shape closed CR-942/943]
- CR-738 clean (K1/K2 take-rates CHAOS-consistent).
- CR-739 OPEN short-hash selection mechanism. [PARTIAL→widths closed CR-942; selection OPEN]
- CR-740/741 clean (C9-TITAN DEAD; S5.7 gate SHAPE-KNOWN/FORM-UNKNOWN).
- CR-742 OPEN S5.7.d sizing + S5.8 cost formula (UNPROVEN). [PARTIAL→consts CR-942; full-cost OPEN]
- CR-743 OPEN hash-widths/costs exact per CR-744. [PARTIAL→widths closed CR-942]
- CR-744 OPEN U1-U5. [PARTIAL→U1 widths closed CR-942/943; rest STILL-OPEN]

### CEILP (L1857-1869)
- CR-745 OPEN method ground otherwise. [STILL-OPEN/record]
- CR-746..749 clean (24/24 pred, C13-off-X, Q1-vs-bc, MUSTs).
- CR-750 OPEN U1-U4 (count-crossing L, dc0-rep0, Pal/signed/scratch inherited, suffix sb>0). [STILL-OPEN]

### FRSF3 (L1871-1885)
- CR-751 OPEN method ground. [STILL-OPEN/record]
- CR-752 clean (no edges to 2^30; closes CR-676/677).
- CR-753/754 clean (U2/U7 reject-sides; U5/U6 shaped).
- CR-755 OPEN H1-at-L8 (coincidence-consistent unconfirmed). [STILL-OPEN]
- CR-756 OPEN L3 small-d economics (no-take needle-in-haystack). [STILL-OPEN]
- CR-757 OPEN 1G-to-max + filter-mechanism + L3-economics + cross-build. [PARTIAL→filter-mech closed CR-929; rest STILL-OPEN]

### FRSF4 (L1887-1897)
- CR-758..761 clean (U1-subU1/U2 Msh==Pal, sb8..11 ladder, dr-position).
- CR-762 OPEN marginal-cost + L6-high + cross-build + 1 P-variant (bar-cap). [STILL-OPEN]

### DSYML (L1899-1913)
- CR-763 OPEN method ground otherwise. [STILL-OPEN/record]
- CR-764 OPEN suf-value-0-only caveat. [STILL-OPEN]
- CR-765/766/767 clean (sb8..18 formula-exact, U1-subU1/subU2 closes, free-u35 DSYMLP).
- CR-768 OPEN sb-step edges direct probe (55/63/71 cells untested). [STILL-OPEN]
- CR-769 unresolved (sb edges, ≠0 suf, Huff widths, E00/01/09, single-build). [STILL-OPEN]

### BNDPO (L1915-1927)
- CR-770 OPEN method ground. [STILL-OPEN/record]
- CR-771/772/773/774 clean (unbounded L6+ to 2^26, sb18..23 @64M, MshDilate, MUSTs).
- CR-775 unresolved (sym>64M, ≠0-suf, Huff widths, L3/L4 freshfrac2, single-build, E00/01/09, OVER-clamp, scalar-MshFilter, filter-consts).
  [PARTIAL→filter-consts READ CR-929/933; MshFilter partially MINLENE]

### APIFM (L1929-1951)
- CR-776 OPEN method ground. [STILL-OPEN/record]
- CR-777 clean (22/22 reject matrix).
- CR-778 OPEN A3-vs-pre-replay isolation + A4-C3-vs-C17 order + empty-src row. [STILL-OPEN]
- CR-779 OPEN ds0-ambiguity (FUNDAMENTAL: cannot isolate dst[0] write). [STILL-OPEN]
- CR-780 OPEN beyond-ds-untouched explicit clause. [STILL-OPEN]
- CR-781 clean (STAGE0 row verdict).
- CR-782 OPEN NULL/zero-arg codes + errno-untouched contract. [STILL-OPEN]
- CR-783 OPEN staged-write/tag00-patch contract + patch trigger. [STILL-OPEN]
- CR-784 OPEN encode-NULL rule (18/18 all-0 EXCEPT levels). [STILL-OPEN]
- CR-785 MUSTs. CR-786 unresolved (A3, A4-order, ds0, inert-bit, tag00-trigger, Pal-26.5, errno/thread). [STILL-OPEN]

### ENCP3 (L1953-1981)
- CR-787 OPEN single-build R3.41 U7. [STILL-OPEN]
- CR-788 OPEN S5.8-step7 p+2-rep0 U9. [STILL-OPEN]
- CR-789 OPEN rep penalties/backext/39B U2. [STILL-OPEN]
- CR-790 OPEN rep-vs-new +4/+8 boundaries, backext 0..8, long 35..45 U2. [STILL-OPEN]
- CR-791 OPEN L0/L1 bound U11 (S3.9.c review). [RESOLVED→L1-min6 CR-686/687/897; L0-no-match CR-686/904]
- CR-792 OPEN hash/chain/evict U1. [RESOLVED→CR-942/943]
- CR-793 OPEN U1 hash/chain/evict + S5.7.d size-steps. [PARTIAL→U1 closed; steps OPEN]
- CR-794 OPEN U10 dual-independent. [STILL-OPEN]
- CR-795 OPEN per-row port byte-vectors CR-800. [STILL-OPEN]
- CR-796 OPEN OTHER-class mechanism per-row. [STILL-OPEN]
- CR-797/798 clean (INVALID-call consistency; E05 3x divergence trio).
- CR-799 OPEN 49-vs-38 count discrepancy. [STILL-OPEN]
- CR-800 OPEN U1/U2/U3/U9/U10/U11/L0/L1/U4/U5/U6/U7/U12. [PARTIAL→U1/U11 via CR-942/L1SRC]

### COMPG (L1983-1999)
- CR-801 OPEN method ground. [STILL-OPEN/record]
- CR-802..806 clean (gate 8193 exact, bit-cost, T2 exact, tails, MUSTs).
- CR-807 OPEN S-mod-10 gating mechanism + boundary-41 scope. [STILL-OPEN]
- CR-808 unresolved (S-mod-10 map, general gate other TOTALs, take rate, boundary-41). [STILL-OPEN]

### COMPM2 (L2001-2023)
- CR-809/810 OPEN method/TOTAL-general-null ground. [STILL-OPEN/record]
- CR-811 clean (C(P) INDEPENDENT-of-TOTAL, two-seg).
- CR-812 OPEN intercept ground (C(P) affine per-cut). [STILL-OPEN]
- CR-813/814/815/817 clean (gate exact, seed CASE/TAKE, log-growth, MUSTs).
- CR-816 OPEN prefix(P) function (1/1/3/7/12/12/9 non-monotonic). [STILL-OPEN]
- CR-818 OPEN domain edges (P0..10/P7000, TOTAL≠16K, E00). [STILL-OPEN]
- CR-819 unresolved (prefix(P) dense-map, P0..10 onset, RAW-attempt, E00-S, TOTAL-32K/64K, C(P) seeds). [STILL-OPEN]

### COMPF (L2025-2045)
- CR-820/821 OPEN method/intercept ground. [STILL-OPEN/record]
- CR-822..825/827 clean (BIT-cost, N6+N7, per-cut formula, N7-complete, MUSTs).
- CR-826 OPEN prefix sea mechanism (1..17 pseudorandom high-P). [STILL-OPEN]
- CR-828 OPEN domain edges (P6945+/other-P/E00/COMPRAW3). [STILL-OPEN]
- CR-829 unresolved (prefix sea, P+prefix ln7 edge, E00-COMP thresh, TOTAL-general, P7000-pre17, fallback exact-compare). [STILL-OPEN]

### IDXH3 (L2047-2061)
- CR-830 OPEN new ground otherwise (formal open U3 pending). [RESOLVED-same-artifact→CR-832]
- CR-831 OPEN full 1..15 pending sweep. [RESOLVED→CR-832]
- CR-832 clean (U3 FULL-CLOSED).
- CR-833 OPEN D E05/E09 A-site dists not collected. [STILL-OPEN]
- CR-834 OPEN B trigger mechanism + index derivation (correlational). [STILL-OPEN]
- CR-835 OPEN procedural ground. [STILL-OPEN/record]
- CR-836 unresolved (D A-site, B trigger, index derivation). [STILL-OPEN]

### ENCB (L2063-2083)
- CR-837 clean (encoder-margin verdict, 20 INPUTS).
- CR-838 OPEN S5.4d threshold per U2. [RESOLVED→CR-852 sum≥62480]
- CR-839/840/841 clean (want-TeX, E00-186, split-pay boundary).
- CR-842 OPEN S5.4d trigger (max sum below 62480). [RESOLVED→CR-852 boundary-pair]
- CR-843 OPEN threshold value + token caps. [PARTIAL→threshold closed; caps OPEN U1-CR-895]
- CR-844/845 clean (worst078 STOP; MUSTs + feature-vector).
- CR-846 OPEN U1-U5. [PARTIAL→U2 threshold closed; U1 tokdump/U3/U4/U5 STILL-OPEN]

### SPLIT (L2085-2121)
- CR-847 OPEN exact-threshold generality (single-seed). [ADDRESSED→CR-858..866 fresh family 6/6]
- CR-848 clean (S5.4a-c CONFIRMED exact).
- CR-849 S5.4.d firing. [RESOLVED→CR-852 GLOBAL 62480]
- CR-850 clean (terminator-2 verdict).
- CR-851 clean (halve-model DEAD).
- CR-852/853/854/855/856 clean (GLOBAL, arcade, split-machine, engine-fingerprint).
- CR-857 OPEN U1-U6. [PARTIAL→U3 token-caps STILL-OPEN CR-895-U1; U-end/65186/HUFFMAN/non-final-neg STILL-OPEN]

### SPLITR (L2123-2141)
- CR-858 OPEN method ground. [STILL-OPEN/record]
- CR-859/860/861/862/864/865 clean (replication, intervals, doubled-states, overshoot).
- CR-863 U1 bounded (window end 67/109/158, comment-only). [STILL-OPEN]
- CR-866 OPEN U1-U8 (window END, overshoot predictor, T3-2B-divergence, HUFFMAN-undumped, tot65186, term-2, non-final-neg, tail COMPRAW). [STILL-OPEN]

### COMPL (L2143-2157)
- CR-867 OPEN method ground. [STILL-OPEN/record]
- CR-868/869 clean (CORRECT TABLE-ONLY→LATTICE; per-cut affine 49/49).
- CR-870 OPEN lattice-joints new ground. [STILL-OPEN]
- CR-871 OPEN multi-block beyond 16K. [STILL-OPEN]
- CR-872 OPEN lattice-origin mechanism. [STILL-OPEN]
- CR-873 unresolved (lattice origin, m(P) map, P2958 glitch, B1-m, P5000-m, replay overrun, TOTAL-32K/64K, E00-thresh, E09-beyond). [STILL-OPEN]

### REP3S (L2159-2175)
- CR-874 WHY-3-checks = OPINION/speculation (rationale unknown). [STILL-OPEN]
- CR-875 OPEN Part A aux slots (encoder-private). [STILL-OPEN/record]
- CR-876/877/879 clean (falls-into-rep3-dead site, rep3-dead static, c10-reuse).
- CR-878 OPEN Part A slot3-in-save (encoder-private). [STILL-OPEN/record]
- CR-880 OPEN silent-watchpoint mechanism per U1 (invariant fits 2 hypotheses). [STILL-OPEN]
- CR-881 OPEN U1-U5 (watchpoint mech, Pal-26.5, WHY-3-checks, host-L0-region, sibling-quote). [STILL-OPEN]

### BUDC (L2177-2189)
- CR-882 clean (sites S01-S10 CONFIRM).
- CR-883 OPEN impl ground (zero-iter quirk other-E05-block absent). [STILL-OPEN]
- CR-884 OPEN remaining-40 rationale per U2. [STILL-OPEN]
- CR-885/886 clean (B00 doubling Msh==Pal; best-effort red-team).
- CR-887 OPEN U1-U6 (stop-eq-litpos, 40-gate rationale, 0xd0-init, host-resolve, overshoot+2..59, 26.5-consts). [STILL-OPEN]

### B1DER (L2191-2207)
- CR-888 clean (E05-first edge exact).
- CR-889 OPEN control-flow beyond values (opaque derivation). [STILL-OPEN]
- CR-890 clean (E01-first edge exact).
- CR-891 OPEN cross-build ground otherwise. [STILL-OPEN/record]
- CR-892 clean (fresh-22 gate + hits-scaling T/P2/P10/E00-verdicts).
- CR-893 OPEN host-0x8000-census per U7. [STILL-OPEN]
- CR-894 OPEN 40-gate taken-case (U2) + match-path +5-newdist (U5). [STILL-OPEN]
- CR-895 OPEN U1-U8 (token-caps 0x4000 fail-side, 40-gate-taken, ov2-census, host-census/symbol-fallback, newdist-cost, dyn-trace, other-build consts, hits-scaling). [STILL-OPEN]

### L1FASTBE (L2209-2219)
- CR-896 OPEN L1/L5 parse-rule limbs (min6 slots measured; rule unmapped). [RESOLVED→CR-924..928]
- CR-897 clean (min6 slots; CORRECT rep0-min4).
- CR-898 OPEN L5-take mechanism (U1 non-monotonic + decoy-enable). [STILL-OPEN]
- CR-899 OPEN U1/U3-U6. [PARTIAL→U2 7B-vs-minlen RESOLVED CR-924/928 (no minlen, skip-parity + 6B hash); rest STILL-OPEN]
- CR-900 OPEN U1-U7 (L1/L5 minlen, site, E00-186, hash-region, E01, 6B-vs-7B, mod-pattern). [PARTIAL→minlen/hash-region via CR-924..928]

### E00HUFFE (L2221-2233)
- CR-901..905 clean (37 tables replay-exact, counts 61-63, payload, boundary, MUSTs).
- CR-906 OPEN U1-U7 (multi-token C15, first-token leniency, C13 bounds, upper match-len, inputs>1MB, E00 byte-identity, 2nd build). [STILL-OPEN]

### Q1E (L2235-2247)
- CR-907 OPEN (5,4)/(6,5)/(7,6) octet-cell design (NO probe MD on-disk). [STILL-OPEN]
- CR-908 OPEN formula per Q1E-U3. [STILL-OPEN]
- CR-909 OPEN exact-widths/caps per Q1E-U1/U2. [PARTIAL→widths closed CR-942; caps OPEN]
- CR-910 OPEN subsequent-regime + tie-proof per Q1E-U4/U5. [STILL-OPEN]
- CR-911 clean (no Q1E-forensic Part A clause).
- CR-912 OPEN U1-U11 + Q1E-OPEN (a) octet cells (b) (6,5)-window exactness + FINDER-HASH-EXACT rule (c) q2q1split verdict — NO probe MD. [PARTIAL→widths via CR-942]

### XB3E (L2249-2261)
- CR-913 OPEN arm64e-ramdisk-static per U4 (never acquired). [STILL-OPEN]
- CR-914 OPEN tie-mechanism per U2. [STILL-OPEN]
- CR-915 OPEN L3-bound-bracket per U1. [RESOLVED→CR-929/933/676/677 filter bounds]
- CR-916 clean (LL stride CLOSED).
- CR-917 clean XO-PLACE + OPEN U-XO1..U-XO5 (MUST-NOT-read textual addrs). [STILL-OPEN]
- CR-918 OPEN U1-U5 (Hold-List sparse, retro-3rd congruence, E01-slot asymmetric, ramdisk never-acquired, port-lane rerun). [STILL-OPEN]

### SM66E (L2263-2273)
- CR-919 OPEN measurement per SM66E-(b). [RESOLVED→CR-920 6/6 CONFIRM]
- CR-920/921 clean (T1-stop, E05 consts cross-Msh-consistency).
- CR-922 OPEN U3-U8+N1. [PARTIAL→lc-257/258-resolves closed CR-979/982-U3; rest STILL-OPEN]
- CR-923 OPEN U3-U8+N1 (lc257/258, rem≤39 cap, final≠full fringe, L9-scan, HUFFMAN-contents, S5.3-step4-site, N1 lane-padding). [PARTIAL→U3 via CR-979/982]

### L1SRCE (L2275-2312)
- CR-924..928 clean (L1 = 6B hash + skip-parity, no minlen; S5.7c/d REWRITE verdicts). No OPEN.

### MINLENE (L2314-2361)
- CR-929..934 clean (filter gates pinned, short-hash params, ternary sites). No OPEN.

### E01BE (L2362-2434)
- CR-935 multi-H symbol decode NOT implemented (H#1+ approximate; no claim). [STILL-OPEN]
- CR-936/937/939 clean (C1/C2/N1, T1/T2, E01-CROSSLINK).
- CR-938 1M-text untested (predict same, OPEN). [STILL-OPEN]
- CR-940 S5.3-step-3/4 rewrite OPEN (E01 footprint evidence for owner lane). [STILL-OPEN]
- CR-941 OPEN carried (multi-H decode, E01 tok/len caps, E01-1M-text, hash-step sizes, estimator formula, fresh-22 gate, S5.5-test3-vs-4, E01-vs-E05/09, inputs>1M, 2nd build). [STILL-OPEN]

### Q1F5E (L2436-2484)
- CR-942..947 clean (hash consts VERIFIED, stride/insert, U4-CLOSED-dynamic, U5-CLOSED-negative, U8/U11-sub CLOSED).
- CR-948 OPEN carried: U11 cross-build (TERMINAL-OPEN other lane); U4-otherP lldb; U6-short +8/cost (MUST port-guess — DIVERGENCE RISK); 9x-u32 init-code trace; D00 residual unprobed; U10 closed-form NOTE only. [STILL-OPEN]

### SW3QE (L2486-2522)
- CR-949..952 clean (42/42 + 2/2 C13 strict d≤w; AM3C-mismatch arbitrated).
- CR-953 OPEN carried: multi-token w accumulation; C13-vs-C15/C16 ordering; 2nd-build rerun. [STILL-OPEN]

### T1TE (L2524-2566)
- CR-954..957 clean (T1 existence/position/±30spend/non-monotonic locate + verify).
- CR-958 OPEN U1-U8. [PARTIAL→U1 T10-vs-T9 closed CR-987 (T10=ov1); U6-T2 closed CR-967..975; rest STILL-OPEN]

### R3DE (L2568-2607)
- CR-959..962 clean (rep-bound structural-fallthrough, skew-locked, hierarchical micro-path, Pal-verified).
- CR-963 OPEN U-01..U-06 (rep-bound insn → closed CR-877 structural-fallthrough; micro-path toks; e00-site; suffix/u32 paths; 2nd-build; r2-unused). [PARTIAL]

### E01SRCE (L2610-2655)
- CR-964..968 clean (head-tier/tier1-D, budget-triple, T1-head-cells, T2-lock).
- CR-969 OPEN carried: L1/L5/L9 parse bodies (lazy-cost host unmapped); [state,#0x30] purpose; E00-0xC0 host byte-shape; 2nd-build; S5.5-test-4 + rollback; inputs>1M; E05/E09 unprobed. [STILL-OPEN]

### T2TE (L2656-2701)
- CR-970/971 clean (T2 existence/lock, host-verified).
- CR-972 threshold in (61,70] (U2 single-byte threshold). [STILL-OPEN]
- CR-973 H0 maybe L0-derived (record, no chase). [STILL-OPEN/record]
- CR-974 U3 avg-match puzzle OPEN. [STILL-OPEN]
- CR-975 OPEN U1-U8 (cap reachability, trail threshold, U3-puzzle, T1-n~9456 + 9-rule-at-T1, hash_bits steps, L0/L1/L9 B-chains, text corpus, v2 closed). [STILL-OPEN]

### C9SBE (L2703-2766)
- CR-976..981 clean (MUSTs, T1=9 TEST2, T1-lock 361/361, T2 refutable, Pal-Msh IDENTICAL).
- CR-982 OPEN U4 (rem>39 AND max≥0x4000 dynamic) + U6 (L9-scan T4-size) + token-tail rejoin + C6/footer/Append Msh addrs + dead-0x100 rationale. [STILL-OPEN]

### T1SRCE (L2768-2810)
- CR-983..989 clean (head/exact/TEST2/+9/INIT/RECOMP/CUTHEAD/end-gate).
- CR-990 OPEN U1-U5 (caps-FAIL side, 39-gate rationale, lazy internals, L9 dynamic, Pal/Msh deltas cosmetic). [STILL-OPEN]

### EARLY SECTIONS (L1-758, CR-001..299) — re-read in 60-line windows
Collision check: CR-001..299 unique sequential, zero gaps, zero dups. Clean.

### Stage 0 + blackbox probe (L17-112, CR-001..013) + OPEN-001..007 rows (L116-124)
- CR-001/003/006/007/008/009/010/011/012/013 clean (settled Stage-0 ground; F1/F2/PAC PASS;
  cache-only route; 03 §2.5 prediction falsified recorded).
- CR-002 OPEN table bytes/width/count → Q-004. [RESOLVED→CR-014..018 + CR-026..029 + CR-032/033]
- CR-004 OPEN bitstream equivalence Pal↔Msh (NOT established). [RESOLVED→CR-160..165]
- CR-005 OPEN rep_distance 16B-each pending Stage 1 (gated Q-004). [RESOLVED→CR-014/015]
- OPEN-001 (Q-004 table inventory) → closed CR-014..018 + CR-026..029. [CLOSED]
- OPEN-002 (Q-005 entropy verdict) → closed CR-019 + CR-020/021/114 + HUFF*. [CLOSED]
- OPEN-003 (Q-006 dynamic structure) → closed CR-022..025 + CR-110..114. [CLOSED]
- OPEN-004 (Q-007 bitstream clauses) → Stage-4 program CR-040..990. [CLOSED-substantially; residuals = this sweep]
- OPEN-005 (Q-008 cross-validation) → closed CR-026..035 + CR-060..062 + CR-160..165. [CLOSED]
- OPEN-006 (Q-009 apple-doc) → closed CR-036..039. [CLOSED]
- OPEN-007 (Q-010 container remeasurement) → closed CR-040..062+. [CLOSED]

### VERDICT1/2/3, LENGTHS (L134-158, CR-014..025)
- CR-014 OPEN distance/length-table clauses pending Stage-3 read-width. [RESOLVED→CR-116/117]
- CR-015 OPEN T3 true-size needs read-width. [RESOLVED→CR-117]
- CR-016/017 OPEN pending read-width. [RESOLVED→CR-116/117 (T2 refined EFFECTIVE 8B)]
- CR-018 OPEN window/bound semantics (CORRECT scalar). [PARTIAL→CR-108 C13-relative + CR-116 T4 + CR-929 table READ]
- CR-019 OPEN S3.7-S3.8 static family NONE (R3.28 bars clause). [RESOLVED-dynamic→CR-020/021/114 + HUFFM/HUFFN/HUF2]
- CR-020 OPEN surviving-table substream identity. [RESOLVED→CR-168 LAST-HUFFMAN]
- CR-021 OPEN surviving-table substream. [RESOLVED→CR-168]
- CR-022 OPEN S3.4-S3.6/S4.2 bitstream verdicts (structure settled). [CLOSED by Stage-4 program]
- CR-023 OPEN Part A verdicts (loop inventory settled). [CLOSED→CR-361 + COPYA/B/E behavioral]
- CR-024 OPEN Part A (forward direction settled). [CLOSED]
- CR-025 OPEN HUFFMAN_SCRATCH identity. [RESOLVED→CR-168/169 2576B]

### DIFF, VERDICT5B, DOCFACTS (L160-188, CR-026..039)
- CR-026 OPEN bitstream equivalence. [RESOLVED→CR-160..165]
- CR-027/028 OPEN pending read-width. [RESOLVED→CR-116/117]
- CR-029 OPEN window/bound semantics. [PARTIAL→CR-108/929]
- CR-030 clean (Rav rep16 SAME 27.0 / absent 26.5; shared-design corroboration).
- CR-031 OPEN layout interpretations UNPROVEN (needs sweeps + read-width + §6.5 xcheck). [RESOLVED→CR-019 + CR-116/117]
- CR-032/033/034 clean (H1-H10 HOLDS BOTH; D1-D5 platform-expected; R3.41 static DONE).
- CR-035 OPEN bitstream holds-on-both. [RESOLVED→CR-160..165]
- CR-036 OPEN OF-02 4GB-vs-2GiB-1 discrepancy. [RESOLVED→CR-217/219 MAX exact; prose discrepancy CONFIRMED]
- CR-037 OPEN undersized-destination partial-prefix (prose encode-only). [RESOLVED→CR-095/130]
- CR-038 OPEN level grammar S5.7.b. [RESOLVED→CR-042 no-level-field]
- CR-039 OPEN U2 LZFSE-source exhausted (needs wall exception or local copy). [STILL-OPEN/record; sibling-context, out of LZMESH scope]

### LEVELS, BUDGET, RESBITS (L190-216, CR-040..052)
- CR-040/041/042/043/044 clean (selectors, scratch, grammar-invariance, monotonicity-CORRECT, E00-literals).
- CR-045 OPEN parser internals (rep0-2B, lazy, hash 2^18/2^21) untested. [RESOLVED→CR-192/193/196 + CR-924..948]
- CR-046/047 clean (53K-CORRECT, budgets-CONFIRM).
- CR-048 OPEN L9 hash-size. [RESOLVED→CR-195/196 steps + formula]
- CR-049 OPEN S5.4c stop/caps + S5.4d threshold + first-block +1. [PARTIAL→S5.4d CLOSED CR-852; caps OPEN CR-895-U1; +1 → S4.1 CR-290]
- CR-050 clean (hi-IGNORED 80/80, modes-REJECTED 180/180; OF-03→ignore).
- CR-051 OPEN raw bit31 mechanism U1. [PARTIAL→CR-132 guard-before-copy + CR-217/218 boundary EXACT]
- CR-052 OPEN C9-C12 enforcement + Ctok U6 + C17-C21 shape + P1-big U3 + alpha64-P1 U4. [PARTIAL→C17-C21 CLOSED CR-255..260; forged CLOSED CR-078/088 incl U3/U4 regimes; C9-C12 enforcement upper-bound residual minor]

### RESULTS, CURVES, CENSUS, BUILDS (L218-238, CR-053..062)
- CR-053/054 clean (walk second measurement; mixed/degenerates).
- CR-055 OPEN min-match mechanism per RESULTS U1 (MINMATCH_EFFECTIVE 14 this context). [RESOLVED→CR-144..151 + CR-179]
- CR-056 OPEN bound/table semantics + per-D thresholds U5. [RESOLVED→CR-107/108 + CR-148 tiers]
- CR-057 OPEN S3.7-S3.8 family + A4→8 reversal U1. [PARTIAL→family CLOSED dynamic; A4→8 reversal STILL-OPEN minor curve anomaly]
- CR-058 OPEN level grammar + family (+U2 block-separation, U3 single-build, U5 N>256KB). [PARTIAL→grammar/family CLOSED; U5 PARTIAL→CR-107/108 scale probes; U3 → GAP-03]
- CR-059 clean (host census second measurement; 03 §4.3 CORRECT 79→81).
- CR-060 OPEN extraction-54 per CENSUS U1. [STILL-OPEN/record; host route bad by design]
- CR-061 OPEN table-identity across arch per BUILDS U1. [RESOLVED→CR-027..029 + CR-032/033]
- CR-062 OPEN U1 byte-identity #1-vs-#1b + U2 host-extraction survival (U3 CLOSED, U4 superseded). [U1 RESOLVED→CR-032/033; U2 record-only]

### GRAMMAR (L240-252, CR-063..068)
- CR-063 clean (S3.9 CONFIRM; missing directs INFERRED → covered downstream CR-141/145/505).
- CR-064/066 clean (S3.9.a/b/d, S3.10 CONFIRM).
- CR-065 OPEN fresh<9 mechanism (scope CORRECTED level-dependent). [RESOLVED→CR-137/150 look-ahead gate]
- CR-067 OPEN S3.10.a (no forging) + S3.10.b wording (artifact truncated). [S3.10.a RESOLVED→CR-248/249; wording SUPERSEDED→CR-248..251]
- CR-068 OPEN S3.11-S3.12 entire (no evidence in grammar artifact). [RESOLVED→successors CR-139..143 + CR-156..159 + CR-241/245]

### LANES, REPLAY (L254-278, CR-069..080)
- CR-069/072/073 clean (index formula, substream order, header CONFIRM).
- CR-070 OPEN S3.3.a ib 0/24+ + ib 2,3,14-23. [RESOLVED→CR-197/198/201 + CR-617]
- CR-071 OPEN batching 40/16 (unobservable). [RESOLVED→CR-237/238 live EXACT]
- CR-074 OPEN S3.7.a boundary (max10 never emitted; decoder>10 untested). [CARRIED→CR-203/359/360/461 unrepresentable-limb]
- CR-075/079 clean (S4.1, overlap + rep-persist CONFIRM).
- CR-076 OPEN C13 zero-half (unreachable; formula min d=1). [STILL-OPEN/unobservable-by-construction; correctly open]
- CR-077 OPEN C21 mechanism. [RESOLVED→CR-258 dedicated]
- CR-078 OPEN S4.5 forged true+1 discrepancy. [RESOLVED→CR-088 4-regime]
- CR-080 clean (clamp CONFIRM + bonus ground; single-build + RAW/REPEAT-only caveats → GAP-03).

### FALLBACK, XCODEC, MODESEL (L280-302, CR-081..091)
- CR-081/082/083 clean (C6-trigger CORRECT, dst-fit + ff-quirk, step-4 CORRECT).
- CR-084 OPEN small-lit non-escape terminator. [PARTIAL→CR-137/145/258]
- CR-085 OPEN S3.12.c parser restore + slots1-3 + S5.4.d + pos1. [PARTIAL→slots CLOSED CR-139/141; S5.4.d CLOSED CR-852; restore STILL-OPEN CR-484-limb; pos1 PARTIAL CR-290]
- CR-086/088 clean (XCODEC instance + 4-regime CORRECT).
- CR-087 OPEN S4.7.a 2nd clause (LZFSE-accepts-ZLIB NOT REPRODUCED; needs G1 corpus or retract). [STILL-OPEN minor; sibling-codec, out of LZMESH scope]
- CR-089 clean (Tests1-3 CONFIRM; single-3..21 INFERRED-holds → PARTIAL CR-247).
- CR-090 OPEN S5.5.b rollback (indistinguishable). [PARTIAL→CR-097..099 + CR-159 + CR-266; symbol-stale residual minor]
- CR-091 OPEN S3.2.d table-reuse + S3.2.e + S3.7.a gt10. [table-reuse RESOLVED→CR-247 + CR-435..441; S3.2.e RESOLVED→CR-207/208; gt10 carried-unobservable]

### TERM, PADDING, S313 (L304-328, CR-092..103)
- CR-092/094/095 clean (loop-exit refined, exact-cap quirk, undersized CONFIRM).
- CR-093 OPEN longer-trails U5. [RESOLVED→CR-263 CLOSED to 1024B]
- CR-096 OPEN mid-bitstream fail order U1. [PARTIAL→CR-268 NARROWED; full matrix OPEN]
- CR-097/098 clean (pad-zeros CORRECT refined; suffix single-1; settled-via-CR-266/C14ADJ read/write split).
- CR-099 OPEN symbol-pad 13+2 exceptions + rollback residue. [STILL-OPEN minor residual]
- CR-100 OPEN ib 0-3-6-14-23 + upper-23. [RESOLVED→CR-197/198/201 + CR-617]
- CR-101 OPEN lanes1-7 order + single-symbol-HUFFMAN + codelen-start. [ALL RESOLVED→CR-239 + CR-071/089 + CR-174]
- CR-102 clean (S3.13 78/78 CONFIRM).
- CR-103 OPEN U1-U14. [ALL CLOSED downstream except U1 single-build → GAP-03: U2→CR-139..143; U3→CR-063/064; U4→CR-066/248/249; U5→HUFF*; U6→CR-156..159; U7→CR-079/295; U8→CR-075; U9→CR-050; U10→CR-052/255..261; U11→CR-025/166..170; U12→CR-047/277/278; U13→CR-086..088/132; U14→CR-056/107/108]

### HASHSIZE, DISTMAX, SIMDYN (L330-352, CR-104..114)
- CR-104 CORRECT toward no-dependence (S5.7.d UNPROVEN, evidence-against at E05). [SCOPE-REFINED→CR-195/196: dependence L9-only across steps; E05 stable stands. Tension settled; re-examined CR-323-U5 → GAP-10]
- CR-105 OPEN clamp values moot. [RESOLVED→CR-195/196 steps + sizes]
- CR-106 OPEN S5.3s4 exact condition + tail-merge generality. [s4 RESOLVED→CR-180/181; tail-merge PARTIAL→CR-857/866 window-END]
- CR-107 OPEN OF-05 encoder cutoff (no cutoff below 40M L9). [PARTIAL→CR-773 sb18..23 @64M; cutoff shape → GAP-09]
- CR-108 clean (C13 relative exact; CORRECT absolute-max).
- CR-109 OPEN S3.11 range new ground + U3 k≥29 indistinguishable + U4 single-build. [range CLOSED (0-31 parses); U3 STILL-OPEN/unobservable-by-construction; U4 → GAP-03]
- CR-110 clean (sim dispatch structure ground).
- CR-111 OPEN loop roles + A1k-off1 site (inventory settled). [PARTIAL→CR-290..296 SEMANTICS INFERRED roles; token-aligned behavioral closed; off1 residual minor]
- CR-112 OPEN cursor identity (x11 weak; forward settled). [STILL-OPEN minor/record; superseded CR-378 forward-reader behavioral]
- CR-113 OPEN HUFFMAN-SCRATCH identity. [RESOLVED→CR-168]
- CR-114 OPEN substream identity + fast-LUT + grammar + hash-sizing + A1k-off1 + phase-identity. [substream/LUT/grammar/hash CLOSED→CR-168/stage-4/CR-195-196-942; off1/phase minor residuals]

### TBL, POISON2, CODEDIFF (L354-374, CR-115..124)
- CR-115/116 clean (zero-tbl; const-loads + scalar consumers; second measurement CR-281/284).
- CR-117 OPEN WHY-16 + D1-D5. [D1 PARTIAL→CR-416/417/646/832 behavioral distributions; D2/D3 STILL-OPEN minor (static-dynamic bridge); D4 WHY-16 STILL-OPEN→CR-419; D5 Rav out-of-scope]
- CR-118 OPEN HEAD 0-11 discrepancy. [RESOLVED→CR-362 HEAD-written settled P2]
- CR-119 OPEN HEAD/shift + tail-perm relocation. [HEAD → CR-362; shift = corpus-diff record; perm → CR-374 N-P2O4 STILL-OPEN minor]
- CR-120 OPEN table-identity U1. [RESOLVED→CR-027..029 + CR-032/033]
- CR-121 OPEN D1 decode-carve Δ48B boundary semantics per U4. [PARTIAL→Msh side CLOSED CR-166..170; Pal-side delta → CR-719-U2 STILL-OPEN]
- CR-122 OPEN D2 encode-carve +0x20×4 per U5. [STILL-OPEN minor; encoder-memory, not bitstream]
- CR-123 OPEN vectorization vs S5 behavior (D3/D4). [CLOSED-behavioral→CR-163 23/23; mechanism = INFERRED compiler effect]
- CR-124 OPEN U1-U7. [U1 RESOLVED; U2 subsumed CR-300 STILL-OPEN-ground; U3 STILL-OPEN minor (guard proof); U4 PARTIAL (see CR-121); U5 STILL-OPEN (see CR-122); U6 record; U7 mitigated-record]

### FUZZ, APIEDGE, LAZY (L376-404, CR-125..138)
- CR-125/127/128/130/131/133 clean (sweep scale; ladders; overlap/align; lazy framing).
- CR-126 OPEN len-same pad/unused per-case. [PARTIAL→CR-097/098 pad semantics; per-case residual minor]
- CR-129 OPEN API-contract new ground (NULL matrix). [CARRIED→CR-782 + GAP-12 API cluster]
- CR-132 OPEN 1B-cause + R-4101-residue + far-overlap + garbage>100 + tiny-threshold + scratch-wrong-size + SIGBUS-x86 + multi-large + thread-safety. [1B-cause → CR-443 STILL-OPEN; scratch-wrong-size RESOLVED→CR-308 unsafe; rest minor/unscoped residuals]
- CR-134 OPEN S5.8-step2 7-cap + immediate-take (collision-forced needed). [STILL-OPEN→CR-340/790 → GAP-13]
- CR-135 OPEN S5.8-step3 39-threshold (BLOCKED, no data). [STILL-OPEN→CR-790 → GAP-13]
- CR-136 OPEN steps5-6 cost +4/+8 + steps5-7 formula + L9-full-search effect. [PARTIAL→CR-189/190 plus1 curve; +4/+8 + L9 → GAP-13]
- CR-137 OPEN hash-8B/lookahead-9 mechanism. [RESOLVED→CR-149/150 width-3 + parser-gate]
- CR-138 OPEN fresh-immediate + ext/long skip. [PARTIAL→CR-191; ext/long → CR-135 carried]

### RECENTX, MINMATCH, HASHWORD (L406-432, CR-139..151)
- CR-139/140/141/142 clean (init, MTF dec/enc, xblock persist CONFIRM).
- CR-143 OPEN encoder save/restore + init3 + slot-count + U4 HUFFMAN-rep. [restore STILL-OPEN CR-484-limb; init3 correctly-open (decoder=1); slots RESOLVED→CR-874..881/959..963 4-slot-unused; U4 PARTIAL→CR-696..703 (rep3-L>8-HUFFMAN CR-701/703 STILL-OPEN)]
- CR-144/145 clean (S3.9.c REFUTED-numbers; S3.9.b EXTENDED real-L2).
- CR-146 OPEN 14-step in text corpus per U. [STILL-OPEN→context ladder (3-mid/7-isolated/14-text) → GAP-13]
- CR-147 OPEN rep-1/2/3 + far-D minima. [rep1/2 CLOSED CR-505/506/684/685/687; rep3-never CLOSED; far-D clean-gap isolation minor residual]
- CR-148 OPEN E01-hash-structure + window-edge>20M + eviction-model. [hash → CR-969 STILL-OPEN (E01SRCE parse bodies); window RESOLVED→CR-107/108; eviction STILL-OPEN minor stochastic]
- CR-149 OPEN other-two-hashes S5.7. [RESOLVED→CR-942/943 6B/4B/3B]
- CR-150 clean (9B look-ahead both paths; min9-emergent CORRECT).
- CR-151 OPEN multi-hash + greedy/lazy + levels + k24..29 + HUFF-threshold + dist>32. [multi-hash RESOLVED→CR-942/943; greedy/lazy PARTIAL→CR-189/190; k24..29 subsumed COMPRAW-chaos CR-742 note; HUFF-threshold CLOSED S5.5-Test4; levels PARTIAL→CR-192..196; dist>32 CLOSED→CR-148/156..159]

### HUFFCALL, SUFFIXLANE, PARITY (L434-456, CR-152..162)
- CR-152 clean (2-site ground).
- CR-153 OPEN F-site mapping. [RESOLVED→CR-304 order CONFIRMED]
- CR-154 OPEN ret→mode U5 (INFERRED-medium). [CARRIED→CR-302/305 STILL-OPEN]
- CR-155 OPEN dynamic corroboration R3.28. [RESOLVED→CR-020/021/114 + CR-168 + CR-942..947]
- CR-156/157/158 clean (suffix assignment/pass/reader second measurements CONFIRM).
- CR-159 OPEN writer-cause U6 + batch-numbers U1. [cause → CR-266 stale/rollback settled; 16/40 RESOLVED→CR-237/238 live]
- CR-160/161/162 clean (25/25 identity, 100/100 matrix, R3.41-bitstream-CLOSED).

### PALPARITY, SCRATCHMAP, METAEDGE (L458-482, CR-163..174)
- CR-163 OPEN S3.13 single-vector. [RESOLVED→CR-102 78/78]
- CR-164 clean (parity CONFIRM; S4.7.a payload-dependent CORRECT).
- CR-165 OPEN sim27-leg + raw-split-sweep + S4.7.a-shape (U1/U4/U5). [sim27 RESOLVED→CR-160..162; raw-split PARTIAL→CR-106/279 + split-machine; S4.7.a-shape RESOLVED→CR-086 model + payload-dependent]
- CR-166 clean (order+widths CONFIRM).
- CR-167 OPEN lit0-0B-vs-32B per OPEN-1. [STILL-OPEN minor; PARTIAL CR-906-U2]
- CR-168 OPEN maxlen10-cap + 16B-slack + build-algo (OPEN-2/3/4). [ALL CARRIED→CR-380/381 TABSP OPEN-1..3 STILL-OPEN]
- CR-169 OPEN S5.4.d consistency per OPEN-5. [RESOLVED→CR-852 GLOBAL mirror + CR-278 margin]
- CR-170 OPEN-1..5 carried. [OPEN-1 STILL-OPEN minor; OPEN-2/3/4 → CR-381; OPEN-5 → CR-852 closed]
- CR-171 OPEN ib-13..23 per U3. [RESOLVED→CR-197/198 + CR-617 1..23 enforced]
- CR-172 OPEN in-use-0-pair-choice per U2 (encoder-dead). [STILL-OPEN/unobservable-by-construction; no-spec-impact correctly open]
- CR-173 OPEN meta-6/7-decoder per U1. [RESOLVED→CR-362 meta-6/7 ACCEPT]
- CR-174 OPEN ib-13..23 U3 + U5 single-build (U4 covered-implicitly). [U3 resolved; U5 → GAP-03]

### TIEBREAK (L484-494, CR-175..179)
- CR-175 clean (tie-input determinism CONFIRM).
- CR-176 OPEN S5.2 candidate-set (R-TB1 only-most-recent). [PARTIAL→CR-177 single-slot + CR-942/943 slot-per-hash RESOLVED-shape]
- CR-177 OPEN slot-count + rep-tie direction (rep-ties judged IMPOSSIBLE). [slots RESOLVED→CR-942/943; rep-tie proof → CR-271 STILL-OPEN minor]
- CR-178 OPEN cost formula (direction tie→current CONFIRM). [PARTIAL→CR-189/190; uniqueness → GAP-13]
- CR-179 OPEN context gap (7-isolated vs 3-mid) + three-hashes + hash-vs-minlen. [context → GAP-13; hashes RESOLVED→CR-942; hash-vs-minlen PARTIAL→CR-942/943 + CR-924..928]

### S34EXACT (L496-508, CR-180..185)
- CR-180/181/182/184 clean (trigger/comparand/two-levels/walk CONFIRM).
- CR-183 OPEN with-matches near-boundary per OPEN-2. [CARRIED→CR-829 fallback-exact-compare STILL-OPEN]
- CR-185 OPEN-1..5. [OPEN-1 (S=-4) STILL-OPEN minor; OPEN-2 → CR-829 carried; OPEN-3 (4-block) minor PARTIAL; OPEN-4 (code shape) unobservable-by-construction record; OPEN-5 (R+C+R +1) STILL-OPEN minor]

### DISTCOST, LEVELPARAMS (L510-532, CR-186..196)
- CR-186 clean (resolved by Q2 → CR-187/188).
- CR-187 clean (first-adequate T=7; cost-scoring CORRECT-FALSE-here).
- CR-188 OPEN S5.8.a +5/+8 unprobed. [STILL-OPEN→CR-790 → GAP-13]
- CR-189 OPEN formula uniqueness. [CARRIED→CR-190/744 → GAP-13]
- CR-190 OPEN step7 + step2 + step5. [→ GAP-13]
- CR-191 OPEN step2/step3-direct/step5/step7 + hash39-vs-rep0 + rep0-vs-fresh-through-match. [→ GAP-13; hash39-separation unobservable record; through-match untestable record]
- CR-192 OPEN gap50 geometry + L9-plus1-no-diff. [gap50 PARTIAL→CR-898; L9-plus1 STILL-OPEN→CR-194/340]
- CR-193 OPEN 3-hash count + rep3-40+ + s1025. [hashes RESOLVED→CR-942; rep3-never RESOLVED; s1025 STILL-OPEN minor]
- CR-194 OPEN L9-full-at-plus1. [STILL-OPEN→CR-340 → GAP-13]
- CR-195 OPEN L1/L5 steps + L0 ratio + far-miss/find. [steps STILL-OPEN minor; L0-ratio RESOLVED→CR-276 (0.565 text); far record]
- CR-196 OPEN hash-count + gap50 + s1025 + cost-dependence + rep3-100+ + plus1-winning-q. [hashes/rep3 RESOLVED; rest → GAP-13/minor]

### LANEEDGE, HUFFEDGE, MANYBLOCKS (L534-560, CR-197..209)
- CR-197 OPEN 0/3/14+. [0/3 RESOLVED→CR-201; 14+ → OF-04 → CR-198/617 PARTIAL]
- CR-198 OPEN OF-04 decoder side (encoder-23 UNREACHABLE strong). [PARTIAL→CR-617 static 1..23; behavioral 23/24 unisolated → GAP-09 note]
- CR-199 OPEN ib0 vs empty-region. [PARTIAL→CR-201 ib0-REJECT (isolation residual minor)]
- CR-200 clean (S3.3.d ENFORCED isolated; per-lane-end CORRECT-NOT-enforced).
- CR-201 clean (S3.3.b/c/e CONFIRM; S3.3.a CONSISTENT; S3.3.f CORRECT-buffer-level; 2,3 ACCEPTED).
- CR-202/204 clean (Kraft 17/17; bitmap0/used-8pc CONFIRM).
- CR-203 OPEN =10 boundary + 11+ unrepresentable + meta6-7 decoder. [=10 STILL-OPEN minor (representable, untested); 11+ correctly-open unrepresentable; meta6-7 RESOLVED→CR-362]
- CR-205 OPEN preserving-reject cause (dist/tok) + second-build. [cause PARTIAL→C13/C14/C19 mapping program; second-build → GAP-03]
- CR-206 clean (10k-raw VALID / comp-concat REJECT; naive-concat CORRECT).
- CR-207 OPEN 10000 all-comp VALID (needs ~1GB natural or surgery). [STILL-OPEN/unscoped-scale minor]
- CR-208 OPEN failing-check + literal-surgery + S3.2.c-empty+HUFFMAN. [failing-check PARTIAL→CR-269 chain + F1 composite closed; surgery STILL-OPEN minor; S3.2.c RESOLVED→CR-080]

### LOOKAHEAD, BYTEREGION, MAXSIZE (L562-582, CR-210..219)
- CR-210 OPEN S3.4.a 8B-threshold (no-threshold-found). [RESOLVED-as-refuted→CR-211/212: no 8B gate; C7 1B suffices]
- CR-211 OPEN S3.4.a restate (min-valid-kbs11 arithmetic). [STILL-OPEN minor writer-note (spec-wording residual)]
- CR-212 clean (C7 CONFIRM; look-ahead-landing CORRECT-UNPROVEN; RAW-exempt/REPEAT-not-exempt CORRECT).
- CR-213 OPEN lit-RAW-plus-tok-HUFFMAN middle-skip. [COVERED-BY-RULE→CR-214/215 exact bounds + CR-216 HUFFMAN-0B]
- CR-214/215 clean (cursor lower-bound EXACT; gap-ignored CORRECT; C4/C5/C6 CONFIRM).
- CR-216 clean (REPEAT-exactly-1; S3.2.b/c CONFIRM; REPEAT0-1 CORRECT).
- CR-217 OPEN guard-mechanism per U1 (boundary EXACT). [STILL-OPEN minor (explicit-vs-signed-vs-bittest unprobed)]
- CR-218 clean (bit31-respected; masking noted method-only).
- CR-219 OPEN per-block-vs-total + raw-huge + second-build (U2-U4). [per-block/total + raw-huge STILL-OPEN minor (same cluster CR-642-U2/U4); second-build → GAP-03]

### CENSUS2 (L584-598, CR-220..226)
- CR-220 OPEN 02-FE reject per U1. [RESOLVED→CR-252/253]
- CR-221 OPEN checksum-absence per U5. [RESOLVED→CR-126/S4.6 + CR-212 RAW-J1]
- CR-222 OPEN tag-reject U1 + checksum U5. [both closed as above]
- CR-223 OPEN multi-raw-5N+1 per U2 + plus-1-0 survival per U4. [5N+1 RESOLVED→CR-206 10k-valid; survival RESOLVED→CR-180/181]
- CR-224 OPEN hi-ne-0 per U3. [RESOLVED→CR-050 + CR-333/617/618]
- CR-225 OPEN modes-3-7 per U3. [RESOLVED→CR-050 + CR-304/332]
- CR-226 OPEN hi/modes per U3. [RESOLVED→CR-050 same]

### ENC0 (L600-618, CR-227..235)
- CR-227/230/232 clean (1B-cliff, per-block trigger, step4-timing CONFIRM).
- CR-228 OPEN partial-writes record (no Part A counterpart). [CARRIED→CR-475 overshoot-origin STILL-OPEN]
- CR-229 OPEN atomicity record. [RECORDED; second ground CR-473/474 staging]
- CR-231 OPEN raw-instead limb + S3.12.c restore. [raw-instead unobservable-as-isolated-cause record; restore STILL-OPEN CR-484-limb]
- CR-233 OPEN NULL+0size record. [RECORDED; second ground ENCNULL CR-306..315; API cluster → GAP-12]
- CR-234 OPEN NULL mechanism. [PARTIAL→CR-308 no-validation; mechanism → CR-313/315 STILL-OPEN carried]
- CR-235 OPEN E01-E09 + scratch-supplied + oversize-MAX per U. [scratch-supplied RESOLVED→CR-307 NULL≡explicit; E01/E09 + oversize STILL-OPEN minor]

### DYNBATCH (L620-634, CR-236..242)
- CR-236/237/238/239/240/241 clean (8-together, 40-batch, 16-suffix, i-mod-8, sentinel-57, formula — all live CONFIRM).
- CR-242 OPEN O1-O4. [O1 fast-16-values STILL-OPEN minor; O2 PARTIAL→CR-210/211/268 (no-8B-gate; C7-1B); O3 encoder-write PARTIAL→CR-097..099/159/266; O4 → GAP-03]

### REPEATDIST, LENBOUND, TAGREJECT (L636-660, CR-243..254)
- CR-243/244/246 clean (symbol-fill, per-occurrence suffixes, rep interplay CONFIRM).
- CR-245 OPEN S3.11.c/d + max-new (leading-1 CORRECT-reading). [S3.11.c/d CLOSED→CR-109/156/157/238; max-new CLOSED→CR-107/108; reading refined CR-266/C14ADJ]
- CR-247 OPEN large-tok/len-REPEAT + HUFFMAN-own-table + S3.2.e. [large-REPEAT never-observed record; own-table RESOLVED→CR-435..441; S3.2.e RESOLVED→CR-207/208]
- CR-248/249 clean (cursor bounds EXACT; 255-limb CONFIRM).
- CR-250 OPEN wording + multi-escape order + HUFFMAN-lengths + lit-esc + REPEAT-count0 + second-build. [order RESOLVED→CR-542..547 lit-first; HUFFMAN-lengths CARRIED→CR-547; lit-esc CLOSED CR-066; REPEAT-count0 CLOSED CR-216; wording superseded; second-build → GAP-03]
- CR-251 OPEN unprobed list (lit-esc, HUFFMAN-lengths, dual-escape, REPEAT+0, second-build, C14/C15/C17-C19). [lit-esc/duel/REPEAT+0/C14-C19 CLOSED (CR-066/BOTHE/CR-216/CR-076/255..260); HUFFMAN-lengths → CR-547 carried; second-build → GAP-03]
- CR-252 clean (253/253 CONFIRM).
- CR-253 OPEN capacity-lt-prefix with later bad tag. [STILL-OPEN minor]
- CR-254 OPEN second-build + explicit-scratch + interior-tag. [second-build → GAP-03; explicit-scratch minor; interior-tag N/A record]

### LEFTOVER (L662-676, CR-255..261)
- CR-255 OPEN HUFFMAN-leftover per §7.2. [CARRIED→CR-442/547 STILL-OPEN]
- CR-256 OPEN suffix>0-C19 per §7.3. [PARTIAL→SUFLANE values-accepted; leftover-with-suffix explicit residual minor]
- CR-257 OPEN HUFFMAN-lengths-leftover. [CARRIED→CR-547 STILL-OPEN]
- CR-258/259/260 clean (C21 dedicated; C17 clamp second measurement; C21-vs-C17 CONFIRM).
- CR-261 OPEN S4.8.a/b-single-vs-multi §7.1 + HUFFMAN-leftover §7.2 + suffix>0 §7.3. [§7.1 RESOLVED→CR-092 refinement (block-atomic explains trunc-drop-END→0); §7.2/§7.3 carried as CR-255/256]

### UCLOSER (L678-700, CR-262..272)
- CR-262/263/264 clean (U4/U5/U6 CLOSED).
- CR-265 OPEN len3-structured-retest (moot). [STILL-OPEN/moot record]
- CR-266 clean (U2 CLOSED; s-width; s+1 = stale).
- CR-267 OPEN construction-diff cause. [CARRIED→context ladder → GAP-13]
- CR-268 OPEN full-matrix + 8B-vs-C7 + Kraft. [matrix PARTIAL→CR-777 (full-21 still open minor); 8B-vs-C7 CLOSED-as-refuted; Kraft CLOSED→CR-202]
- CR-269 OPEN lit0-control + replay (RC-splice chain NARROWED). [CLOSED-composite→CR-208-F1 + chain]
- CR-270 OPEN second-build R3.41. [→ GAP-03]
- CR-271 OPEN rep-tie proof (absence-not-proof). [STILL-OPEN minor]
- CR-272 OPEN 7B-vs-multi static. [RESOLVED→CR-149 + CR-942/943]

### E00BUDGET, SIMDCENSUS (L702-732, CR-273..287)
- CR-273/274/276/277 clean (framing, E00-budgets, non-monotonicity-2nd, budget-fit-2nd CONFIRM).
- CR-275 OPEN E01 ≤6B-exact U2 + 2B-selectivity U1 + dist-ramp U3. [PARTIAL→CR-924..928 (no-minlen, skip-parity, 6B-hash); U3 minor]
- CR-278 OPEN S5.4c-caps + S5.4d-enforcement U4 + cap-62448-vs-62464 U6. [caps → CR-895-U1 STILL-OPEN; S5.4d RESOLVED→CR-852; U6 STILL-OPEN minor design-or-coincidence]
- CR-279 OPEN E00-eq-E01-boundary U5 + L9-hash-size. [U5 minor; L9 → CR-195/196 closed]
- CR-280/281/282 clean (ground records; second measurements CONFIRM CR-001/CR-115).
- CR-283 OPEN Msh-clz-51/rbit-22/shl/addv purpose U3. [rbit RESOLVED→CR-297 extender; shl/addv RESOLVED→CR-288/289 F1/F2; Msh-clz-51 residual minor]
- CR-284 OPEN ldp-vec spill-feed U3. [STILL-OPEN minor needs-dynamic]
- CR-285 OPEN U4 bitstream + U5 TBL-D1-D5 + U6 SVE-matcher. [U4 RESOLVED→CR-163; U5 → CR-117 (D2/D3/D4 minor); U6 RESOLVED→CR-286 misdecode]
- CR-286 OPEN guard-proof U2 + bitstream U4. [U2 STILL-OPEN minor; U4 RESOLVED→CR-163]
- CR-287 OPEN U3 dynamic + U5 TBL. [same as CR-283/285]

### SEMANTICS (L734-758, CR-288..299)
- CR-288 OPEN F1 lane-init numbers unconfirmed. [CARRIED→CR-324 EQUIVDIFF STILL-OPEN]
- CR-289 OPEN F2 lane-sum (no Part A clause). [CARRIED→CR-325 STILL-OPEN]
- CR-290 clean (C1 firstbyte CONFIRM S4.1.a).
- CR-291 OPEN tail + len-gate (C2 CONFIRM-impl). [CARRIED→CR-326 STILL-OPEN]
- CR-292 OPEN exact T-use (C3/C5 CONFIRM + CORRECT-naive). [CARRIED→CR-327 STILL-OPEN]
- CR-293 OPEN len-gate (C4/C7 CONFIRM). [CARRIED→CR-328-U2 STILL-OPEN]
- CR-294 OPEN T1-mapping + exact-end (C6/C9 CONFIRM-shape). [CARRIED→CR-327/328 STILL-OPEN]
- CR-295 clean (C8 byte-forward reference CONFIRM).
- CR-296 OPEN overlap-UB + callee-diff (memcpy-vs-memmove). [CARRIED→CR-329 STILL-OPEN]
- CR-297 OPEN base/w10 exact (rbit-extender ground; 8B-word consistent). [PARTIAL→tail-audit → CR-330-U10; base/w10 residual minor]
- CR-298 OPEN V1 purpose + HUFFMAN-SCRATCH relation. [CARRIED→CR-331 STILL-OPEN]
- CR-299 OPEN V2 purpose (E-state ground). [CARRIED→CR-331 STILL-OPEN]

## Catalog totals
- CRs read: 001..990 (990 rows + OPEN-001..007 meta-rows). Colliding IDs: 39 (83 rows).
- Clean/settled: ~430 rows. Resolved-downstream: ~200 rows. Partial: ~120 rows.
- STILL-OPEN (incl carried + minor + unobservable): ~240 rows. Unobservable-by-construction
  (correctly open): CR-076, CR-109-U3, CR-172, CR-185-OPEN-4, CR-191-hash39, CR-203-11+,
  CR-359/360/461 (>10-limb), CR-624/656 (R65535+ single-block), CR-231-raw-instead.
- Moot/unscoped/out-of-scope records: CR-039-U2, CR-087, CR-185-OPEN-3/5, CR-207, CR-265,
  CR-117-D5, CR-060/062-U2, CR-132-thread/sigbus, CR-267-moot-part.

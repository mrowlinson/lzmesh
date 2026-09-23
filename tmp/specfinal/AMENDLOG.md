# SPECFINAL-v2 AMENDLOG — 37 spec-query rulings folded

Source: tmp/specquery/ANSWERS.md (37 answers: PROVEN 16 / PROBABLE 20 /
OPEN-guess 1). Target: SPECFINAL-v2.md (v1 text preserved; amended clauses
carry [AMENDED Qn]). SPECFINAL.md untouched. Order MAJOR->MINOR per ANSWERS.
Rule: PROVEN/PROBABLE -> normative; OPEN-guess -> flagged guess + instruction.

## MAJOR

- Q1 (dec-u1 G2+G3) COMP header widths/base/len -> S2.3. Change: pinned
  tag(1)+ds u32LE @1+bo u16LE @5+fo u16LE @7, offsets from block byte 0,
  block len = fo+10; reject others (Opt A). Confidence: PROVEN. CR: CR-042,
  CR-053, CR-102, CR-125, CR-585 (+02 S2.3, KICKOFF).
- Q8 (dec-u1 G5) RAW-1000 reject mechanism -> S2.4 (+S4.8, S1.8). Change:
  sizer/walk MUST reject on inexact END landing; decoder MUST return on END
  and ignore trailing; pin vectors (exact->accept / +k trailing->sizer 0 AND
  decoder 1000); fallback S4.8 exhaustion rule if probe lacks END (Opt C
  primary). Confidence: PROBABLE (probe bytes unseen; both branches
  falsifiable). CR: CR-053, CR-092..095, CR-125, CR-127.
- Q9 (dec-u1 G6, links R-010) sizer depth -> S1.8 (+S2.8). Change: sizer
  MUST be framing-only (tags + C1-C7 + truncation + END-exact + zero
  trailing, 02 S2.8 verbatim); payload-invalid decoder-only; walk-ok +
  decode-0 forges as proof (Opt A). Confidence: PROVEN. CR: CR-076/077/078,
  CR-042, CR-053, CR-125.
- Q2 (dec-u2 G3 + u3b G-u3-2) m1..m4 map -> S2.5 (+S3.1). Change:
  m1=lit, m2=tok, m3=len, m4=dist (fetch order); nibbles ascend
  2:0/5:3/8:6/11:9; A1..A4/F1..F4 = lit,tok,len,dist; COUNT slots stay
  tok,len,lit,dist; symmetric 0x49 cannot disambiguate (Opt B; labels
  flipped A->B). Confidence: PROVEN. CR: CR-050, CR-073, CR-332.
- Q3 (dec-u2 G12 + u3b GAP-F1) lane layout in [bo,fo) -> S3.3 (+S3.6,
  S3.13). Change: no lane-header at region start; payloads + index at END;
  ib = last_byte>>3, index_size = max(4,(7*ib+12)>>3), 7 LSB-first fields =
  lane0..6 lens, lane7 remainder; u32le load is read idiom not header
  struct; substream boundaries are bit-positions; c_code200k + S3.13
  vectors. Confidence: PROVEN. CR: CR-069, CR-070, CR-100, CR-101.
- Q4 (u3b GAP-H1) Huffman two-level layout + table-build inputs -> S3.8
  (+S3.7). Change: pinned full chain refill->11x3b meta->refill->32b bitmap
  (LSB-first, nonzero)->meta table (Kraft 1024)->used=8*popcount via S3.5
  round-robin all 8 lanes->ascending scatter->256-symbol table (Kraft
  1024)->count symbols; canonical ascending bit-reversed 2^maxlen, maxlen
  10/5; decoder inputs = transmitted lengths; h_skew250 vector. Confidence:
  PROVEN. CR: CR-073, CR-074, CR-020/021.
- Q5 (u3b GAP-L1) lit-run extension codec -> S3.10. Change: pinned
  decode_len(short,escape) with 255->u32 chain; escapes lit 3 / rep-len 7 /
  new-len 31; 255->5B; lit_run = lit-1 with total identity; exact step
  254->1B / 255->5B; L195 names no boundary; S3.13 + N263/264/265 ladder.
  Confidence: PROVEN. CR: CR-066, CR-064, CR-102/103.
- Q6 (u3b GAP-L2-codec) match-len codec -> S3.10 (+S3.9). Change: rep
  0..6/7-esc, new 0..30/31-esc; base = escape+extra; ml = mc+2, mc0 legal;
  run64/N34/N35/rep7esc/N200p3 vectors. Confidence: PROVEN. CR: CR-063,
  CR-066.
- Q7 (u3b GAP-D1) dist-symbol + suffix fetch -> S3.11 (+S3.5, S3.6, S6.1).
  Change: symbol = (sb<<3)|low3; d = (8<<sb)+low3+8*suffix-7 (u32); suffix
  i from lane i%8 LSB-first in separate post-4th-substream pass (no
  re-align, batch-16); all-slots advance incl sb=0; wrap-concat; B2/M2/M3/
  M4 vectors; corners -> R-011. Confidence: PROVEN (modulo R-011). CR:
  CR-158, CR-156, CR-157, CR-074.
- Q20 (enc-u1 G1) level representation -> S1.3 (+S1.2, S5.3, CONST#23).
  Change: layered - boundary MUST match FULL 0xE00-form only; interior
  dispatches on BARE value after sub-0xE00; entry comparison flipped to
  full-form, bare below strip point (B at boundary, A interior).
  Confidence: PROVEN. CR: CR-022, CR-964, CR-040, CR-1010/1012/1013.
- Q34 (enc-u3 G-E01FLOOR) E01 fresh floor -> S5.7c (+S5.8, S7.3). Change:
  A-nominal no flip: floor geometry/texture-dependent inside (3,7]
  envelope; B(4) REFUTED; A(6) nominal (L1FAST shows 7); probe/minlen rule
  + per-cell gating, never a universal constant; "6" = nominal row.
  Confidence: PROBABLE (envelope edges + mechanism -> R-024). CR: CR-148,
  CR-897, CR-898, CR-900.
- Q28 (enc-u2 G-VIS + enc-u3 G-VIS) P-VIS/S-VIS + anchor update -> S5.7c
  (L1 row). Change: pinned step(pos) = 1+((pos-anchor)>>8), anchor init 1;
  VIS chain; P-VIS/S-VIS; take <=> both; anchor <- P on take; rep0-2B +
  single-hash, no lazy, miss-gaps never filled; P255/P258/P259/P513/P516/
  P519 goldens; U1..U5 stay gated per-cell. Confidence: PROVEN (core rule;
  U1..U5 OPEN per CR-1007). CR: CR-1004..1008, CR-896..900.
- Q29 (enc-u2/u3 G-F5) F5 finder-skip trigger -> S5.8 OPEN R-002. Change:
  interim normative confirmed: trigger OPEN (NOT run length; correlates
  far-probe); implement AND-gate + step fn as shipped; NO byte-identity
  claim on skip-affected cells until R-002 predicts F5 delays byte-exact;
  decoder unaffected (tracked). Confidence: PROBABLE (normative interim;
  mechanism OPEN). CR: App E R-002 battery.

## MINOR

- Q10 (dec-u1 G7) sizer entry gate -> S1.8 (+S6.5). Change: sizer MUST gate
  by analogy (reject src with bit31 set, mirroring S6.5); >2G unprobed
  (U4) -> conformance on <=2G only (Opt A interim). Confidence: PROBABLE.
  CR: CR-1144/1188/1189/1190/1291.
- Q19 (u3b GAP-R1) sb0-HUFFMAN + unaligned-sb3 -> S3.11 OPEN R-011. Change:
  interim confirmed: implement i%8 + all-slots-advance incl sb=0 (Q7); gate
  on RAW-lane vectors until R-011 closes via H1 (D01-D05 + E04) (tracked).
  Confidence: PROBABLE (normative interim; corners OPEN). CR: App E R-011.
- Q12 (dec-u2 G1) C8..C12 gate names -> S2.5 (+S2.6). Change: C8..C12 keep
  02 S2.6 count-gate meanings (C8 tok!=0; C9 tok<=ds; C10 len<=ds; C11
  lit<=ds; C12 dist<=tok); fetch/header concepts labeled distinctly, never
  C8..C12 (Opt B; naming only). Confidence: PROVEN. CR: CR-052, CR-042.
- Q13 (dec-u2 G4) end-check order C17..C21 -> S4.3 OPEN R-116. Change:
  numeric/E1-model order interim; gate on dst-prefix vectors + dual-fault
  cells vs Apple, never on order asserts; relative order OPEN (Opt A
  interim, tracked R-116). Confidence: PROBABLE. CR: App E R-116.
- Q14 (dec-u2 G5 + u3b G-u3-5 residual) C18 scope -> S4.3 (+S4.4, S4.1).
  Change: C15 unobservable as pre-check (collapses into C18); mid-loop
  lit-copy zero-fills overrun without pre-reject; end accounting pinned
  (underuse->C18 / exact->pass / overhang->C18 / match-over->truncate).
  Confidence: PROBABLE (full matrix awaits battery). CR: CR-076/077/078.
- Q15 (dec-u2 G7) C14-vs-C16 order -> S4.3 OPEN R-015. Change: E1 C14-first
  interim; gate on dst-prefix vectors, never on order asserts; PC order
  OPEN (Opt A interim, tracked R-015, W6-71 lldb). Confidence: PROBABLE.
  CR: App E R-015/R-016.
- Q16 (dec-u2 G10 + u3b L2-floor) len<2 floor -> S3.9. Change: accept/
  no-floor; S3.9.b is an accept-rule (mc0 legal, MUST accept), not a
  reject-rule; harness len<2 vector MUST expect accept (mc0 -> ml2) (Opt
  A). Confidence: PROVEN. CR: CR-064, CR-145.
- Q17 (dec-u2 G11 vs u3b G-u3-4) sel5..7 -> S3.9. Change: accept; category
  correction (no sel field for new=1; sel 5/6/7 = new-dist len_short
  8..15/16..23/24..31, bits 4:3 are len-hi); sel3 accept-32 / never-emit;
  u3b G-u3-4 fail-closed flipped; harness sel5/6/7 forge expects accept
  (Opt A, conflict resolved for dec-u2). Confidence: PROVEN. CR: CR-063,
  CR-963.
- Q18 (dec-u2 G13) first-block lit0 -> S4.1. Change: reject iff
  literal_count==0 (02 S4.1.b verbatim); first token's lit field irrelevant
  (litc==0 => no literals[0]); one-line flip (Opt B; flipped A->B).
  Confidence: PROVEN. CR: CR-075, CR-080.
- Q11 (dec-u1 G9 + enc-u1 G5) NULL/crash -> App C M1 (+harness). Change:
  harness MUST expect 0, no crash; M1 SIGSEGV scoped as APPLE's UB on
  SDK-Nonnull violation (measurement), not a port MUST; ports MUST fail
  closed, MUST NOT deliberately crash (Opt A; harness ruling). Confidence:
  PROBABLE (harness ratification needed). CR: CR-1206/1209/1212, CR-128,
  CR-129.
- Q24 (enc-u1 G11) M2 residue -> App C M2 (+S5.5). Change: harness MUST NOT
  assert past-ret bytes; no exact residue-byte model proven; determinism +
  cap-respecting shape PROVEN; upgrade needs new OPEN (Opt B interim;
  harness ruling). Confidence: PROBABLE. CR: CR-132.
- Q21 (enc-u1 G4) n=0 + invalid level -> S1.2 (+S1.7). Change: dispatch
  runs pre-S0 (DISP x0 all 12 invalid, T2 absent); n=0+valid -> ff;
  invalid+n=0 untested -> R-102 2-cell deck (Opt A interim, tracked
  R-102). Confidence: PROBABLE. CR: CR-964, CR-1010, CR-1012, CR-130.
- Q22 (enc-u1 G8) S6.5 gate scope on encode -> S6.5. Change: src_size-only
  (cap is pure bound, unsigned compare; src_len bit31 breaks size
  arithmetic -> gate src); decisive probe small src + cap>=0x80000000 ->
  success; tracks U4/R-106 (Opt A interim). Confidence: PROBABLE. CR:
  S6.5 + CONST#22 base.
- Q23 (enc-u1 G9) >MAX encode inputs -> S6.5 (+S1.6). Change: MUST reject
  0; MAX bounds INPUT size; entry gate bars >2G src; multi-RAW split of a
  barred input forbidden; Apple >MAX unprobed, zero split-path evidence
  (Opt A). Confidence: PROBABLE. CR: 02 S1.6, S6.5/U4.
- Q25 (enc-u2 G-END) hash word load order -> S5.7d (+CONST#5). Change: LE
  p[0]-low (platform + format LE convention); one-line flip check via
  byte-identity on any hashed non-tiny cell (Opt A). Confidence: PROBABLE.
  CR: CR-942/1307/1316.
- Q26 (enc-u2 G-COL) h1/h2 same-slot winner -> S5.8 OPEN (+App E R-002).
  Change: GUESS - h1 last-write stands interim (one-line flip); no in-scope
  evidence pins insert order; R-002 insert/order limbs subsume.
  Instruction: forge same-slot collision cell (two heads -> same slot,
  distinct positions/takes), byte-compare vs Apple; flip to h2 on
  mismatch; do NOT assert winner in conformance until cell runs.
  Confidence: OPEN-guess (only one). CR: none in scope (App E R-002).
- Q27 (enc-u2 G-REC) probe-recency residual -> S5.8. Change: dist-equality
  vs live recents stands (R==H REP-code / H-alone NEW-code, NOT fixed
  rep-first); residual order detail tracked (R-020/R-021/R-043/R-044
  duel/tie batteries); no byte-identity claim on duel cells meanwhile (Opt
  A interim). Confidence: PROBABLE. CR: S5.8 pinned part.
- Q30 (enc-u2 G-SHORT) short-tail hashing -> S5.4. Change:
  loadable-heads-only stands, byte-invisible; 9B look-ahead gate dominates
  (rem<9 takes never happen); tail hashing pollutes nothing observable;
  keep A, no overread (Opt A stands). Confidence: PROBABLE. CR: CR-150,
  CR-330.
- Q31 (enc-u2 G-H2W) h2 word width/packing -> S5.8 finder (+CONST#5).
  Change: 5B-head zero-extended 64-bit stands; LE low-byte packing; one-fn
  flip check via byte-identity on 5B-head cells (Opt A interim).
  Confidence: PROBABLE. CR: CR-149/151.
- Q32 (enc-u3 G-SB) sb inverse width model -> S3.11 (+S6). Change: sb bits,
  max 2^(sb+4)-8; exact S3.11.a inverse v=d+7, sb=floor(log2 v)-3
  (sb0->8, sb8->4088) (Opt A; no flip needed). Confidence: PROVEN. CR:
  CR-109, CR-158.
- Q33 (enc-u3 G-SHORTDIR) L5 Dlen/Dsb direction -> S5.8. Change:
  next-minus-cur, dl>0 (skip-iff-next-sufficiently-longer; current-longer
  inverts lazy intent); caller-flippable; decide finally via L5
  byte-identity on short-rule cells (Opt A). Confidence: PROBABLE. CR:
  S5.8 short rule + R-020/R-022/R-041 batteries.
- Q35 (enc-u3 G-EXTLIT) +1 rival extralits -> S5.8. Change: +1 skipped
  literal; grammar-forced (rival parse at p+1 MUST cover byte p as
  literal; coverage identity) (Opt A; no flip needed). Confidence: PROVEN.
  CR: CR-064, CR-137.
- Q36 (enc-u3 G-ORDER) lazy precedence -> S5.8. Change: short-block-first;
  +2 after +1-loses; chain backext->long->cost->+1rep0->+1hash->
  +2rep0-only; step5-vs-6 fine order explicitly OPEN; no byte-identity
  claim on order-sensitive cells meanwhile (Opt A interim; R-020/R-039/
  R-044). Confidence: PROBABLE. CR: CR-339, CR-340.
- Q37 (enc-u3 G-FO) fo model -> S5.3 OPEN R-100. Change: gates take
  (D,fo)/(outpos,n); TIER-1 D>fo + TIER-2 outpos<=n exact; gate on boundary
  pairs (21/22, 110/111, 74/75, 41/42, 52/53, tails D9/D13); n=1 fo=10
  shape + general fo model await R-100 (interim, tracked). Confidence:
  PROBABLE. CR: CR-1010, CR-1012, CR-1013.

## Counts + unresolved

Applied 37/37. PROVEN 16 (Q1 Q9 Q2 Q3 Q4 Q5 Q6 Q7 Q20 Q28 Q12 Q16 Q17 Q18
Q32 Q35). PROBABLE 20 (Q8 Q34 Q29 Q10 Q19 Q13 Q14 Q15 Q11 Q24 Q21 Q22 Q23
Q25 Q27 Q30 Q31 Q33 Q36 Q37). OPEN-guess 1 (Q26, collision-cell probe
specified in S5.8 OPEN + App E R-002).
Flips applied: Q2 (labels A->B), Q17 (u3b fail-closed -> accept), Q18
(A->B), Q20 (entry line -> full-form). No-flip defended: Q34 (A nominal +
envelope), Q9/Q16/Q32/Q35 (chosen stands, proven).
Unresolved: Q26 (only OPEN-guess); tracked-OPEN interims Q29/R-002
Q13/R-116 Q15/R-015 Q19/R-011 Q21/R-102 Q37/R-100 Q34/R-024 Q28-U1..U5
(R-095..099); harness ratifications Q11 Q24; Q8 fallback branch if probe
lacks END.
Wall: zero forbidden contacts. No implementer files read. No commits.
Files: SPECFINAL-v2.md (full copy + 37 amendments), AMENDLOG.md (this file).

## AMEND2 triage (audit → v2; battery/fuzz pending at flush time)
Input: tmp/codeaudit/AUDIT.md FINAL (7 MAJOR + 9 MINOR + 5 INFO). Battery
DIVERGENCE.md / round2 R2 + fuzzperf FUZZPERF.md absent at triage (siblings
concurrent); re-read before final report. This entry covers audit only.
Verdict: 0 normative amendments. All 7 MAJORs = IMPL-BUG vs already-PROVEN
v2 clauses (D-B1/B2/B3 vs Q3/Q4/Q5/Q6/Q7; D-B4 vs Q12; D-B5 vs S4.1/Q18;
E-B1 vs Q20; E-B2 actionable since Q1-Q6 closed). No CR-backed SPEC-GAP.
Opens recorded (non-normative, see APPENDIX-E-AMEND2.md): E-B8 MTF
dedup-vs-shift (S3.12 silent; needs spec-query rep-token recents trace);
D-B7 T62912 quantity (S4.2 ambiguous; needs vector pin); E-B11 S5.9.b
label content (coordinator editorial, no CR possible).
Consistency: zero normative deltas → no conflicts vs 58 clauses.
Wall: allowed-reads only (SPECFINAL-v2 + AMENDLOG + AUDIT + FINDINGS
CR-refs). No lane/source/evidence contact. No commits.

## ADJUDICATION (E-B1/E-B8/D-B7 rulings + spec-query answers)
Docket: OPEN-FIXES.md C1 + item 5 (coordinator O3/O4 as docketed; DECISIONS.md
unread, forbidden). Full reasoning + replacement clauses + guidance:
APPENDIX-F-ADJUD.md (this dir). v2.md itself unedited (outside write-allow);
coordinator applies F-drafts mechanically.
- R-E-B1 SPEC-WINS (S1.3 Q20 full-only stands; PROVEN). Boundary MUST match
  FULL 0xE00-form only, full-int match, no masking; bare interior below strip
  point. MERGE-M1 dual-accept MUST revert (over-accepts vs Apple on bare, same
  class as D-B4). Port header D5 + port_cli mask + unit/battery bare vectors
  are v1-era stale contract (D-B9/E-B9 class): re-pin to full-form, do not bend
  spec to tests. u7 full-only request GRANTED in direction; u8 full-only fix
  stands as pattern. CR: CR-1030 (h3 0x0000-0xFFFF sweep, LZMESH bytes from
  exactly 4 ids), CR-1022 (dispatcher sub+cmp#0x9+mask+ccmp/b.ne rejects bare),
  CR-1027, CR-1033 (port MUSTs: exactly {E00,E01,E05,E09} buffer-side,
  full-int match no masking), CR-040, CR-1010/1012 ({0,1,5,9} = post-strip w5,
  shorthand for E0x), CR-964/CR-110 (bare = MSH-INTERIOR only; msh rejects
  full-form; msh dlsym-NULL per CR-1028, unlinkable, cannot anchor port API).
  Zero CRs back bare-at-boundary. Layer rule: interior/bare CRs never license
  boundary/bare (see C-ADJ2).
- R-E-B8 DEDUP (S3.12.a amended; PROBABLE-strong). On repk k>0: move
  recent[k] to front, shift recent[0..k-1] down, recent[k+1..3] unchanged
  (prior occurrence REMOVED, never duplicated). rep0 = no-op (k=0 case).
  New-dist: insert front, shift down, drop slot3 (unchanged). Dec lane
  plain-shift is a live correctness bug (masked by D-B1 fetch-fail; land fix
  WITH fetch chain). Enc keeps dedup. CR: CR-140 (I1 state (3,4,2,1) =
  dedup, plain-shift predicts (3,4,3,2); I2 (2,4,3,1); 20/20 differential
  forges; sel0 no-op refutes shift-on-rep0), CR-141 (encoder 0..2 + round-trip
  closure), CR-1294 (16B idiom = widest k=3 case), R4-15 (new-dist
  insert-shift-drop). Not PROVEN: no direct recents dump; confirmatory vector
  prescribed in F §2. OPEN (minor): new-dist value equal to existing slot.
- R-D-B7 T-PIN (S4.2 T-cell amended; PROVEN id+sum, PROBABLE template).
  T = tok_count (S-11 hits = tc-8 on T10/T100/T1000; outputs 2T+1 all-A on
  T10/T100/T62816/T62817/T62912). T-template: first-block COMP, litc>=1,
  lenc=0, dc=0, tokc=T. Binding sum = 2576 tables + 32 (lit 1B->round32,
  forced by S4.1.b/Q18 ACCEPT) + round32(tok bytes); all other substreams 0B
  (0->0 CONFIRMED). T62912 -> 65520 ACCEPT; T62913 -> round32=62944 -> 65552
  REJECT (SIGNED b.gt per S-SC; margin +-16). Base 2608 UNIQUE in pair interval
  (2592,2624] among 32B-achievable sums; cross-artifact totals 65520/65552
  match CR-169 exactly. Pal ceiling stays FORBIDDEN (PAL-04 FAIL-doc).
  CR: CR-1151 (pair + S-SC site), CR-1155 (MUST ceiling incl T62944/T64000/
  T65000/T65406/T65407 R + T62816/T62817 A), CR-1097 (R-template base 2640),
  CR-169 (0->0 + 65520/65552 totals), CR-1294 PM-GD1 ((end-S)+0xa10<=0x10000).
- C-ADJ1 NEW (MINOR erratum, resolved pair-wins): CR-1151 model string
  "2576+32+32+round32up" vs CR-1151 measured T-pair. Literal two-+32 sum gives
  T62912 -> 65552 = REJECT, contradicting ACCEPT. Mechanism: R-template sum
  (tok 1B + len 5B -> two +32, CR-1097) transplanted onto T-template (one tiny
  buffer: lit). S4.2 text repeats the string -> amend per R-D-B7. The 0->0
  RULE (CR-1154) unaffected, CONFIRMED.
- C-ADJ2 NEW (guidance, no CR erratum): bare-looking shorthand (CR-1013
  "{0,1,5,9}", CR-969 "low byte", CR-964 w5 values) vs CR-1030/1033
  full-int-match. No true contradiction (interior vs boundary); shorthand is
  the likely source of the port bare-valid misread. Layer rule recorded in F.
- C-ADJ4-note (clarified non-conflict): CR-1097 "62882 ACCEPT" = out (R+2 for
  R62880), not R; consistent with R62880-max + S4.2 boundary. No action.
Counts: E-B1 closed (spec-wins, coordinator flip pending); E-B8 closed
(dedup, PROBABLE); D-B7 closed (T-pin, PROVEN id+sum). 1 erratum (C-ADJ1,
resolved) + 1 guidance (C-ADJ2) + 0 live conflicts remaining on this docket.
Wall: SPEC-v2 + AMENDLOG + APPENDIX-E + OPEN-FIXES + AUDIT + FINDINGS CR-refs
only. No lane/port/evidence contact. No commits.

## EDGE-ADJUDICATION (C11 / R-015/R-016 / Q13-R116 rulings + gaplog sweep)
Docket: OPEN-FIXES.md (C11 conflict) + REFRESH4/REFRESH6-NOTES (C11 +
R-015/R-016 edge items) + GAPLOG-u6q/u21 SPEC-QUERY sweep. Full
reasoning + replacement drafts + guidance: APPENDIX-G-EDGE.md (this
dir). v2.md itself unedited (outside write-allow); coordinator applies
G-drafts mechanically.
- R-C11-CLOSE closure-CONFIRMED (triage C11 now binds as spec).
  (a) Caller-cap rule NEW PROBABLE: walk-exact when no explicit cap
  (S1.8 sizer), env passthrough when set; NO small-default-cap
  substitution (TRUNC-1024 0->1024 root; M20 removal + R5 2,698->0
  positive proof). (b) Decoder cap-stop-first REAFFIRMED PROVEN
  (S4.5/S4.8, no C11 exception). CR: CR-1098 (cap5/cap20/V0 loop
  order; 16B trailing-after-END), CR-1146 (silent-truncation
  prefix-verified all legs), CR-1209 (A2-39 cap4101->4096; A2-27
  decode-side-only). (a) PROBABLE (root mechanism triage-reported,
  not a CR); (b) PROVEN. Drafts D-G1 (S4.5 caller-cap) + D-G2
  (S4.8 precedence, shared with R-015).
- R-R15-EDGE IMPL-DEVIATION fail-closed-TOLERATED (PROBABLE
  interim). ds-only cap512 port-stricter refusal vs oracle prefix:
  normative = cap-prefix with end-checks skipped. Precedence:
  cap-stop PREEMPTS C17..C21 refusal. CR: CR-077 truncation
  carve-out MEASURED (tokc2 C21 mutant: full-cap ->0, cap50 ->50
  exact "checks skipped"), CR-1146, CR-1098, CR-1102 (E1 order +
  U2 open), CR-1256 (C17 PC mapped, C18..C21 unmapped). Mechanism
  OPEN (R-015/R-016 lldb). Discriminating cell prescribed (ds-only
  family x cap ladder + full-cap control, byte-compare vs Apple;
  gate on cell, never order asserts). Drafts D-G2 + D-G3 (S4.3
  R-015/R-016 note).
- R-Q13-CELL Q13-STANDS + battery design (guidance, non-behavioral).
  Dual-fault cells: fault pairs (C18/C17/C19/C20 x C21) x full-cap +
  cap-ladder; dst-prefix observables (ret is 0 for all faults);
  exact-fill confound controls per CR-077 C21-vs-overflow
  inseparability (CR-1099 E2 T3/T7/T8 base shapes) + single-fault
  controls. Exclude wrap-adjacent shapes until C-NEW1 ruled. CR:
  CR-077, CR-1099 E2 T1-T9, CR-1102 U2, CR-1256. Draft D-G4 (S4.3
  R-116 note).
- Gaplog SPEC-QUERY sweep: NONE. u6q full-read (32 lines, FLUSH1
  partial, no filing; re-read owed — later flushes pending). u21
  ABSENT (u20 latest per ls). u6r/u20 exist, out-of-docket (no
  content read); coordinator extends docket if wanted.
- C-NEW1 OPEN (S4.4 wrap carve-out, spec-side owned): term-clamp
  "MUST truncate any amount" vs R6 oracle wrap-refusal (M5/M6 vs
  M7). NO normative ruling (COMP-R6 report/vectors outside wall;
  second-hand only). Interim RECOMMENDATION non-normative: FAIL on
  (wrapped || mc+2-overflow) both paths. Needs spec-query docket
  with COMP-R6 7-probe vectors as CR battery.
- C-NEW2 WATCH (M12-62879/80 CLI-vs-byte-exact tension, <=80-input
  window, re-probe owed). No spec text implicated. No action.
- Consistency, no conflict: caller-cap vs S6.5 entry gate (gate
  governs); cap-stop-first vs R-116 (preempts uniformly,
  commutes); R-R15-EDGE vs C11 (same principle).
Counts: C11 closed (binding principles); R-015/R-016 edge tolerated
interim (behavior PROBABLE, mechanism OPEN); Q13 stands + battery
designed; SPEC-QUERYs 0; 1 open (C-NEW1, needs docket) + 1 watch
(C-NEW2) + 0 live conflicts remaining on this docket.
Wall: SPEC-v2 + AMENDLOG + APPENDIX-E/F + OPEN-FIXES +
REFRESH4/REFRESH6-NOTES + GAPLOG-u6q + AUDIT + FINDINGS CR-refs
only (CR-076/077/078/1098/1099/1102/1146/1209/1212/1255/1256/1261
windows). In-lane grep (FINDINGS.md) + ls (allowed dirs) for
navigation only. No lane/port/evidence contact. No commits.

## G-INTEGRATION (D-G1..D-G4 folded into SPECFINAL-v2.md §G)
Integrator: spec-G (§G subsections appended; S1-S7 clause text
untouched). Source: APPENDIX-G-EDGE.md §6 drafts (verbatim rule
sentences) + §§1-3 ruling context. Target: SPECFINAL-v2.md §G-1..§G-4
(append-only; "→ Sx.y" = append-to at next rewrite, normative now via
§G). Rulings log stays §EDGE-ADJUDICATION; this section is the
integration record.
- G-1 §G-1 Caller-cap rule (D-G1 → S4.5; R-C11-CLOSE PROBABLE):
  walk-exact when no explicit cap, env passthrough when set, NO
  small-default substitution; decode-side only per CR-1209 A2-27.
  Decoder cap-stop-first REAFFIRMED PROVEN (no C11 exception). CR:
  CR-1098, CR-1146, CR-1209. Gate: R4R1/R4R2 (TRUNC) + R4R3 (REV).
- G-2 §G-2 Cap-stop preempts end-check refusal (D-G2 → S4.8;
  R-R15-EDGE PROBABLE interim): cap<ds → return cap + prefix, skip
  C17..C21. CR: CR-077 carve-out, CR-1146, CR-1098. Mechanism OPEN
  R-015/R-016. No widening (full-cap over-accept forbidden).
- G-3 §G-3 ds-only cap512 deviation record (D-G3 → S4.3 R-015/R-016
  note): IMPL-DEVIATION fail-closed-tolerated interim; normative =
  cap-prefix per G-2. Discriminating cell prescribed (ds-only family
  x {ds-1, 512, ds, ds+16} + full-cap control, byte-compare vs Apple;
  gate on cell, never order asserts).
- G-4 §G-4 Dual-fault battery design (D-G4 → S4.3 R-116 note;
  guidance, no new MUST): fault pairs x full-cap + cap-ladder,
  dst-prefix observables, exact-fill controls (CR-1099 E2 T3/T7/T8),
  single-fault controls. Q13 interim STANDS. Wrap-adjacent shapes
  excluded until C-NEW1 ruled.
- Non-normative pointers (no rule added): C-NEW1 OPEN (S4.4 wrap
  carve-out, needs COMP-R6-vector spec-query docket); C-NEW2 WATCH
  (M12-62879/80, re-probe owed, no spec text implicated).
Consistency vs 58 clauses (S1 8 + S2 9 + S3 13 + S4 8 + S5 9 + S6 7 +
S7 4): checked, 0 live conflicts. Details: (i) G-1 vs S1.8/S6.5/App-C:
no clash (walk-exact IS S1.8; entry gate governs cap>=0x80000000);
(ii) G-2 vs S4.3/S4.4/S4.5/Q13/R-116: no clash (uniform preemption
commutes with OPEN relative order; extends S4.8 loop order; App-C
ret0-garbage rule preserved — G-2 returns cap>0, not 0); (iii) G-3 vs
S4.3/S5.2: no clash (deviation scoping narrows, never widens,
byte-compare gating); (iv) G-4 vs S4.3/Q13/C-NEW1: no clash (guidance
only; exclusion guard recorded). One WATCH (not a conflict): G-2/G-3
vs S4.4 term-clamp wording "any amount" — wrap-refusal question is
C-NEW1-owned; revisit when C-NEW1 is ruled. No silent resolutions.
Wall: SPECFINAL-v2 + AMENDLOG + APPENDIX-F/G + FINDINGS CR-refs only.
No lane/port/evidence contact. No commits.

## SPECAPPEND-R5 (backlog fold: M23..M32 + P1 + Q3 + R14/R17 + R9 + audit-R15)
Role: spec-amender (SPECAPPEND-R5). Folds 2.7h backlog (spec untouched
since 08:48). Normative deltas: NONE — proof-record + correction-record
only; Q3 P1-UNSAFE corrections are evidence-grade, rule change rides a
later docket. Full tables: APPENDIX-H-PROOFS.md (this dir). v2.md body
unedited (append-only rule). One line each: claim + proof-pointer + DUT.
- M23 dec-u6r #53 match-wrap FAIL: match_len MUST FAIL on (wrapped ||
  mc+2-overflow) like lit (S4.4 wrap carve-out evidence; C-NEW1 interim
  FAIL-both corroborated); 7/7 on port binary (P1/P2/P4 refuse, P2b/P5/P6
  accept-exact). Proof: DECISIONS.md M23 T6 (L602-610). DUT=M23 tree.
- M24 dec-u6q P1-mech + enc-u22 E2a: fetch slack-ACCEPT off>br_len +
  decode_len 5B-overlong u<=254 FAIL (5/5 forged); u22 sliver windows
  41/42/43/44 + 67/68/69/70 R7-oracle sizes (9/9). Proof: DECISIONS.md
  M24 T6 (L642-648). DUT=M24 tree.
- M25 enc-u21 SHAPE-R12: non-first lit2 U21-LIT2 1-step extrapolation
  CONFIRMED oracle-identical 6/6 (S5.9.a posture works); lead1-family
  tok-RAW vs oracle tok-REPEAT 1B/modes-only style delta (S5.5,
  U21-TOKREPEAT open). Proof: DECISIONS.md M25 T5-T6 (L684-706).
  DUT=M25 tree.
- M26 enc-u23 SHAPE-R12B: non-first lit3+extra0 oracle-verified
  byte-identical every cell; g2b reverse style delta (port COMP29 vs
  oracle RAW35, both-valid, both legs exact). Proof: DECISIONS.md M26
  T5 (L746-760). DUT=M26 tree.
- M27 enc-u24 TOKREPEAT + enc-u26 E2c: S5.5 all-eq->REPEAT incl tc==1
  21/21 ident (U21-TOKREPEAT CLOSED); S5.4 9B look-ahead take-gate
  rlast<10->RAW 15/18 ident (E2c veto LIVE; F5 x3 E2b->E1 class move,
  count-neutral). Proof: DECISIONS.md M27 T5a/T5b (L814-834). DUT=M27.
- M28 u25-REFUSED: 35B terminator bytes self+oracle refused every cell;
  ORACLE-32B PIN (lit ZERO overhang litc=j+R, tok 0xC0, len ONE extra
  R-3); U25-OVH/U25-LENORD REFUTED (S5.9.a merge-decides). Proof:
  DECISIONS.md M28 T5/T5b (L873-908). DUT=M28-merged (reverted to M27).
- M29 enc-u28 E2b rework: oracle-32B layout 145/145 ident x3 runs
  (pin-hex + ABC + sweep + E2c-coherence + freeze); E2b SHAPE-R-TERM
  CLOSED at merge. Proof: DECISIONS.md M29 T5 (L969-988). DUT=M29 tree.
- M30 enc-u27 SHAPE-R12CD: wide-gap rep-chain 163/163, 18/18 legs +
  ident incl veto cell (U23-R12C/D CLOSED; U27-REM9 rlast>=10 native;
  e00 RAW; freeze held). Proof: DECISIONS.md M30 T5 (L1027-1041).
  DUT=M30 tree.
- M31 dec-u6v REFUSED+reverted: B1 unified-length gate MISFIRES on
  oracle-accepted multi-block-L0 later-block (o79 79B port-rc10 vs
  oracle-exact) -> B1 evidence bound = first-block-only; Q1 e00-8 map
  UNREFUTED but code-level-only (binary proof blocked); re-gate 869/0.
  Proof: DECISIONS.md M31 T5-T6 (L1074-1096). DUT=M31-merged (reverted).
- M32 enc-u29 SHAPE-R-TRAIL: trailing-R terminator tokens R1->0x40 /
  R2->0x80 / R>=3->0xC0+[R-3] oracle-identical 21/21; U29-R1ABS
  (separate 0x40) + U29-CLASS (formula-wins) merge-ACCEPTED; T5 202/202,
  T4 888/0, smoke PASS. Proof: DECISIONS.md M32 T4-T5 (L1130-1147).
  DUT=M32 tree.
- P1 queryprobe Q1+Q2 oracle answers (~15k decodes, 0 nondet): Q1 A1
  exactly-N (N=1 51B / N=2 59B+75B, tag-11-never, head-only) + A2 L0[4]
  + A3 L0[8] T-gated + A4-A6 51B L0 bytes, 8/8 REV rows explained
  ((ii)+(iii) close 8/8); Q2 B1 unified-length ds-4<=L<=ALIGN32-4
  (10/10+8/8 HIT) + B2 data-ranges (bulk DECODES THROUGH 14/16 DIFF) +
  B3 index-validated (bulk-skip FALSIFIED; narrow skip-iff-unused
  UNTESTED+LOW-VALUE). CORRECTION: P1-SAFE (i) tag-11-universal + (ii)
  shape-gated-N=1 REFUTED by Q3 (s01-context-only; see Q3 line). Proof:
  tmp/queryprobe/P1-ANSWERS.md (Q1 L35-122, Q2 L133-184). DUT=live oracle
  (libcompression.dylib via oq.py).
- Q3 queryprobe N-rule + s313 + skip-iff + R1/R2 legs (4975 oracle
  decodes, 0 nondet): N-rule is CONTENT-KEYED regime table (9 shapes:
  form low2/bit0 x N x class/bit1; key bytes L0[8]+L0[4,5,6]; full key
  OPEN); P1-UNSAFE: (i) tag-11 REFUTED (runs100 11-ok, p16 REQUIRES 11),
  (ii) shape-gate N=1 REFUTED (runs100/ab100 bit0/N=2 inside the gate);
  s313 knife-edge REFUSE iff u32>0xFFFFFFF6 (u32+9 wraps), below-edge
  ACCEPT+clamp (refines S3.10); narrow skip-iff-unused UNTESTED-capped
  (R8R1 m1-forge refused, LOW-VALUE stands); E2b modes legs: 0x40
  LENIENT-accept (skips len-hi check), 0x80 REFUSE everywhere — emit
  0x40 freely, NEVER 0x80. Proof: tmp/queryprobe/q3/Q3-ANSWERS.md (QA
  L13-48, QB L50-52, QC L53-61, QD L63-67, QE L69-78). DUT=live oracle.
- R14 compverify (DUT=M30): R12CD PROVEN — 15/15 pins ident (PHEX +
  PINSEL 5/5) + 185/185 flips oracle-accepted (BADFLIP 0, 129/185
  ident, 56 both-valid legs-exact) + 987/987 PREBYTES frozen + 29/29
  row-identical 0 drift (E2b CLOSED holds, E2c veto live, 9/10
  knife-edge oracle-confirmed). Proof: tmp/compverify/round14/
  COMP-VERIFY-R14.md (§2 L48-88). DUT=M30 frozen.
- R17 compverify (DUT=M32): TRAIL R1/R2 PROVEN — 96/96 flips
  oracle-identical (96/96 legs, 514/514 ledger, 0 refutes; NONFLIP/VETO
  oracle-agree-RAW; BOUND R3 u28-pre-COMP) + R12CD HOLDS (1210 rows 0
  flips, pins bytes-equal-R14, ident 995/1172 = R14 count) + unit 933/0
  first fully-green gate. Gaps: trail R3-R9 wide/gap/lead (42
  FAILSAFE), primes BLOCKED (no defs). Proof: tmp/compverify/round17/
  COMPVERIFY-R17.md (§2-§3 L32-60). DUT=M32 frozen.
- R9 fuzzdec (DUT=M31) + R8 (DUT=M24): R9 null-delta 423->423 (REV-8 +
  ZA-415 byte-identical carried; revert-integrity PROVEN; exclusion
  chain +u6v-NULL; 107,520 mutants, 0 crash/nondet/valid-row/new-row);
  R8 425->423 (2 ZA slack closes byte-exact, overlong FALSIFIED on
  carried rows #60). Proof: tmp/fuzzdec/round9/FUZZDEC-R9.md (L3-9,
  L67-108) + round8/FUZZDEC-R8.md (L3-9, L116-130). DUT=M31/M24 frozen
  pairs (oracle 5bd4fef5 R2-R9-identical).
- audit-R15 claims-audit: E2b/E2c-untouched-by-u29 UPHELD (routing-last
  structural + 0 term-region edits + comp_keep/HUF gates); u29 7/7+
  219/219 UPHELD as lane-final (oracle half deferred — since CLOSED by
  M32-T5 + R17); refresh14 (2) DOWNGRADED close->VERDICT-RECORDED
  (Q1-EVIDENCE STANDS / Q1-CODE UNPROVEN + B1-shaped exposure); tag-11
  universal -> PROBATION + refutation experiment (since DECIDED by Q3
  refutation — see Q3 line); R1/R2 accept ASSUMED (since DECIDED by
  M32-T5/R17 — see M32/R17 lines). Proof: tmp/triage/
  CLAIMS-AUDIT-R15.md (Tasks 1-5 L10-260). DUT=n/a (read-only audit).
Wall: specfinal + DECISIONS + P1/Q3 + R14/R17 + R9/R8 + triage/audit +
GAPLOG-u27/u28/u29/u30/u6v/u6w (text) + MAILBOX #14-16 only. No lane .c,
no port src, no evidence, no base search. No commits.

## SPECAPPEND-R6 (backlog fold: M33/M34 + Q4 + R10-P0 + audit-R16 + census + R6 + iOS-R2 + refresh16)
Role: spec-amender (SPECAPPEND-R6). Normative deltas: NONE — proof-record +
correction-record only; Q1-regime-narrow + B1-re-gate ride a later u6x
docket. Full tables: APPENDIX-H-PROOFS.md §§H10-H16 (this dir). v2.md
body unedited (append-only rule). One line each: claim + proof-pointer
+ DUT.
- M33 dec-u6w CLOSED (DEC-ONLY): B1-narrow first-block-only merged
  (is_first_block SKIP, 2-hunk); T4 933/0 = exact pre-merge baseline
  (M32 888/0/31 + 45 q1-skip/q1-gate/b3-index), L0cap PASS (M31 shape
  FIXED); T5 20/20 true-o79 79B byte-ident (leg1 ACCEPTS 62880B exact,
  was rc10; ZA-B1 base-accept + lo-1/hi+1 both-refuse both sides; Q1
  s01-context replays both-refuse); T6 smoke PASS. Lane: 8/8 black-box
  + 12/12 gate-level, V1-only delta, small-analog only (true-o79 never
  run lane-side). SPLIT per audit-R16: B1-narrow UPHELD (M33-measured),
  Q1-carry UNPROVEN (QA-REFUTED universals, T5 s01-only). Proof:
  DECISIONS.md M33 T1-T6 (L1167-1236) + GAPLOG-u6w FLUSH1-4.
  DUT=M33 tree (dec 1751/62622B; enc M32).
- M34 enc-u30 CLOSED (ENC-ONLY): SHAPE-R-TC1 merged (u21-live + trail
  R[1,9] + u29-verbatim term, +509 = 4649->5158); T4 933/0 = M33
  baseline EXACT (TC1 shapes unit-blind, M28/M32-class); T5 279/279
  ALL-PASS (6/6 goldens x3 lane-EXACT C1 n32 26B R1 / C2 n43 29B R2 /
  C3 n35 30B R3 / C4 n42 28B R1 / C5 n302 30B 5B-esc / C6 n39 34B
  R8-litc10 + SELF/oracle-dec-port/oracle-enc-IDENT/port-dec-oracle
  18/18 + e00 RAW + freeze + vetoes); R1/R2 legs RE-MEASURED on u30
  shapes (audit-R16 transfer-flag RESOLVED, not inherited); U30-TC1
  CLOSED-out. c19 HELD-no-verdict (no ## VERDICT line, M31 precedent).
  Lane: 4025/0, 6/6 + 123/123 lane-decoded black-box, ident NOT claimed
  S5.9.a. Proof: DECISIONS.md M34 T1-T6 (L1237-1299) + GAPLOG-u30
  Tasks 1-5 + VERDICT. DUT=M34 tree (enc 5158/186981B; dec M33).
- Q4a minimal-HUF (ORACLE-GRADE): e00-L0 RAW->HUF onset SHARP 1-step
  per u (table u=1..26 last-RAW/first-HUF/bo/fo/len); MINIMAL HUF =
  u=2/litc=42 43B (bo11 fo32); single-symbol lit-HUF emission-DEAD
  (all-eq NEVER HUF n=8..51, RAW<=21 REPEAT>=22 -> u31 Cand-A dead BY
  MEASUREMENT); k=11 REFUTED as minimal (no lit-HUF k~11 small-n;
  true minima (u=2,n=42) e00 / (litc=14) e05). 235/235 ACCEPT+RT-OK.
  Proof: tmp/queryprobe/q4/Q4-ANSWERS.md Q4a (L15-41). DUT=live oracle.
- Q4b veto boundary (ORACLE-GRADE): e05 core29+k trail-R RAW->COMP
  flips sharp at R=k+1 (k11..k14 pinned, litc=k+1, m=0001, bo==fo);
  C1-k11-R0 n=29 oracle-AGREES-RAW (u28-veto nbhd); D2 u8n60 R5/litc13
  m1=0 -> R6/litc14 m1=2 HUF SHARP (litc14 onset, texture-dependent:
  C4-lead litc18 m1=0); C3 low-u ALL non-HUF; C4/D3 litc12..18 then
  match-absorbs litc10 fixed-37B, no HUF thru R20; B3 run22+R1..R9 ALL
  RAW (R17-both-RAW oracle-confirmed); B2/B4-lead+R winning-never-HUF.
  Proof: Q4-ANSWERS.md Q4b (L43-62). DUT=live oracle.
- Q4c/d/e (ORACLE-GRADE): trailing-R drives m1 via litc; H1
  (litc42/dc0) payload 16/16 REFUSE + index 4 ACCEPT-DIFF + ib SAME +
  footer 11/11 REFUSE + litc EXACT-gate 14/14 incl 41/43; H2
  (litc14/dc1) 20/20 REFUSE ZERO-tolerant (STRICTER than H1; dc
  confound noted); p12 L1-3 pin-10 CONFIRMED, L4 accepts {10,01}
  (Q3 "L1-4 pin-10" REFUTED for L4), L5 {01,10}; text240 HUF classes
  (e00 m2110 litc240 190B / e01 m2101 litc86 103B / e05==e09 m2000
  litc69 112B L5==L9); seq256 RAW x4. Proof: Q4-ANSWERS.md Q4c-e
  (L64-94). DUT=live oracle.
- R10 P0 FAIL-REGRESSION (DUT=M33-dec+M34-enc, dec-only campaign):
  REV-8 8/8 -> both-refused CLOSED (Q1 gate first binary proof) BUT
  469 NEW divergence rows (422 MUT + 47 VALID, removed 0 elsewhere);
  47 valid-row findings = FIRST in R2-R10 (P0). Attribution: 26 e00
  51/59/75B valids = Q1 shape-gate over-fire (Q3 P1-UNSAFE realized);
  21 e05/e09/e01 valids = B1 reject-leg over-fire (P1 single-block
  evidence, L/range misfire). Remedy owed u6x: Q1-regime-narrow per
  Q3-QA (L0-keyed s01-exact) + B1 re-gate (L-field/ds coverage);
  re-fuzz same pools/pinned oracle. Proof: tmp/fuzzdec/round10/
  FUZZDEC-R10.md (verdict + delta + triage + legs). DUT=round10 frozen
  pair (port 6f40761e, oracle 5bd4fef5 R2-R10-identical).
- audit-R16 adversarial pass: Task1 E2b 459->640 = style-delta
  UPHELD (613/640 firstdiff@5 take-point, 27 p==o packing proof,
  640/640 legs exact, 4 p>o bidirectional; PRIMARY u23/M26 S5.7c
  L1-row, SECONDARY u21/M25; u24/u26/u22/u6r/u6q EXCLUDED; ~15%
  COMP-expansion exhaust; lane ticket e01 take-point, not defect);
  Task2 close-7 SPLIT (B1-narrow UPHELD / Q1-carry UNPROVEN) +
  close-8 HELD-as-scoped (transfer-flag since RESOLVED at M34-T5);
  Task3 census DURABLE as UPPER BOUNDS (drain-only, rising HUF
  fraction); Task4 Q3-fold CONSISTENT (+1 wording fix: QE
  "emit-0x40-freely" carries ACCEPTED-not-byte qualifier); Task5
  weakest = Q1-as-is-outside-s01 + refutation experiment (<50
  decodes, QA frozen tag-11 blobs, verdict rule). Proof: tmp/triage/
  CLAIMS-AUDIT-R16.md (Tasks 1-5). DUT=n/a (read-only audit).
- census E1-HUF 78.5%: 13325/16983 oracle-HUF (e00 97.2%); non-HUF
  remainder 3658 (modes 0x000/0x200/0x009/0x040); combos lit-only
  5177 / t+l+d 3165 / all-four 2916 (+10 minors); R-081 lit-HUF wins
  litc=12 cells pinned, tok-HUF min tokc=11 TENSION vs S5.5 (13,14]
  (spec question, not refutation); attack order u32-packer ->
  u33-lit-only n52..64 (NOT e00-n43 lane-out) -> u34-text511 ->
  big-n; NO veto collisions (shape-gate not count-gate). Proof:
  tmp/triage/HUF-CENSUS-R1.md (§1-5). DUT=R6 disk cache (M28c
  membership; durable as upper bounds per audit-R16).
- R6 fullbattery (DUT=M28c, PREDATES u27/u28/u29/u30/u6w — enc
  ceilings only): FAIL-ENC-only, 17731 = 16983+0+640+108 sum-exact;
  E1 -1206 (u21/u23/u24 conversions; e00 +-0 frozen); E2a 0 HOLDS
  CLOSED; E2b 459->640 +181 (e01-skew, see audit line); E2c 120->108
  (runs->zeros TEXTURE FLIP: u26 veto kills runs-E2c, u23 zeros-COMP
  below TIER gates); decode ZERO holds R4->R5->R6; Adv 4->0 CLEARED
  (s313-maxlen port-refuses via M23 u6r arm — port-close PROVEN on
  battery, spot re-probe CANCELLED); COMP 38.7%->42.1%. Proof: tmp/
  fullbattery/round6/DIVERGENCE-R6.md. DUT=M28c frozen (unit 810/0).
- iOS-R2 M34-close DUT: build PASS zero warnings (3 slices);
  558/558 sim + 558/558 host ZERO drift; floors GO (device 7.0 /
  sim-x86_64 7.0 / sim-arm64 14.0 ld-floor); imports set-identical,
  libSystem-only; +6 globals = u29/u30 sections (u6w adds zero);
  new shapes (u29/u30/u6w) prove no-drift only, no absolute sim pins
  yet (same blind-spot class as unit). Proof: tmp/ios/round2/
  IOS-R2.md (§0-5). DUT=M34 tree (enc f3b2fbd1 / dec f1997067).
- refresh16 triage fold: 13 closes (M33/M34 CLOSED-MERGED, u30 TC1
  merge-PROVEN R1/R2-RE-MEASURED, R6 leg, Q4 legs, u31 re-scope,
  c19b evidence, audit-R16, census, u32 wired, s313 closed-on-
  battery, G2 933/0, QE wording APPLIED) + MAILBOX-#16/#17
  SUPERSEDED; 4 new rows (Q4b+ followups, u32-TC2 pending, S5.7c
  L1-ticket, Q1-misfire probe); Q1 = LIVE-HAZARD (merged as-is,
  QA-refuted, probe-before-rework); open 19. Proof: tmp/triage/
  REFRESH16-NOTES.md (deltas + counts + rank + reruns + traps).
  DUT=n/a (triage record).
- u31 HUF-R1 CLEAN NEGATIVE (zero enc.c edits): Cand-A spec-illegal
  (S5.5 all-eq->REPEAT MUST) + NOW measurement-dead (Q4a); Cand-B
  k=11 triple-blocked (R-081 shape-pick data + no packer + S5.2/
  decoder-proof circularity, + tag-11 confounder) + minimal-REFUTED
  (Q4a true minima); row re-scoped to Q4a pins; sequence stands
  (R-081 bisection -> tag-11 probe -> packer-core -> first shape).
  Proof: GAPLOG-u31 VERDICT (L127-151). DUT=u31 lane (zero-edit).
- c19b B2-accept leg DONE-but-UNVERDICTED (excluded M33/M34):
  exhaustive dec.c audit = EXACTLY ONE data-value refusal (u6q 5B
  over-long); S3.10 arbitration = decode-through MUST-accept
  (Q17 precedent); 2-hunk accept-only (predicate + 1-line wire,
  u6v/u6w intact); Task-3 ALL-OK (white-box 6757/4461, flips
  255x3 FAIL->OK out-exact; black-box V-c19/V-normal/V-o79/
  V-zaout all correct; no-new-refuse holds); VERDICT line owed ->
  M35. Proof: GAPLOG-c19b FLUSH2/FLUSH4-5. DUT=c19b lane.
Wall: specfinal + DECISIONS M33/M34 + Q4 + R10 + audit-R16 +
REFRESH16 + census + R6 + IOS-R2 + GAPLOG-u30/u31/u6w/c19b (text) +
MAILBOX tail #16-18 only. No lane .c, no port src, no evidence, no
base search. No commits.

## SPECAPPEND-R7 (backlog fold: audit-R17/R18 + R18 + u32-TC2/c19-B2 Finals + perf-R4 + refresh17 + verdict-r15 + M35-checkpoint)
Role: spec-amender (SPECAPPEND-R7). Normative deltas: NONE — proof-record +
correction-record only; Q1-regime-narrow + B1-re-gate ride the u6x docket.
Full tables: APPENDIX-H-PROOFS.md §§H17-H23 (this dir). v2.md body unedited
(append-only rule). One line each: claim + proof-pointer + DUT.
REFRESH18-NOTES.md ABSENT (ENOENT, fallback refresh17 per brief).
- audit-R17 adversarial pass on R10-P0: P0 CONFIRMED (comparability PASS,
  counts exact, repros live o=ok/p=refused); REV-8 8/8 UPHELD binary-proven
  (triple-agree); 469/422 counts CONFIRMED; split DOWNGRADED to <=26 Q1 /
  >=21 B1 shape-consistent mechanism-unprobed (gates selector-agnostic, no
  per-row arm evidence); Q3-match LOOSE-but-compatible (class, not instance);
  M33-T5 o79-leg CONSISTENT (single-shape pin generalization FALSIFIED);
  refutation experiment Pass0 parse-audit 259 e00 (no build) + Pass1 B1-SKIP
  redrive 280x2. Proof: tmp/triage/CLAIMS-AUDIT-R17.md (Tasks 1-5).
  DUT=n/a (read-only audit).
- audit-R18 adversarial pass on R18 + verdict-r15 + refresh17: R18
  TC1-CONFIRMED DOWNGRADED to TC1-PROVEN port-side (goldens oracle-recorded
  via M34-T5 single-source zero-kept, sweep 132 oracle-owed); TRAIL/R12CD
  REPROVEN UPHELD as qualified (unqualified citation BANNED); verdict-r15
  9/21 HOLD UPHELD (G4 GO-STALE qualifier FLAG owed); refresh17 7/9 closes
  UPHELD (IOS-R2 -> intake-only, R16-probe RE-OPENED complementary);
  S5.2 GAP CONFIRMED (port-side meets S5.3/S2-shape, NOT per-cell Apple
  byte-compare); T5-replay experiment queued at wall-lift. Proof: tmp/triage/
  CLAIMS-AUDIT-R18.md (Tasks 1-5 + traps). DUT=n/a (read-only audit).
- R18 compverify (DUT=M34, FIRST oracle-less round): TC1 PROVEN live
  port-side — 18/18 golden pins (sizes 26/29/30/28/30/34 EXACT, modes/tokc/
  litc EXACT, SELF + PINSEL + e00-RAW legs) + 132 sweep flips / 84 RAW
  (42 HUF-veto litc>10 exact-boundary + 42 TIER-veto, every flip framing +
  counts + SELF-exact); TRAIL HOLDS 0-flip (T 7/7 x3 + grid fire-matrix
  R1-9 COMP / R10+ RAW); R12CD HOLDS-family (lane-exact BLOCKED on inputs,
  75 proxy legs clean, M34 diff = u30-only additive-LAST reasoning);
  L1-ticket DENIED for M34 (e01 frozen everywhere incl p31-60B); unit 933/0
  per-binary identical; ledger 336 POST-COMP + 287 RAW/edge ALL SELF-exact,
  0 refutes; primes BLOCKED (no defs). Label per audit-R18 downgrade.
  Proof: tmp/compverify/round18/COMPVERIFY-R18.md (§1-6 + verdict).
  DUT=M34 frozen (port_cli cee3bfa3).
- u32 SHAPE-R-TC2 VERDICT Final (LANE-FINAL, merge-pending M36): TC1-live +
  EXACTLY ONE interior r==2 (u23-esc3: non-first lit3 + len extra 0x00 FIRST,
  S3.10/S4.3) + trailing R[1,9] + u29-verbatim term (0x40/0x80 ZERO-len +
  0xC0+[R-3]) at 1/5/9, rem>=9, litc<=10; 5/5 golden pins (D1 n45 31B R1 /
  D2 n46 32B R2 / D3 n47 36B R5 / D4 n68 37B R5 litc10 / D5 n65 33B R1)
  full-memcmp x e01/e05/e09 + 126/126 sweep flips exact-count (flip iff
  R<=6/5/4/6) + 8 veto pins, ALL lane-decoded exact black-box; term legs
  RE-MEASURED on u32 shapes (R16 flag); 1721/0 lane checks; priors frozen
  (u30 C1-C6 + u29 T0-T9 sizes x3 + o79 zeros-62880 exact); disjointness
  structural both directions; ident NOT claimed S5.9.a. Proof: GAPLOG-u32
  Tasks 1-4 + VERDICT (L11-235). DUT=u32 lane (throwaway probe, rm after).
- c19b B2-accept leg VERDICT Final (LANE-FINAL, folds into M35): overlong-5B
  len decode-through (S3.10, escape+u full-u32-range); FLUSH4 white-box
  6757/4461 (255x3 FAIL->OK out-exact) + 4 black-box vectors (V-c19 flip /
  V-normal / V-o79-multi / V-zaout intact) carried; FLUSH6 black-box re-proof
  (G_OVL overlong POST-accept 45B exact + D1-normal control + no-regress
  1721/0 corpus through c19 dec incl o79 multi-block exact); accept-only
  direction holds; u6v/u6w untouched; merge T5 must run o79-guard + tag-11
  legs. Proof: GAPLOG-c19b FLUSH1-6 + VERDICT (L9-170). DUT=c19b lane
  (black-box re-run, zero source reads by u32-driver).
- perf-R4 MUSTs (DUT=M33: enc u29 TRAIL 4649 lines, dec u6w 1751 lines; u30
  HELD out, c19 held): determinism PASS (96/96 enc-twice ident); self-roundtrip
  PASS (96/96 + 288 dec rows + forges); oracle MUSTs (a)(b) UNVERIFIED (wall);
  A1-ENC-NOINV PASS (E09>E05 0/40); A2-DEC-LEVELBLIND PASS (skew 1.16-1.32);
  enc-2x may-grow PASS (worst systematic 1.65x runs-reject-path, zeros FLAT,
  e00 FLAT, NO >=2x); dec-no-growth PASS (~1.0x); ceiling-no-cliff PASS
  (T62913 fast-refuse, 4000blk flat); HUF-bearing dec rate GAP (unmeasured);
  A5-RATIO carried INFO. Method: CLI paired A/B (sequential invalidated by
  drift). Proof: tmp/perfmust/round4/PERFMUST-R4.md (§1-6). DUT=M33 frozen
  (port_cli 64bdc139 vs R3 r9 baseline).
- refresh17 triage fold: 9 closes (R10-leg, REV-8-closed-binary, AUDIT-R17,
  R16-probe-supersede, u6x-intake, u32-1R-intake, r15-FLUSH1-partial,
  IOS-R2-second-hand, G2-proven-blind) + #18/#19 SUPERSEDED; P0 row TOP
  (<=26/>=21 + u6x-remedy + R11 owed + M35-blocked + bake warning); Pass0/1
  experiment row (Pass0 BEFORE rework); Q1-gating P1 absorbed into P0;
  REV/ZA pair SPLIT (ZA-415 persists P1); M35 u6x-first c19-folds-in; open 20.
  NOTE: audit-R18 later DOWNGRADED 2 of the 9 closes (IOS-R2 -> intake-only,
  R16-probe RE-OPENED complementary) — see audit-R18 line. Proof: tmp/triage/
  REFRESH17-NOTES.md (deltas + counts + rank + reruns + traps). DUT=n/a.
- verdict-r15 P0 re-grade: 9/21 HOLDS (G1/G2/G3/G4/G7/G9/G10/G13/G15 + wall/
  iOS, NO state flips); G6/G16 DOWNGRADED within red (valid-differential RED,
  0-new-rows gate FAILS); G8 UPGRADED within partial (M34-CLOSED + Q4-minima);
  G2/G4 blindness caveats now PROVEN by R10 (was suspected); percent ~95%
  (DOWN 1: dec 98->96, enc 91->92, verif/publ hold); re-green criteria =
  u6x narrow + R11 (47/47 + 8/8 re-close + 0 new) + Q1-misfire probe;
  §2/§3/§4 now 3-rounds-stale. Proof: tmp/verdict/REFRESH15-NOTES.md
  (Flush 1-4). DUT=n/a (verdict record).
- M35-checkpoint intake (IN-PROGRESS, T2 only): enc-u32 TC2 + dec-c19 B2
  both VERDICT-Final read; port-vs-lane diffs EXACTLY u32 hunks (fwd + want
  u30->u32 LAST + seam route + 566-line section, 0 u31/u33 refs, E2b header
  intact) + c19 region (16 lines + 1-line wire, u6q intact, M23 comment kept);
  u6x zero code cut (dec-c19 separable); wholesale cp done, M23 re-apply +
  gates next. Proof: DECISIONS.md M35 T1-T2 (L1300-1326). DUT=pending.
Wall: specfinal + audit-R17/R18 + R18 + GAPLOG-u32/c19b (text) + perf-R4 +
refresh17 + verdict-r15 + DECISIONS M34/M35 + MAILBOX tail #19-20 only.
No lane .c, no port src, no evidence, no base search. No commits.

## SPECAPPEND-R8 (backlog fold: M35-close + Q5 + audit-R19 + refresh19 + sanitizer-R1 + R7-stage + testlane-green)
Role: spec-amender (SPECAPPEND-R8). Normative deltas: NONE — proof-record +
correction-record only; Q1-regime-narrow + B1-re-gate ride the u6x docket
(M36). Full tables: APPENDIX-H-PROOFS.md §§H24-H30 (this dir). v2.md body
unedited (append-only rule). One line each: claim + proof-pointer + DUT.
REFRESH16-NOTES.md ABSENT (ENOENT, fallback refresh15 per brief — already
folded R7, no new verdict content).
- M35 CLOSED both sides (DECISIONS L1300-1375): enc-u32 TC2 (5735 lines /
  206343B) + dec-c19 B2 (1767 lines); T3 zero-warning; T4 925/8 (m24-u6q-dec
  14/5 + m26-shaper12b-veto 21/3, other 32 green incl L0cap/B1-len/Q1-gate/
  skip/match-wrap/roundtrip); T5 178/178 (u32 5/5 goldens x3 sizes EXACT +
  15/15 legs + 15/15 oracle-IDENT + flip-cell IDENT; c19 12/12 port+oracle
  both-accept byte-exact; o79 79B IDENT + 3 legs; freeze + vetoes); T6 smoke
  PASS; P0-non-growth (zero accept->refuse; all refuse-pins green). 8-pin
  adjudication: 5 overlong-5B refuse-pins M23-class (oracle ACCEPTS, pins
  stale) + 3 trailing-short veto pins M30-class (oracle byte-identical COMP
  31B, pins stale). DUT=M35 tree (enc 5735/206343B; dec 1767 + M23 line).
- testlane re-pin green 933/0 (SECOND-HAND via brief + derived 925+8=933):
  M35 Remaining assigns m24/m26 pin flips to accept/COMP-exact (test lane);
  no direct re-pin record in wall; green state brief-reported, not
  independently verified here. DUT=M35 tree (post-pin-flip claim).
- Q5 P0-mechanism batch (ORACLE-ONLY, 3652/6000 decodes, 0 crash/nondet):
  (a) Q1 SUB-LEG x10 shapes ANSWERED (A1 dual-class counts/positional per
  regime; A2 keyed (led,L0[6],T); A3 lo-sets per ctx; A4/A6 hold; A5
  REFUTED L0[6]=NONZERO n=255); (b) B1-RANGE edges bisected (floor
  knife-edge exact-native, NO u8 cap, 0xFF REF) + MISFIRE MECHANISM
  (fixed-offset L-read parses DATA byte as L on multitok RAW tc>1 ->
  bogus refuse; predicts R10's 21 multitok; u6x: arm ONLY tc==1 +
  tok-pattern + L-form); (c) B2/B3 EXCLUSION NO/NO (B2 decodes-through;
  B3 bo==fo parse-proof B1-side, live-passing Q1-side); (d) N-REGIME
  confirm + 4 corrections (41/3, 91/2-dual, 0222/count, 09-L0[6]-split;
  led never keys N alone; R10's 26 span cells outside Q3-QA); (e) keyed
  discriminant (REFUSE iff known-regime-key AND regime-rule-fails;
  universal separator IMPOSSIBLE; unknown ctx SKIP). Verdict: u6x
  UNBLOCKED. Proof: tmp/queryprobe/q5/Q5-ANSWERS.md (a)-(e) + OPEN-6.
  DUT=live oracle (o5.py fresh harness, oracle-native equivalents).
- audit-R19 adversarial pass on M35: M35 SOUND (merge stands; 8 FAILs =
  intended flips; M23/M30 precedents correctly applied to matching fact
  patterns; legs adequate per M17/M28/M31 method; P0-non-growth proven
  over pin suite + construction, corpus-wide close declared-owed at
  battery); TC2 PROVEN-grade (lane + merge legs agree, 15/15 ident
  stronger than expected, term RE-MEASURED, no Q4b collision, T1 reads
  verbatim); B2 LIVE + 2 minor flags (FLAG-c19a escape-31 merge-side
  point unlisted; FLAG-c19b tag-11 explicit legs implicit-only); P0
  consistent (accept-only cannot grow R10-47); refresh18 7/9 UPHELD +
  2 DOWNGRADED (SPECAPPEND-R6 -> intake-only; Q5-absent VACATED, now
  falsified by Q5 file); S5.2 NARROWED (TC2/B2 record-only byte-compare
  added) still OPEN (TC2/B2-T5-REPLAY queued + sweep + TRAIL/R12CD
  re-compare). Proof: tmp/triage/CLAIMS-AUDIT-R19.md (Tasks 1-4).
  DUT=n/a (read-only audit).
- refresh19 triage fold: 6 closes (Q5-batch (a)-(e); u6x-FLUSH6 repro-heads
  + narrow plan; M35-checkpoint T1-T2 re-scoped u32+c19; SPECAPPEND-R7
  direct + perf-R4 first fold; AUDIT-R19 absent-CONFIRMED; mailqueue-r22
  absent) + #21 SUPERSEDED; P0 RE-SCOPED mechanism-PROBED (P0-Q1 CLOSED
  by Q5(a)+(d); P0-B1 CLOSED by Q5(b)+FLUSH6; P0-exclusion CLOSED by
  Q5(c); P0-REV8 PREDICATE-ANSWERED by Q5(e); u6x-code + R11 remain;
  Pass0 confirmatory; R16 narrowed-but-owed; bake + A5-trap); M35 row
  RE-SCOPED (u6x-first VACATED, separable); M36 RE-SCOPED dec-u6x;
  R19 post-M35; R11 post-M36(u6x); R7 STAGED post-M36; open 24.
  NOTE: folded M35 T1-T2 checkpoint only (close + audit-R19 landed
  after; see M35/audit-R19 lines). Proof: tmp/triage/REFRESH19-NOTES.md.
  DUT=n/a (triage record).
- sanitizer-R1 GO (DUT=M34: enc f3b2fbd1 5158 + dec f1997067 1751):
  ASan/UBSan unit 933/0 macOS (34 binaries, counts identical to M34
  baseline) + strict re-run 34/34 clean; corpus 2082 cells 0 crash/
  sanitizer hits/roundtrip-mismatch (enc 320 ok; dec 860 ok / 902
  refuse fail-closed exit-10); Linux gcc-12 build + unit green
  (933 PASS), ASan+UBSan+LSan 33/34 clean (test_roundtrip LSan-only);
  links libSystem-only, pure-libc undef syms, -pedantic zero warnings.
  Findings: F1 enc-lane low (2 gcc-only -Wmaybe-uninitialized
  lenb[1..2], needs lane triage) + F2 test-lane nit (LSan 20 leaks
  all from test_roundtrip.c harness, zero port-lib frames). Gaps: no
  MSVC/BSD/32-bit; no gcc-13/14; no source-level Darwinism scan.
  Proof: tmp/sanitizer/round1/SANITIZER-R1.md. DUT=M34 frozen copy.
- R7-stage STAGED NOT-READY (GRIND-R7-STAGE): rig cloned 7/7 cmp-SAME
  from R6; oracle pin FIRST-RECORDED 60080c8a (no R6 baseline, new by
  absence not drift; differs from fuzzdec 5bd4fef5 = different
  artifact); provisional DUT frozen (M35-CHECKPOINT pre-gates,
  d02535f3, u6x zero bytes, dry-run-only); one-shard dry-run DONE
  (seeds 0-6, 5432/5432, ENC_DIFF 1586 vs R6-slice 1664 enc-shrink
  via u27/u29/u30/u32, DEC_ZERO_ASYM 153 = expected pre-u6x staging
  signal, wall 300.8s, cache-audit 112/112); campaign BLOCKED on
  DUT currency (M35-CLOSED + u6x merged required; re-stage owed).
  Proof: tmp/fullbattery/round7/STAGE-R7.md. DUT=provisional snapshot.
- MAILBOX #22 tail (SECOND-HAND cross-check only): M35 T1-T2
  checkpoint existed pre-close; refresh18 9-closes/open-24; R7-fold;
  publish-R1; perf-R4; u6x-FLUSH6; Q5-FILED; reconcile warning (Q5
  supersedes FLUSH6 59/75-HOLD + modes-first B1); P0 tally 47+422 in
  tree; R11 blocked on u6x-merge not M35. Proof: MAILBOX.md #22
  L822-869. DUT=n/a (mailbox record).
Wall: specfinal + DECISIONS M35 + Q5 + audit-R19 + refresh19 +
sanitizer-R1 + R7-stage + verdict-r15 + MAILBOX tail #21-22 only.
No lane .c, no port src, no evidence, no base search. No commits.

## SPECAPPEND-R9 (backlog fold: u33-NEGATIVE + u6x-FLUSH7 + audit-R20 + refresh20 + verdict-r16 + MAILBOX-#26)
Role: spec-amender (SPECAPPEND-R9). Normative deltas: NONE — proof-record +
correction-record + wording-record only; Q1-regime-narrow + B1-re-gate ride
M36 (u6x VERDICT pending); L0-COMP decision OWED coordinator, not made here.
Full tables: APPENDIX-H-PROOFS.md §§H31-H37 (this dir). v2.md body unedited
(append-only rule). One line each: claim + proof-pointer + DUT.
REFRESH21-NOTES.md ABSENT (ENOENT); REFRESH20 carried as latest triage.
Q6-ANSWERS ABSENT (3rd miss, via MAILBOX-#26 + u33).
- u33 HUF-A CLEAN NEGATIVE (zero enc.c edits, deliberate): NO pickable cell
  — 13/13 Q4a onset rows e00 lane-out (u1 21->22 REPEAT … u2 41->42
  MINIMAL-HUF 43B … u26 106->107), e00 REJECTED triple-countermanded (S5.7c
  no-finder + census NOT-e00-n43 + triage-R20 NOT-e00-n43; M35-T5 e00 RAW
  n+6 x5; zero e00 COMP path); NON-TRANSFER proven (L0 no-match-parse
  litc==n artifact vs Q4b-C3 match-eats-low-u ALL COMP NON-HUF litc<=12;
  cross-level byte reuse wall-forbidden Q4c EXACT-gate); in-lane
  measured-HUF ALL unconstructible (Q4b-D2 litc14 + Q4e text240 undescribed
  + census n52/n56 R6-pool-forbidden/M28c-stale); B2 no-packer six
  subsystems + B3 identity-unprovable-in-wall + B4 sequencing (packer-core
  round first post-R19, Q6 gating owed); freeze 5735/206343B = M35-close
  verbatim, grep u33 = 0; C11 clean. Sequence re-confirmed: R19 ->
  packer-core -> Q6 -> first shape e01/e05/e09 n52..64; e00-E1 needs
  L0-COMP ticket (coordinator-owned). Proof: GAPLOG-u33 Tasks 1-5 +
  VERDICT L12-166. DUT=u33 lane (zero-edit).
- u6x FLUSH7 2-HUNK CUT + COMPILE + SMOKE (code-only attempt-5; proof owed
  a6): HUNK1 Q1-51B pre-gate (arm iff L0[4] even-nonzero + L0[5]==00 +
  L0[6] pow2 else SKIP fail-open; 59/75 untouched) + HUNK2 B1 modes-narrow
  (arm iff all 4 mode lanes ==0 else SKIP; subsumes no-mode2, kept
  harmless; R10R1 modes~0x40 -> SKIP); c19/u6w-priors untouched; compile
  C11 -Wall -Wextra CLEAN zero warnings; smoke V1 R10R1-analog B1 ->
  ACCEPT ret1 + V2 REV8-Nkill-analog Q1 -> REFUSE ret0, PASS; old-path by
  inspection (V1 pre-hunk FAIL -> ACCEPT; V2 pre-gate arms, A1 refuses). 4
  RECONCILE FLAGS vs Q5/audit-R20 (resolve before/at a6): (i) HUNK2
  modes-first SUPERSEDED by Q5(b) tc==1+tok-pattern+L-form, footer/modes
  UNREAD -> all-RAW ASSUMPTION; (ii) HUNK1 51B-only s01-signature vs Q5(a)
  ctx tables, 59/75 partial-fill + GAP-1 09-led-59B SKIP-unknown; (iii)
  GAP-2 B1 tok-pattern/L-form unpinned -> pin from P1+(b) BEFORE further
  hunks; (iv) L0[6]-boundary probe owed pre-hunk (HUNK1 bakes pow2 =
  flagged extrapolation). FLUSH8 partial in-file (B0 freeze+compile clean,
  zero a6 edits, real-byte batches BLOCKED, minted analogs only). Pass0/R16
  pre-gates STILL UNRUN, urgency CRITICAL. Proof: GAPLOG-u6x FLUSH7 L33-40
  + FLUSH8 L41-43 (partial). DUT=u6x lane dec (M33 base + 2 hunks).
- audit-R20 adversarial pass on P0/refresh20/sanitizer/R8: P0
  mechanism-PROBED UPHELD (fold faithful to Q5); "CLOSED" DOWNGRADED ->
  tables/mechanism closed, attribution PREDICTED (log-derived census +
  oracle-native equivalents; true bytes = Pass0 lane); P0-exclusion UPHELD
  closed; REV8-predicate UPHELD as ANSWERED; GAP-1 re-word "59/75
  partial-fill; 09-led-59B SKIP-unknown"; GAP-2 B1 tok-pattern pin BEFORE
  HUNK1; refresh20 5/7 UPHELD, Q6-absent + REFRESH16-absent DOWNGRADED ->
  time-bounded notes (audit-R19 T3b precedent), close-count 7->5+2, no
  content falsified; sanitizer GO-M34 UPHELD on DUT, transfer REFUSED ->
  GO-M34-STALE, re-run PRE-M36 SHARPENED (unsanitized ~566-line u32 +
  16-line c19 accept-path, ZERO executions; F1 re-triage at re-run);
  SPECAPPEND-R8 second-hand marks HONEST (2/2 genuine; 6 direct
  verified/consistent); testlane-green line HONEST claim UNPROVEN ->
  RED-ON-PINS STANDS; L0[6]-BOUNDARY probe queued pre-hunk (~30 cells <60
  decodes, complements Pass0 + TC2/B2 replay). Proof: tmp/triage/
  CLAIMS-AUDIT-R20.md Tasks 1-5 + verdicts L10-234. DUT=n/a (read-only).
- refresh20 triage fold: 7 closes filed (M35 T3-T6 CLOSED merge-grade;
  AUDIT-R19 SOUND; SANITIZER-R1 GO; STAGE-R7 staged-not-ready pin 60080c8a;
  #22 SUPERSEDED + #23 FOLDED; Q6-absent no-round; REFRESH16-absent
  R15-latest) + R19-bundle -> R20-bundle; P0 row UPDATED (FLUSH6-file vs
  brief-a4 gap flagged; Q5-consumption owed-if-not-done; u6x-first
  RE-WORDED "Q1/B1-affecting dec merges need u6x first"; R11 critical
  path; R19 UNBLOCKED runnable); M35 CLOSED / M36 sole-pending / testlane
  8pin NEW (cheapest close, RED-ON-PINS) / R19 runnable / R11 post-M36 / R7
  staged+re-stage / Q6-owed NEW / u33-queued (packer-core first, then
  lit-only n52..64, after R19); open 26. NOTE: audit-R20 later DOWNGRADED
  2 of the 7 closes (Q6-absent + REFRESH16-absent -> notes) — see audit-R20
  line; r20-cut 5+2. Proof: tmp/triage/REFRESH20-NOTES.md L16-388. DUT=n/a
  (triage record).
- verdict-r16 re-grade (owns #24 grade): 8/21 hard-GREEN (G1/G3/G4-STALE/
  G7/G9/G10/G13/G15 + wall/iOS); ONE flip G2 GO->RED-ON-PINS (M35-T4 925/8:
  5 M23-class + 3 M30-class, zero reverse, oracle-CONFIRMED code, test-lane
  flips owed); G4 GO-STALE APPLIED (audit-R18 T2; corpus PROVEN-blind
  TC1/TC2+Q1/B1, re-baseline owed R7); G6/G8 UP in red/partial (c19 closed
  + non-growth + Q5-mech / u32 merged ident-stronger + R18 census); G12/G17/
  G19 UP in red (+Q5 tables / R4 filed / sanitizer-GO); G16 HOLDS narrow
  red (u6x pre-code at grade — now FLUSH7, re-grade owed); G21 DOWN in red
  (4-rounds-stale); percent ~95% HOLD (dec96 / enc92->93 / ver94 /
  pub54->55); P0-in-tree + u6x-pre-code caps; binary proof capped axis
  zero. Proof: tmp/verdict/REFRESH16-NOTES.md Flush 1-4 L6-56. DUT=n/a
  (verdict record).
- MAILBOX #26 tail (round19 cross-check): u33-NEGATIVE + u6x-FLUSH7-hunks +
  AUDIT-R20 (r20-cut 5+2) + R16-carry folded; L0-COMP decision ticket NEW
  (coordinator-owned, OPEN: L0 stays RAW-only -> e00-E1 wontfix, or
  authorize L0-COMP path as own round; blocks e00-E1 mass + 13 Q4a edges;
  u33 declines to cut); 4 reconcile flags (B1 tc==1-pin, 59/75 ctx-keyed +
  GAP-1 SKIP-unknown, L0[6]-boundary probe); Q6 3rd miss + R19 runnable +
  perf-R5 owed + ios-R3 no-artifact; gate 8/21 HOLD ~95% HOLD; next: a6
  proof + M36 + R11 + R7 + R19 + Q6 + pins + sanitizer-pre-M36. Proof:
  MAILBOX.md #26 L1020-1081 (+ #25 L968-1019 context). DUT=n/a (mailbox).
Wall: specfinal + GAPLOG-u33/u6x (text) + audit-R20 + refresh20 +
verdict-r16 + MAILBOX tail #25-26 only. REFRESH21 ENOENT. No lane .c,
no port src, no evidence, no base search. No commits.

## SPECAPPEND-R10 (backlog fold: Q6 + R19 + audit-R21 + refresh21 + perf-R5 + packer-R1 + MAILBOX-#27)
Role: spec-amender (SPECAPPEND-R10). Normative deltas: NONE — proof-record +
correction-record + wording-record only; Q1-regime-narrow + B1-re-gate ride
M36 (u6x a6-partial filed, a7 real-proof pending); L0-COMP decision OWED
coordinator, not made here; litc-threshold gating DEAD per Q6(c) (record:
replace with (family,k)+margin, not a new MUST). Full tables:
APPENDIX-H-PROOFS.md §§H38-H44 (this dir). v2.md body unedited
(append-only rule). One line each: claim + proof-pointer + DUT.
REFRESH22-NOTES.md ABSENT (ENOENT); REFRESH21 carried as latest triage.
MAILBOX-#27 PARTIAL-STALE on 3 points (audit-R21 FULL Tasks 1-6, not
Task-1-only; pack1 Task-1 FILED, not ENOENT; perf-R5 FILED, not owed).
- Q6 Huffman-attack batch (ORACLE-ONLY, 2374/6000 decodes, 0 crash/nondet):
  (a) R-081 edges e01==e05==e09 BYTE-IDENTICAL 24 cells, RAW->COMP SHARP
  1-step per u (u1..u26 table), single-match parse tc1/dc1/litc=u/m1=0,
  first-HUF NONE<=4000 periodic (coarse grid; audit: grid-relative,
  dense-sweep owed); R-081 datum (litc14+26 RAW here vs litc14 HUF D2/D3
  = counts-never-gate) STANDS; (b) text minima T2-76B/T1-115B/
  T4-L1-85-vs-L5-109 + T3-u256 RAW<=1200 + match-delays-HUF inference;
  (c) litc curve u14-island 75..78/hole 79..81/upper 82+ (Q4a-u14
  CORRECTED) + k-gates-lit-HUF probed + match-absorb R9+; (d) HUF x
  rep-chain DISJOINT on tested families (60/60 + 4/4 + 8/8 + ib-SAME);
  (e) smallest HUF 43B-e00-n42 / 63B-grid-e05-n62 + goldens win63/win43
  hex RT-OK. Proof: tmp/queryprobe/q6/Q6-ANSWERS.md (a)-(e) + Still-OPEN-6
  + verdict L13-163. DUT=live oracle (o6.py fresh harness).
- R19 compverify (DUT=M35, SECOND oracle-less round): TC2 PROVEN live
  port-side (18/18 pins sizes EXACT + 126/216 sweep flips EXACTLY lane
  126/90 + 21/21 vetoes, 0 refutes) + B2 LIVE (6/6 replicas + 13/13 twins
  incl u254 + B1-trio + P0-HOLDS) + durability HOLDS 0-flip (freeze 9/9
  incl o79-guard + TRAIL/R12CD/TC1 proxies) + unit 933/0 FIRST-HAND (live
  re-pin timeline, per-binary identical; CONFIRMS R8 second-hand green) +
  ledger 201 COMP SELF-exact + primes BLOCKED + F1/F2 lane-owned. Oracle
  cross-legs WALL-BLOCKED (M35-T5 178/178 stands second-hand). Proof:
  tmp/compverify/round19/COMPVERIFY-R19.md (§1-6 + delta + verdict L29-236).
  DUT=M35 frozen (port_cli 859b2255, 109720B).
- audit-R21 Q6/u33 cross-verification: rigor HONEST/UPHELD (budget 2374
  verified; measured cores (a)-(e) UPHELD; 5 labels DOWNGRADED a-never/
  b-permanent/d-universals/e-global/e-lane-min; 2 inferences PROBED-not-
  PROVEN b-delay/c-k-gate; minting UPHELD-AS-CLAIMED); Q6<->u33
  CORROBORATED (non-transfer measured, basis UPGRADED Q4b-C3->Q6(a),
  RETIRE litc=14 shorthand, B4 half-satisfied, packer-core-first STANDS,
  B1 resolved-next-round via golden); Q6<->census RECONCILED (mass at
  big-n/text/low-u-random; Q6 no-HUF = census 0-HUF kinds; lane-min
  casualty n52/n56; family-gating converged; tokc-11 STANDS); u34
  LICENSED-target (e05-n62/63B in n52..64 class) with 3 binding
  constraints (packer-core first; exact-shape not edge-gated;
  (family,k) gate); dense-island probe experiment (e05-u8/u14 n60..130
  step-1 ~140 decodes + T3 4pt secondary). Proof: tmp/triage/
  CLAIMS-AUDIT-R21.md Tasks 1-6 L10-284. DUT=n/a (read-only audit).
- refresh21 triage fold: 6 closes filed (u33-NEGATIVE folded ->
  packer-core-queue net-0; AUDIT-R20 folded 5+2 cut; u6x-FLUSH7 a5-hunks +
  5 flags; VERDICT-R16 folded 8/21 + R15 SUPERSEDED; MAILBOX #24+#25
  folded; G4-stale DONE) + 2 time-bounded notes (Q6-still-absent +
  R19-still-absent — BOTH STALE HERE, files landed) + R20-count CORRECTED
  7->5+2; NEW L0-COMP-ticket (4515 cells, 97.2% HUF, data + A/B/C + costs,
  NO position) + L0[6]-boundary-probe URGENT + packer-core-queue (R19 ->
  packer -> Q6 -> first-shape n52..64) + P0/M36/sanitizer updates; open 27.
  NOTE: testlane RED-ON-PINS + R19-runnable + Q6-owed rows all STALE HERE
  (R19 first-hand green + Q6 filed). Proof: tmp/triage/REFRESH21-NOTES.md
  L1-419. DUT=n/a (triage record).
- perf-R5 MUSTs (DUT=M35: enc-u32 5735 + dec-c19 1767; u30+u32 in DUT):
  determinism PASS 96/96 + self-roundtrip PASS 384 + (a)(b) UNVERIFIED wall
  + A1 PASS 0/40 + A2 PASS 1.23-1.77 + enc-2x PASS worst 1.70x (runs
  reject-path; zeros/e00 FLAT; R4-abs runs-e09 0.76x FASTER) + dec-no-growth
  PASS (W4 2.6us/blk vs R4 2.4) + ceiling-no-cliff PASS (L0cap 5ms; over-long
  refuse 3-4ms) + HUF-bearing dec GAP carried + over-long-5B-accept GAP new +
  A5 INFO; worst-case W1-equiv 54.5ms/308MB/s PASS + L0cap/MAXLEN/ALL-L0/
  DEEP-NEST PASS (min-of-11/15, storm tails). Proof: tmp/perfmust/round5/
  PERFMUST-R5.md (§1-6 + files L29-159). DUT=M35 frozen (port_cli.r5 859b2255).
- packer-R1 Task-1 FLUSHED (plan-only, zero enc.c edits): reads done
  (SPECFINAL S2.5/S2.6/S3.1-S3.8/S4.1-Q18/S5.3/S5.5/S5.6 + App-A/C/D/E/R-081 +
  App-G + AMENDLOG-Q1-Q37 + lzmesh.h-API + DECISIONS-M28-M35 + GAPLOG-u31/
  u32-head/u33 + Q6/Q4 + census + REFRESH21 + OPEN-FIXES-r21 + R19) +
  Q6/R19-owed CLEARED + goldens-as-calibration (shapes at merge battery,
  ident decided at merge) + spec pins (S3.7 quantum/canonical/Kraft/maxlen +
  S3.8 two-level chain + deg-two-1bit + S3.5 batch-40 + S3.3 index + S5.5
  MUST-exact/rollback + S5.6 PAD1/PADHI + Q18 + S2.5/S2.6) + build plan
  P1-P4 (tables/header + index/pads + mode-tests + self-tests vs
  R-081/63B/43B shapes) + proof bar (validity-only lane-decode, never
  byte-identity pre-merge) + L0-COMP no-e00-emission. Base M35 5735/206343B
  verbatim. Proof: tmp/implenc/GAPLOG-pack1.md Task-1 L16-86. DUT=pack1 lane
  (zero-edit).
- MAILBOX #27 tail (round20 cross-check): u6x-FLUSH8-HONEST-PARTIAL (minted
  26/26+2/2 green; real 0/47+0/8+0/40 BLOCKED; 3 defect-watch sketches; a7
  docket; wall-ruling brief-carried) + Q6-FILED + R19-FILED + R9-fold +
  R21-fold (6+2, open 27) + audit-R21-PARTIAL Task-1-only (STALE HERE, full
  Tasks 1-6 filed) + packer-UNBLOCKED (R19 port-side done; pack1 ENOENT
  STALE HERE, Task-1 filed) + perf-R5-owed ENOENT (STALE HERE, R5 filed) +
  ios-R3-no-artifact; gate 8/21 HOLD ~95% HOLD (no verdict-owned flips).
  Proof: MAILBOX.md #27 L1082-1145. DUT=n/a (mailbox).
Wall: specfinal + Q6 + R19 + audit-R21 + refresh21 + perf-R5 + pack1 (text) +
MAILBOX tail #27 only. REFRESH22 ENOENT. No lane .c, no port src, no evidence,
no base search. No commits.

## SPECAPPEND-R11 (backlog fold: u6x-LIVE + audit-R23/R24 + refresh23/24 + verdict-r18 + ios-R3 + packer-Task2 + M36-checkpoint + MAILBOX-#34)
Role: spec-amender (SPECAPPEND-R11). Normative deltas: NONE — proof-record +
correction-record + wording-record only; Q1-regime-narrow + B1-re-gate now
LANE-LIVE (u6x VERDICT U6X-REFINE), tree + battery proof ride M36 + R11.
Full tables: APPENDIX-H-PROOFS.md §§H45-H54 (this dir). v2.md body unedited
(append-only rule). One line each: claim + proof-pointer + DUT.
STALENESS FLAGS (2, both FIRST-HAND): MAILBOX-#34 "DECISIONS ends M35 (no
M36)" STALE — DECISIONS carries M36 T1/T2 FLUSH (dec wholesale cp + M23
re-apply, port dec 1879/68842B, T3..T6 PENDING); MAILBOX-#33/#34 "pack1
Task1-only code zero / a4 not started" STALE — GAPLOG-pack1 Task-2
S3.7-tables-R1 FLUSHED (+137 lines, solver STUB, HELD).
- u6x-LIVE P0-CLOSED in-lane (LANE-FINAL, M36-gated): HUNK-A 51B keyed
  N-only (sig passthrough UNCHANGED + in-key tag11/N!=1 FAIL + out-key
  SKIP) + HUNK-B B1 tc==1 (cnt[0]!=1 SKIP, tc==1 leg byte-untouched);
  discriminants zero-loss (B1 tc==1 per Q5(b), L-misread proven br-layout;
  51B key 09/02/{00,04,08}/00/08=02 per Q5(a)+(e), splits s14-n65/tag11/
  N=2); VALIDS 47/47 ret==raw + REV-8 8/8 + MUT-SPOT 43/43 + o79 6/6
  ident + L0CAP green + freeze + compile clean. Gaps: 62880B vector
  absent; B1 hi-leg untouched; keyed sets n=small. Proof: GAPLOG-u6x
  FLUSH10a+b + VERDICT L78-95. DUT=u6x lane (own-rig, coord-authorized).
- audit-R23 adversarial pass on FLUSH9a/R23/ios-R3/R10: recon SOUND +
  reopen CORRECT triple-agree + R11-falsifiable YES + 2 label DOWNGRADEs
  (REAL-PROVEN oxymoron, CONFIRMED-at-F9a early — substance confirmed
  F9b) + thin-tail FLAG; ios-R3 GO-scoped UPHELD + M35-delta CONDITIONAL
  + qualifier-carry MANDATORY; R10 second-hand HONEST zero-unmarked;
  refresh23 weakest-2 (R5 intake-downgrade + FLUSH9a labels/STALE);
  SIB-DIVERSITY fence experiment (THIN/FAT pre-R11, FAT-mismatch REFUTES
  method). Proof: tmp/triage/CLAIMS-AUDIT-R23.md Tasks 1-5 + verdicts
  L15-282. DUT=n/a (read-only audit).
- audit-R24 adversarial pass on refresh24: grade-split 4+1+1 JUSTIFIED
  (4 substance incl R10 corroborated-not-direct + 1 intake + 1 note,
  split honest, open-29 arithmetic holds); SIB-fence fold UPHELD + well-
  formedness FLAG (middle-band exactly-3-sibs-2-fam NEITHER — fix pre-
  freeze, recommend sibs==3->THIN); F9a-narrowing + R5-self-correction +
  ios-qualifier all ADEQUATE, GO-scoped SOUND; TRIPLE-ARM census +
  R11-accept-set probe (freeze on/off-triple inventory; valid-refusal
  REFUTES sufficiency, REV-8-accept REFUTES safety, off-inventory
  DOWNGRADES census). Proof: tmp/triage/CLAIMS-AUDIT-R24.md Tasks 1-4
  + verdicts L15-229. DUT=n/a (read-only audit).
- refresh23 triage fold: 4 closes (AUDIT-R22 FULL + FLUSH9a-recon +
  R5-SECOND-HAND + #28/#29-intake; split 3 substance + 1 intake + 2
  notes) + S5.5-experiment NEW (BEFORE P3) + P3-fallback-flag + L0-COMP-
  addendum-gaps + R21-hygiene + G2-labels-narrowed; open 28. NOTE:
  audit-R23 later DOWNGRADED 2 folds (R5 -> intake-fold, FLUSH9a labels
  + STALE/SUPERSEDED by F9b/F9c) — see audit-R23 line. Proof: tmp/triage/
  REFRESH23-NOTES.md (deltas + counts + P0 + rank). DUT=n/a (triage).
- refresh24 triage fold: 4 substance (AUDIT-R23 FULL + IOS-R3 DIRECT +
  SPECAPPEND-R10 DIRECT + FLUSH9b/9c) + 1 intake (#30/#31) + 1 note
  (Q7-absent; NOT close per T3b); SIB-fence NEW + F9a-labels NARROWED +
  R5 RE-GRADED intake + R23-u6x-row SUPERSEDED + ios-qualifier ENFORCED
  + ios-absolute-pins owed; P0 a7-round-1 HONEST-PARTIAL 30/47+5/8, a8
  AUTHORIZE-OWED zero bytes at grade (SUPERSEDED by F10a/F10b HERE).
  Open 29. Proof: tmp/triage/REFRESH24-NOTES.md. DUT=n/a (triage).
- verdict-r18 re-grade (owns #34 grade): 9/21 HOLDS (G1/G2/G3/G4-STALE/
  G7/G9/G10/G13/G15 + wall/iOS, NO flips); G6/G16 UP-IN-RED (17/47->30/47
  real-byte proof + 27/43 monotonic + freeze + exact blockers B1-17/R8-3;
  F7-regression PROVEN-binary, M36 T5 re-close LOAD-BEARING); G8/G12
  UP-small; G17 UP-IN-RED (R5 fresh basis, audit-grade cite); G2 labels
  NARROWED; G21 DOWN STALER (6 rounds); ~95% HOLD (ver UP-1 94->95).
  PREMISE STALE HERE: DUT=F9c (30/47+5/8, a8-proving) vs F10b LIVE —
  re-grade owed, never cite P0-open premise as current. Proof: tmp/
  verdict/REFRESH18-NOTES.md Flush 1-4 L6-58. DUT=n/a (verdict record).
- ios-R3 M35-close DUT (FIRST direct-measured iOS on M35): build PASS
  zero-warnings (3 slices + host, 12th round) + 558/558 sim + 558/558
  host ZERO drift byte-identical + floors GO (7.0/7.0/14.0-ld) + imports
  set-identical libSystem-only + 138 = 135+3 u32 funcs + sim-arm64 FOR
  REAL; u32/c19 fire NOWHERE (vetoes hold RAW, zero over-long-5B);
  51/51 mutant + 4/4 CLI-cap + 231/231 enc + 14/14 hexpins + 8/8 determ;
  GO all floors + 3 gaps (no device; NO absolute sim pins u32/c19 —
  no-drift-only; 8 flips shape-absence). Grade per audit-R23/R24:
  GO-scoped SOUND (floors + no-regress), M35-delta CONDITIONAL,
  qualifier-carry MANDATORY. Proof: tmp/ios/round3/IOS-R3.md (§0-5).
  DUT=M35 tree (enc 4a99a054 / dec 9d14f2c0).
- packer-Task2 S3.7-tables-R1 FLUSHED (code cut, HELD): appended PACK1
  S3.7 region 137 lines (w23 exact + Kraft gate + canon ascending bit-
  reversed + lengths + solve STUB clean-fail); zero behavior change
  (nothing calls region); solver internals HELD (package-merge steps
  CR-owned, text pins control-flow only); compile C11 clean; u27-u32 +
  terminator untouched; NO header-writer/smoke/tests this round;
  VERDICT owed at merge battery (P4). Pack1-lane enc 5872 lines (M35
  base 5735 + 137). NOTE: MAILBOX-#33/#34 "Task1-only code-zero / a4
  not started" STALE HERE (Task-2 filed). Proof: tmp/implenc/
  GAPLOG-pack1.md Task-2 L88-106. DUT=pack1 lane.
- M36-checkpoint intake (IN-PROGRESS, T1-T2 only): dec-u6x merge
  (Round-24); T1 u6x-LIVE VERDICT verified + port-vs-lane dec diff
  EXACTLY H1+HUNK-A+F9c+H2+HUNK-B+M23 (118 lines; port 1767, lane
  1879) + enc port==lane byte-identical 5735 both (pack1 no-emission
  -> enc untouched); T2 dec wholesale cp + M23 1-line re-apply (port
  wording kept), residual EXACTLY M23 line, port dec 1879/68842B.
  T3..T6 PENDING. NOTE: MAILBOX-#34 "ends M35 (no M36)" STALE HERE.
  Merge-tree enc 5735 vs pack1-tree enc 5872 = separate trees, no
  conflict (pack1 region zero-behavior-change). Proof: DECISIONS.md
  M36 T1-T2 (L1376-1390). DUT=pending (merge tree).
- MAILBOX #34 tail (round27 cross-check): u6x-LIVE P0-closed + R18-fold
  (9/21 HOLD, DUT=F9c STALE — re-grade owed) + R24/audit-R24-fold +
  pack1-hold (STALE HERE, Task-2 filed) + Q7-absent (5th+ miss, probes
  in flight per R24) + M36-pending (STALE HERE, T1/T2 flushed); gate
  9/21 HOLD ~95% HOLD (LIVE lane-side, zero tree movement); next:
  M36-close -> R11 -> P0-verified -> R7 -> L0-COMP-decision. Proof:
  MAILBOX.md #34 L1469-1521. DUT=n/a (mailbox record).
Wall: specfinal + GAPLOG-u6x (text) + audit-R23/R24 + refresh23/24 +
verdict-r18 + IOS-R3 + GAPLOG-pack1 (text) + DECISIONS M36 + MAILBOX tail
#34 only. No lane .c, no port src, no evidence, no base search. No commits.

## SPECAPPEND-R12 (backlog fold: M36-close + audit-R25 + Q7 + refresh25/26 + packer-Task3 + MAILBOX-#37)
Role: spec-amender (SPECAPPEND-R12). Normative deltas: NONE — proof-record +
correction-record + wording-record only; P0 now CLOSED-IN-TREE (M36 T1-T6
green on merged binary, FIRST decoder-differential tree-proof); verified-
close rides R11 + pre-R11 must-checks. Full tables: APPENDIX-H-PROOFS.md
§§H55-H61 (this dir). v2.md body unedited (append-only rule). One line each:
claim + proof-pointer + DUT.
STALENESS FLAGS (FIRST-HAND): MAILBOX-#35/#36 "M36 T3-T6 PENDING / P0 open-
in-tree" SUPERSEDED — M36 T3-T6 FLUSHED CLOSED; #35/#36 "Q7 6th+ miss"
SUPERSEDED — Q7 FILED + audit-UPHELD; #36 "audit-R25 ENOENT / Q7 filed-
grade-only" SUPERSEDED — audit-R25 FILED, cite UPHELD; #36 "Task2-stands /
no a5/header" STALE — Task3 S3.8-R1 filed (lane enc 5983); #35 "R25 ENOENT"
SUPERSEDED — R25 + R26 filed; R25 Q7-absent note SUPERSEDED (audit-R25
weakest-1, R26 re-grades docket); R18 DUT=F9c stays STALE vs LIVE+MERGED
(re-grade owed); audit-R25 "T3-T6 owed / T4 owner @ M36-T5" RE-POINTED
pre-R11 (T5 ran without q1-gate/T4/B1-legs).
- M36 CLOSED in-tree (Round-24 dec-u6x): T3 clean zero-warning + T4 unit
  933/0 EXACT all-34 (M35 925/8 intended flips now pins: m24 19/0 + m26
  24/0; q1-gate 20/0 + q1-skip 17/0 + b1-len 19/0; ANY-regression not
  triggered) + T4b selftest OK + T5 LOAD-BEARING port-redrive (cap 70000,
  transient rm): R10-47 valids 47/47 ACCEPT ret==raw EXACT + REV-8 8/8
  refused (all six 51B: 3 sig + 3 keyed = L0cap ARM cover) + o79-shape 6/6
  identical lane-a8 (all refuse 0/0) + MUT-SPOT 43/43 accept (oracle=ok,
  zero wrong-direction); verdict-r18 bar MET ON MERGED BINARY + T6 smoke
  PASS (e05 live) + racer re-check (dec lane stable 12:54; enc lane MOVED
  11:49->13:03 5735->5983 packer-Task3 -> NOT merged, port enc stays u32
  5735/206343B; audit-R25 timing note SATISFIED pack1-only). Close: dec ==
  u6x-final + M23 line (1879/68842B; residual EXACTLY M23 comment).
  Gaps carried: 62880B vector absent; B1 hi-leg untouched; keyed n-small.
  Proof: DECISIONS.md M36 T3-T6 (L1390-1421). DUT=M36 tree (dec 1879/
  68842B; enc M35 5735/206343B).
- audit-R25 adversarial pass (u6x-LIVE pre-M36 + Q7 rigor): T1 u6x MERGE-
  GRADE process-conditional (counts CLOSE all-arithmetic-exact 47/47+34 /
  8/8 re-close sizes F9b-match / 43/43 16-UP 0-DOWN / census 103=45+58 /
  F9c-baseline REAL control / compile clean zero portrepo; deltas EXACT 17
  B1-side + 3 F8-predicted re-closes, F7 self-caught STRONG; B1 tc==1
  mechanism-PROVEN layout-WRONG SKIP-only-sound + 51B keyed-N-only sound
  fail-open; caveats CARRIED: n-small + tag11-FAIL ZERO traversal + armed-
  B1 ZERO post-fix R10 traversal; gaps (1)-(3) HONEST; T5-soft-spot: 2
  tag11 valids family-UNNAMED, B1 lo-1/hi+1 re-run owed) + T2 Q7 UPHELD
  (890/6000 EXACT, 0 nondet, parity+repro incl D5 independent-PRNG 63B SAME-
  n, negatives owned, K(n)->Q4a + 27+u->Q6a pins EXACT, zero conflicts;
  ACCEPT-11 x HUNK-A = T4 not demerit) + T3 M36-checkpoint FAITHFUL (H1/
  HUNK-A prose double-name NIT only; 118 count SUPPORTS replacement; T2
  1879/68842B + M23-1317c1317 + lane-12:54 VERIFIED; pack1-Task2 timing
  note -> T6 racer owed, SATISFIED at M36) + T4 native-11-x-key experiment
  NEW (weakest = tag11-refuse-in-key ZERO R10 traversal vs Q7 ACCEPT-11
  incl uc2 N=1; script-only zero decodes over filed q7e; F1 in-key-ACCEPT
  / F2 in-key-N=1-DIFF REFUTE branch -> distinguisher/removal pre-R11;
  PASS = all out-of-key + splitting coord -> PINNED R11 prediction; owner
  q1-gate pre-R11, may share triple-arm artifact) + R25 weakest-1 = Q7-
  ABSENT note SUPERSEDED (R26 re-grade: most FOLD, sub-43B + s01-input +
  tokc-11 OPEN — R26 REFINES wider, see refresh26 line). Proof: tmp/triage/
  CLAIMS-AUDIT-R25.md Tasks 1-4 + verdicts L7-232. DUT=n/a (read-only).
- Q7 packer-gating batch (ORACLE-ONLY, 890/6000, 0 crash/nondet): (a)
  higher-u e00 onset 107(u27/28)..114(u30/32)..131..154..170..187..304(u96)
  ..448(u128)..1594(u192), u256 NONE<=2000 (cycle+lcg); u28 island
  107-110H/111-113R/114+H; u96+ m004a->m000a flip; dense-island CLOSED
  142/142 COMP-non-HUF ZERO-HUF (audit-R21 §5 step-1 DONE); T3-4pt EXTENDED
  8/8 RAW (Q6 <=1200 -> 4000 + e00); rule: K(n)-edge gate w/ margin; (b)
  (k,g) JOINT gate REFINES Q6 k-gate (n51 HUF k4 iff g<=2; n60 K5 any-g,
  K6 iff g<=2; litc37 RAW attested; P3 MUST-cost-(k,g)-header; B2 EXACT
  repro); (c) H1/H2 no-class-boundary instance rule (H1a 8/31, H1b 5/31 =
  Q4c-H1 EXACT repro, H1c 22/50, H2a/b 4/31; UNIVERSAL footer/counts EXACT
  + ib-low3 SAME; Q4c-H2-ZERO REFUTED-as-class; Q4c-H2-base negative
  honest); (d) R-081 lit edge CLOSED both sides (K(n) g1: 42:2 45:2 48:2
  51:4 55:4 60:6 65:6 70:8 PREDICTS every Q4a onset; Test4 11..50 = (k,g,n)
  surface) + tok/len/dist edges NEW (20,21]@n175 / (19,20]@n272 / (34,35)
  @n277; m0002->m0012->m0092->m0492; S5.5 (13,14] FAMILY-specific, 3rd
  counts-never-gate instance) + lane 27+u firstCOMP law (u32:59/u48:75/
  u64:91 joins Q6a) + D5 win63-SHAPE repro (independent PRNG SAME-n n62 +
  hole n68 + reflip n71, oscillation 5th); (e) tag-11-r2 ACCEPT EXISTS
  (09/51B bit0 N=2 11-native + NEW N=1 uc2 regime 5 cells + 01-p16 REQUIRED
  + 91-abc) + p12-ctx never-11 MEASURED (extends Q4d to L6/L7: L1-3 pin-10
  + L4-7 {10,01}) + s01 NOT reproduced (~370 screened, P1 stands P1-only)
  + F1 map DISCARDED openly; rule: 11 refused ONLY where regime count/form
  breaks. Still-OPEN 6: island-micro + tokc-11 + dist-texture + s01-input +
  sub-43B + packer-build. Proof: tmp/queryprobe/q7/Q7-ANSWERS.md (a)-(e) +
  Still-OPEN + verdict L14-144. DUT=live oracle (o7.py fresh harness).
- refresh25 triage fold: 4 substance (AUDIT-R24 FULL T1-T5: R24-split
  UPHELD + fence UPHELD + middle-band FLAG + narrowing/qualifier ADEQUATE +
  GO-scoped SOUND + TRIPLE-ARM experiment; u6x-F10a/10b VERDICT-LIVE
  47/47+8/8+43/43 + zero-loss discriminants; VERDICT-R18 DIRECT 9/21 HOLD
  G6/G16-UP G17-UP G21-staler ~95% (DUT=F9c SUPERSEDED by LIVE); pack1-
  TASK2 S3.7-R1 137 lines STUB-HELD) + 1 intake (#32+#33+#34; #34 no-M36 +
  a4-not-started STALE) + 1 note (Q7-still-absent 5th+ miss, probes in
  flight — STALE HERE, Q7 filed); P0 VERDICTED-in-lane (discriminants
  zero-loss; gaps 62880B/hi-leg/n-small; pre-gates CRITICAL++; Pass0/R11
  real close; fences pre-R11) + M36 checkpoint T1T2 (T3-T6 pending, T5
  expanded, sanitizer URGENT) + GAP-2 CLOSED-by-construction + packer
  P3-gated + L0-COMP HOLDS coordinator-owed; open 30. Proof: tmp/triage/
  REFRESH25-NOTES.md (deltas + P0 + counts + rank). DUT=n/a (triage).
- refresh26 triage fold: 5 substance (AUDIT-R25 FULL T1-T4: MERGE-GRADE +
  Q7-UPHELD + M36-FAITHFUL + T4-experiment; SPECAPPEND-R11 DIRECT H45-H54
  normative-NONE + first-hand staleness (now 1-round-stale: M36-T1T2 +
  Task2 folds); M36-CLOSE T3-T6 (build + 933/0 EXACT + selftest + T5 port-
  redrive LOAD-BEARING + smoke + racer pack1-only SATISFIES audit timing;
  SEQUENCING BREACH recorded: sanitizer never ran pre-T3, now owed on M36
  ASAP pre-R11, GO-M34-STALE persists; pre-gates UNRUN "editable" branch
  gone; q1-gate UNRUN re-owned pre-R11; TRUE-79B still needs vector); Q7
  FOLDED (via audit-T2 DIRECT-grade + #36 intake: (a)-(e) ANSWERED, dense-
  island + T3-4pt + bisection + tok/len/dist + higher-u + tag-11-r2 + H1/H2
  DONE, Q7 UPHELD-grade; docket RE-GRADED: Still-OPEN-6 + S5.5-accounting
  REMAIN; audit stay-OPEN REFINED wider: island-micro + dist-texture +
  packer-build stay OPEN too); pack1-TASK3 S3.8-R1 111 lines + smoke-1 OK +
  HELD + M36-excluded correct) + 1 intake (#35+#36; T3T6-pending / R25-
  ENOENT / Q7-miss / Task2-stands / audit-R25-ENOENT / Q7-ungraded ALL
  SUPERSEDED-or-STALE HERE) + 1 note (sanitizer-R2 still-absent 2nd miss +
  pre-T3 breach, NOT close); P0 MERGED-in-tree (audit MERGE-GRADE; post-
  merge must-checks pre-R11: q1-gate/T4/B1-legs + pre-gates + fences +
  sanitizer) + R11 UNBLOCKED TOP + R7 READY re-stage + L0-COMP HOLDS;
  open 29. Proof: tmp/triage/REFRESH26-NOTES.md (deltas + P0 + counts +
  rank). DUT=n/a (triage).
- packer-Task3 S3.8-header-R1 FLUSHED (code cut, HELD): appended PACK1 S3.8
  region 111 lines after S3.7 (lanes 8x32B+nbits + bitmap 32-group nonzero-
  gate + gather ascending scatter-inverse used=8*pop + put LSB-first writer
  + header Kraft->bitmap->gather->meta-freq->a4-lengths-maxlen5->meta-max-7-
  gate->canon->lane0 11x3b meta + 32b bitmap->used i%8 no-re-align); worst
  lane 65+32*5=225b<256 no-overflow by construction; zero behavior change
  (no callers); HELD non-degenerate meta (2+ length-values fail clean on a4
  solver stub; degenerate-symbol headers need solver too; maxlen5 + tx-max7
  both gated); compile C11 -Wall -Wextra CLEAN zero warnings; SMOKE-1
  in-lane round-trip OK (all-8s Kraft-exact 256x8 -> header -> parse-back ->
  re-scatter -> byte-compare: nbits97/32 used256 byte-ident; throwaway
  heredoc driver, binary removed); untouched u27-u32 + terminator + S3.7;
  NO residue/rollback/tests/proof this round; VERDICT owed at merge battery
  P4. Pack1-lane enc 5983 lines (M35 base 5735 + 137 + 111). M36 T6
  correctly EXCLUDED pack1 enc movement (port enc stays 5735). P1 = tables-
  DONE + header-DONE, solver-HELD; P3 stays GATED (S5.5-experiment (k,g)-
  informed + fallback FIRST). NOTE: MAILBOX-#36 "no a5/header" STALE HERE.
  Proof: tmp/implenc/GAPLOG-pack1.md Task-3 L108-131. DUT=pack1 lane.
- MAILBOX #37 tail (round30 cross-check): M36-MERGED P0-closed-in-tree (T3
  clean + T4 933/0 EXACT + T5 load-bearing green on merged binary FIRST
  tree-proof + T6 smoke + racer pack1-only) + audit-R25 (MERGE-GRADE + Q7-
  UPHELD + M36-FAITHFUL + T4; caveats -> T4/B1-legs/overfit owed; R25
  weakest-1 = Q7-absent SUPERSEDED; T4 owner RE-POINTED pre-R11) + R25
  carried (FAITHFUL; P0 row SUPERSEDED by merge) + pack1-Task3 (header-DONE
  solver-HELD; lane 5983 vs port 5735; next enc trigger = P2-P4+proof or
  u31) + R11/R7-run status (R11 UNRUN CRITICAL DUT=M36 + PRE-R11 gate: T4 +
  B1-lo/hi + q1-gate THREE arms + SIB freeze + triple-arm; pre-gates UNRUN
  CRITICAL+ in-tree; sanitizer re-verify+re-run owed c19+u32+u6x; R7 STAGED
  post-clean-dec post-R11-preferred) + gate 9/21 HOLD ~95% HOLD (NO flips;
  UP-pressure G16/G6-STRONG + G12-carry + G8-small + G17/iOS-carry; G21
  12-rounds-stale). Proof: MAILBOX.md #37 L1616-1674 (+ #35 L1523-1565 +
  #36 L1566-1615 context). DUT=n/a (mailbox).
Wall: specfinal + DECISIONS M36 + audit-R25 + Q7 + refresh25/26 + GAPLOG-
pack1 (text) + MAILBOX tail #35-37 only. No lane .c, no port src, no
evidence, no base search. No commits.

## SPECAPPEND-R13 (backlog fold: audit-R26/R27 + refresh27 + verdict-r19 + publish-R2 + packer-Task4/5 + sanitizer-R2 + MAILBOX-#38/41)
Role: spec-amender (SPECAPPEND-R13). Normative deltas: NONE — proof-record +
correction-record + wording-record only; P0 HOLDS MERGED-in-tree (R11 UNRUN,
VERIFYING-conditional NOT triggered); verified-close rides R11 + pre-R11
must-checks (T4 + T5-FROZEN + q1-gate/B1-legs + pre-gates + fences +
sanitizer-M36). Full tables: APPENDIX-H-PROOFS.md §§H62-H70 (this dir). v2.md
body unedited (append-only rule). One line each: claim + proof-pointer + DUT.
STALENESS FLAGS (FIRST-HAND): #38 "9/21 HOLDS ~95% HOLD, next-verdict-owns"
SUPERSEDED — R19 OWNS grade (9/21 NO flips, ~96% UP-1, FIRST-HAND H65);
R26 "sanitizer-R2 still-absent 2nd miss" SUPERSEDED — R2 FILED GO-M35
(pre-T3 BREACH half STANDS); #41 "audit-R27 DRAFT-1 Task1-prelim" SUPERSEDED
— R27 FINAL filed (T1-T4 + verdicts; R12-DIRECT-label flag RESOLVED:
substance-exact 1-source-2-readers, label unverifiable-not-contradicted);
R19 packer fold (Task3-basis) now 1-round-stale (Task4/5 filed) — intake-lag;
R12 M36/Task3 folds now 1-round-stale (R2 + Task4/5) — intake-lag; #40 "a10
ZERO in-file bytes" HOLDS (GAPLOG ends Task5 L175); G21 two counters
(mailbox-16 per #41 vs verdict-7 per r19, STALER agreed); R27 R5-direct
NOTE carries (audit-grade hold).
- audit-R26 adversarial pass (refresh26 + R2 + specappend rigor): T1
  refresh26 5+1+1 ALL UPHELD (R25 restatement EXACT, R11 H45-H54 verified,
  M36 T1-T6 + #37 second-reader, Q7 890-arithmetic + Still-OPEN-6 refinement
  ADOPTED #38, Task3 248=137+111 EXACT, split HONEST open-29 HOLDS,
  sanitizer-note TRUE-then-STALE) + T2 R2-GO UPHELD M35-scoped (933/0 both +
  strict 34/34 + 2698-op corpus + TC2-pinned + B2-540x-executed + lenc-BYTES
  proof; G1-G4 self-disclosed; F2 corroborated-not-proven; GO-M34 -> GO-M35
  REQUIRED; breach STANDS) + T3 R11/R12 HONEST zero unmarked (R11 2 flags +
  R12 7-entry staleness ALL genuine verified) + T4 M36-T5 FAITHFUL 4-citers
  verbatim (six-51B 3+3 + unit pins + T6 racer + 118-line composition, zero
  contradictions) + T5 T5-FROZEN replay NEW (weakest = M36-T5 transient
  single-source tree proof; freeze + rebuild probe + 4 legs + M33 B1 lo/hi;
  F1 row-flip / F2 B1-lo-hi / F3 tree-lane-divergence; owner q1-gate pre-R11;
  zero oracle decodes). Proof: tmp/triage/CLAIMS-AUDIT-R26.md T1-T5 +
  verdicts L10-283. DUT=n/a (read-only).
- audit-R27 adversarial pass (refresh27 + publish-R2 + R19 + Task5 rigor):
  T1 refresh27 5+1+1 ALL UPHELD (R26 restatement exact; R19 9/21 + ~96%
  verbatim + G21 count-note both-sides; R12 fold substance-exact
  corroborated 1-source-2-readers, DIRECT label unverifiable-not-
  contradicted; Task4 verbatim + 301=137+111+53 EXACT; Task5 correctly
  ABSENT post-snapshot; R2 audit-grade; #39 + VERIFYING-conditional
  correctly untriggered) + T2 publish-R2 drift UPHELD spot-4/4 (D1 pins +
  D2 floors + D3 verdict + D4 P0 exact; D6 apifuzz-stale + M36-stale flags
  HONEST; §5 second-hand disclosure honest; 8 unspot-checked + header/
  Makefile legs rest on publish-lane direct reads) + T3a verdict-r19
  citation FAITHFUL 7/7 inputs (M36 + audit-R25 via #37 consensus + Q7 +
  R2 + R26 + Task3 + #37, zero contradictions) + T3b Task5 fold faithful-
  by-correct-absence (fold owed R28; 395=137+111+53+94 EXACT verified +
  coordinator re-scope S3.3-rollback label vs S5.5/S3.12 grant) + T4
  PACK1-COUNT-REPLAY NEW (next-weakest = packer Task2->5 chain, record-only
  transient; freeze + region deltas + no-callers grep + pure-fn spot-checks
  vs spec formulas; F1 delta / F2 callers / F3 spec-mismatch; owner packer
  lane at P4, zero oracle decodes). Proof: tmp/triage/CLAIMS-AUDIT-R27.md
  T1-T4 + verdicts L10-272. DUT=n/a (read-only).
- refresh27 triage fold: 5 substance (AUDIT-R26 FULL T1-T5: 5+1+1 UPHELD +
  R2-GO M35-scoped + R11/R12 HONEST + M36-T5 FAITHFUL + T5-FROZEN NEW;
  VERDICT-R19 DIRECT: 9/21 no flips + G6/G16 up-in-tree + G12 up + G8 small
  + G19 GO-M35 + ~96% UP-1 + blockers/cheapest; SPECAPPEND-R12 DIRECT:
  normative NONE H55-H61 + 7 entries + first-hand staleness genuine;
  pack1-TASK4: S3.5-R1 53 lines + counts-DONE + 301=137+111+53 EXACT +
  solver-HELD + P3-gated; SANITIZER-R2 audit-grade: GO-M35 + c19/u32
  executed FOR M35 + G1-G4 carried + breach STANDS) + 1 intake (#37+#38;
  R26-must-regrade SATISFIED / sanitizer-ENOENT SUPERSEDED / #38 9/21
  HOLDS CONFIRMED by r19) + 1 note (R5-direct still-absent, intake-hold
  carries, NOT close); P0 HOLDS-merged (weakest ROTATED T5-transient ->
  T5-FROZEN; VERIFYING NOT triggered R11-UNRUN per #38; T5-FROZEN vs
  T5-replay-EXTENDED DISTINCT both owed) + post-merge must-checks EXPANDED
  (+T5-FROZEN) + GO-M35 ROLL + G21 count-note; open 30 (+1 T5-FROZEN).
  Proof: tmp/triage/REFRESH27-NOTES.md (deltas + P0 + counts + rank +
  reruns + traps). DUT=n/a (triage).
- verdict-r19 re-grade (owns #39 grade): 9/21 hard-GREEN NO flips (R11/R7
  gate real closes); G6/G16 UP-IN-RED-TO-IN-TREE (FIRST decoder-differential
  TREE-proof 47/47+8/8+o79-6/6+43/43 vs PORT-built decoder; r18 bar MET ON
  MERGED BINARY; audit MERGE-GRADE; F7 repaired; ZERO reverse; NOT verified);
  G12 UP (Q7 UPHELD direct + dense-island/T3-4pt/lit-edge/tok-len-dist/27+u/
  (k,g)/H1-H2/tag-11-r2 DONE + T4 experiment + Still-OPEN-6); G8 small-UP
  (Task3 header-DONE solver-HELD at grade — now 1-round-stale Task4/5;
  STILL PRE-EMISSION, P3 gated, zero merged bytes); G19 UP (R2 GO-M35:
  933/0 both + 2698-op clean + c19/u32 exercised; breach + STALE-1 + ENV-1
  carried; M36 re-run owed); G2 HOLDS (M36 T4 5th leg, caveat carries);
  ~96% UP-1 (dec96->97 lane-proof->in-tree; enc94/ver95/pub55 HOLD; NOT 97%).
  Proof: tmp/verdict/REFRESH19-NOTES.md Flush 1-4 L6-56. DUT=n/a (verdict).
- publish-R2 second release-prep (docs-only, DUT M36): 14 drift items D1-D14
  all fixed (DUT re-pin enc 5735/dec 1879 + IOS-R3 floors + R19 9/21 ~96% +
  P0-in-tree + R18/R19 + apifuzz-stale-flag + sanitizer R1/R2 GO + breach +
  iOS sizes 138 globals + API frozen sha c5f46459 + Makefile verbatim 73 +
  LICENSE-CHOICE dangling removed + B6/B7 CLOSED + B2 merged-verify-owed) +
  blocker register B1-B14 (B1 LICENSE owner UNCHANGED gates G20; B2 P0-
  verify-owed; B3 R11 UNRUN TOP; B4 R7+TWO-BUILD; B5 GO-verdict + §2/§3/§4
  14-stale-at-R2; B8 DERIVATION; B9 cleanup HELD + pins; B10 perf+R2+breach;
  B11 pre-R11 bundle NEW; B12 wrap-rerun; B13 L0-COMP; B14 packer P2-P4) +
  R3 preview + gaps (§5 second-hand disclosure honest; API rests R5-R12
  normative-NONE; audit-R27 T2 spot-4/4 UPHELD). Proof: tmp/publish/round2/
  PUBLISH-R2.md (§1-5 L11-92). DUT=M36 state + drafts (docs-only).
- packer-Task4 S3.5-residue-R1 FLUSHED (code cut, counts-only): appended
  PACK1 S3.5 region 53 lines after S3.8 (lane_of i%8 + residue n%40 +
  suf_residue n%16 + lane_counts/suf_counts full-batch base 5/2 + j%8;
  40/16 restart lane 0); spec pin S3.5 batching ONLY; zero behavior change
  (no callers); compile C11 clean; untouched u27-u32 + terminator + S3.7/
  S3.8; NO rollback/tests/proof/smoke. Pack1-lane enc 6036 (5735+137+111+
  53 EXACT). Proof: tmp/implenc/GAPLOG-pack1.md Task-4 L133-148. DUT=pack1
  lane (zero-behavior-change).
- packer-Task5 S3.3-index-R1 FLUSHED (code cut) + rollback HELD: appended
  PACK1 S3.3 region 94 lines after S3.5 (index_bits minimal ib 1..23 +
  index_size max(4,(7*ib+12)>>3) exact + index_pack 7 LSB-first L0..L6 + ib
  hi5 + gates; pinned by c_code200k ib5 dissection; lane7 remainder);
  ROLLBACK HELD (S3.3 text 223-244 = framing+index only, NO rollback rule;
  pins live S5.5/S3.12 outside read allow; coordinator re-scope owed);
  zero behavior change (no callers); compile C11 clean; untouched u27-u32
  + terminator + S3.7/S3.8/S3.5; NO tests/proof/smoke. Pack1-lane enc 6130
  (5735+395=137+111+53+94 EXACT). M36-exclusion carries (port enc 5735).
  Proof: tmp/implenc/GAPLOG-pack1.md Task-5 L150-175. DUT=pack1 lane.
- sanitizer-R2 GO on M35 (DUT=M35: enc 5735 c605ad41 + dec 1751 e181dbf0):
  ASan/UBSan unit 933/0 both platforms (macOS clang-21 + Linux gcc-12.2
  docker; per-binary EXACTLY M33/M34 baseline, confirms R19 re-pin) +
  strict 34/34 clean; corpus 2698 ops 0-crash/0-hits/0-mismatches (A TC2
  195 COMP lane-pinned sizes EXACT self-decode exact; B B2 540/540 byte-
  identical accept = c19 genuinely EXERCISED + 360 fail-closed + lenc-BYTES
  proof + 0 B2-DIFF; C R10-47 proxies + edges + multi-block incl 62880/
  62881/65536; D mutants fail-closed-or-exact); Linux 933/0 identical +
  F2-pattern trip 806 (=933-127 R1 signature); pedantic clean, libSystem-
  only, pure-libc undefs. Findings: F1 enc-lane low CARRIED (2 gcc-only
  -Wmaybe-uninit lenb[1..2] lines 2143-44) + F2 test-lane nit CARRIED-BY-
  SIGNATURE (frame re-capture ENV-1-blocked) + ENV-1 (staging deleted
  mid-round, no M35 re-run, logs flushed pre-deletion) + STALE-1 (live dec
  moved 1751->1879 = M36 u6x; GO-M35 one-tree-behind; u6x-128 ZERO
  sanitizer executions; never cite GO for M36; pre-T3 breach STANDS).
  Proof: tmp/sanitizer/round2/SANITIZER-R2.md (§1-4 + findings). DUT=M35
  frozen copy (black-box build+run only).
- MAILBOX #38-#41 tail (rounds 31-34 cross-check): #38 (R26 5+1+1 fold +
  R2-GO-M35 FILED + M36-carry + packer/R11/R7; R26-must-regrade SATISFIED /
  sanitizer-ENOENT SUPERSEDED / M36-CONFIRMED / T4-re-point-CONFIRMED; 9/21
  HOLDS ~95% HOLD; G21 13-rounds) + #39 (R19 OWNS grade 9/21 ~96% UP-1 +
  R26 + audit-R26 + R12 + R11-next; R18 DUT=F9c stays STALE; G21 14-rounds)
  + #40 (R27 5+1+1 + R19-carry + Task5 S3.3-R1 + PUBLISH-R2 FILED + R11-next;
  R19/R12 packer folds 1-round-stale; G21 15-rounds; a10 ZERO bytes HOLDS)
  + #41 (audit-R27-DRAFT1 Task1-prelim — SUPERSEDED HERE by Final; R27/R19/
  R2/Task5/a10-absent carry zero-delta; G21 16-rounds; R20 next-verdict
  queued). Cleanup-HOLD + pre-T3-breach + L0-COMP lines HOLD verified all
  rounds. Proof: MAILBOX.md #38 L1676-1727 + #39 L1729-1790 + #40 L1792-1850
  + #41 L1852-1914. DUT=n/a (mailbox).
Wall: specfinal + audit-R26/R27 + refresh27 + verdict-r19 + publish-R2 +
pack1 Task4/5 (text) + sanitizer-R2 + MAILBOX tail #38-41 only. Refresh26
carried from R12 (its R2-absent rows SUPERSEDED HERE). No lane .c, no port
src, no evidence, no base search. No commits.

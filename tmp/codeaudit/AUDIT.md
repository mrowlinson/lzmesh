# AUDIT.md — codeaudit-big: lane code vs SPECFINAL-v2 (FINAL)

Scope: v2 (1145 lines) + AMENDLOG (37) + lzmesh.h + DECISIONS.md vs
impldec/lzmesh_dec.c (693) + implenc/lzmesh_enc.c (1090) + 12 gaplogs.
Wall kept: lane code + SPEC only. No lane files edited. No commits.

Verdict: NOT CLEAN. 7 MAJOR + 9 MINOR + 5 INFO. Fail-closed throughout:
no silent misdecode found; gaps reject (ret 0), never corrupt.

Root cause (most MAJORS): lanes built vs v1 (SPECFINAL.md); v2 closed
many gaps as PROVEN but code only partly re-driven (Q2/Q17/Q18/Q26/Q28/
Q33/Q34/Q35 reflected; Q1/Q3/Q4/Q5/Q6/Q7 NOT implemented).

## 1. API conformance (S1, App C M1)

- PASS: 4-fn + walker shape; no streaming symbols; selector-blind decode;
  invalid->0/0 pre-S0 (Q21); scratch table exact; NULL==explicit;
  enc0=ff, enc1 7B, dec0=0, trunc 0, tiny-prefix, NULL fail-closed (Q11);
  sizer framing-only + END-exact + trailing-0 + bit31 gate (Q9/Q10).
- E-B1 MAJOR-OPEN (S1.3/Q20, enc 27-39 + h): bare 0/1/5/9 vs MUST
  full 0xE00-form at boundary. Declared NEEDS-RULING (enc G1, D5/O3/O4).
  Fix: coordinator ruling; one-line flip if full-form wins.

## 2. Clause-by-clause: decoder

- PASS: S2.1 tags; S2.2 RAW (+ds0, memmove); S2.3 C2/C4/C5/C6 + fo+10;
  S2.4 C6 strict, sizer-END-exact vs decoder-ignore-trailing (+exhaustion
  fallback via cap-stop-first); S2.5 footer order + Q2 modes + hi-bits
  ignored; S2.6 count0-RAW general; S2.8 walk (no total cap, overflow->0);
  S3.9 token parse + rep3-accept + sel5/6/7 grammar-legal (Q17); S3.12
  init/carry; S4.1.b litc==0 (Q18); S4.3 E1 order (Q15) + C13 strict
  cumul-w + C16-before-copy + numeric end-checks (Q13, no order asserts);
  S4.4 clamp/overlap/forward-copy + no speculative bytes (R-014); S4.5
  0-only + cap-prefix + cap-stop order; S4.7 no-sniff; S4.8 END-return;
  S6.3 u32 wrap formula (W29s0l7/L29max classes OK); S6.5 entry gate +
  per-block C3 + no total cap; S7.1 ib 1..23; S7.2 reserved-reject.
- Opens correctly held: R-010 (general rule, gate len0), R-014, R-015,
  R-116, R-018 (predicates only), R-119, U-G1-maxlen11 (enforce 10).

## 3. Clause-by-clause: encoder (shipped RAW path + helpers)

- PASS shipped: single-RAW framing-valid (G10); n=0->ff; n=1 7B; no-trunc;
  src-only MAX gate, reject >MAX no-split (Q22/Q23); M1/M2/M8 posture
  (Q11/Q24); determinism trivial.
- PASS helpers (dead today, merge-ready): hb formula + caps; C1/C2/C3 +
  h1/h2/h3 + LE load (Q25) + 5B zero-ext (Q31); rep/hash probes + maxD
  H2/H3-only + R==H recency (Q27); h1-wins flagged guess (Q26); L1 step +
  VIS AND-gate + anchor (Q28); budgets/doubling/clamp/stop/spend/TEST2/
  tail/caps/precheck; TIER-1/TIER-2; terminator token/class/lc; floors
  (L1 nominal 6 per Q34); score + extralits+1 (Q35); long>38 (R-026);
  L9 H0-exact; backext uncapped; rep-tie lowest; F5 stub + no-claim
  (R-002); modes_pack Q2; footer_emit order; len 5B rule; dist_split
  algebra + sb>=29 zero + wrap; mode_trivial/rollback/const73; PAD1 +
  B-TAB + lane_final; Huffman PM + w23 + doubling + Kraft-exact + canon
  rbit (validity props; optimality ratio-only).
- S5.9 posture conformant meanwhile (one RAW parse; byte-identity
  disclaimed u4d/u6/u6b). S5.9.b label content unstated in SPEC (u6b) ->
  coordinator-owned (E-B11 INFO).

## 4. Memory safety: CLEAN

- Dec: all reads bounds-checked (hdr/footer/payload/replay/match-copy);
  no malloc/statics; size_t overflow guarded; (size_t)-1 internal only.
- Enc: RAW path bounded (MAX-first, n+6 no-wrap); finder/query/extend/
  backext bounded; pm_pass indexing verified vs sizers (9*L*nsym u32,
  2*L*nsym B); static-const tables only (M9 threadsafe).
- No OOB/UB on reachable paths. Latent items are logic, not memory.

## 5. BUG LIST (file:line + clause + severity + fix)

MAJOR:
- D-B1 dec:342-350 S3.3/S3.8/S3.13 (Q3/Q4 PROVEN): fetch fail-closed,
  no lane-index/Huffman-header/table-build. COMP always 0; kills 16M-run,
  min2-ACCEPT, fresh-22, E00-flip vectors. Fix: implement Q3 index-at-END
  + Q4 header chain + S3.7 tables. (GAP F1/H1 declared v1-era; v2 closed.)
- D-B2 dec:354-365 S3.10/S3.9.b (Q5/Q6 PROVEN): lit_run + match_len fail-
  closed, no decode_len escapes, no mc0-accept. Fix: short/escape codec +
  rep 0..6/7-esc + new 0..30/31-esc + ml=mc+2. (GAP L1/L2; v2 closed.)
- D-B3 dec:372-381 S3.11/S6.1 (Q7 PROVEN/Q32): no suffix pass (sel4..7
  fetch-fail), no lane i%8 batch-16, no sb0-advance. Fix: post-4th-
  substream pass per Q7; R-011 corners stay gated. (GAP D1; v2 closed.)
- D-B4 dec:478-502 S2.5 (Q12 PROVEN): C8..C12 count gates ABSENT (no
  predicates/callers). u2-G1 inferred wrong meanings (falsified by Q12).
  Fix: add counts_ok (tok!=0; tok/len/lit<=ds; dist<=tok) + call pre-
  replay. MAJOR-latent (masked by fetch-fail; over-ACCEPTs when it lands).
- D-B5 dec:388-473 S4.1: first-byte emit missing (entry pos 1, pre-token
  literals[0]); replay starts wblk=0; C21 off-by-one vs total identity.
  UNDECLARED in gaplogs. Fix: first-block pre-emit + accounting adjust.
  MAJOR-latent (masked; all COMP output wrong when fetch lands).
- E-B1 enc:27-39 (S1.3/Q20): bare-level API vs full-form MUST. See §1.
  MAJOR-OPEN, coordinator ruling O3.
- E-B2 enc:1025-1066 S5.3/S3.13/S5.4: want_comp=0, COMP never emitted;
  budgets/finder/lazy unwired. Declared BLOCKED (u6/u6b) BUT v2 closed
  G-BOFO/G-MAP/G-HDRBIT/G-LENENC (Q1-Q6 PROVEN) -> 4 blockers actionable;
  true remainder: R-100 fo, G-TERMPAY payload, scheduler, R-002 (ident
  only). Fix: merge re-drive w/ v2 answers; gate TIER-1 on R-100 pairs.

MINOR:
- D-B6 dec:190-192,419 S4.3 (Q14 PROBABLE): mid-loop lit pre-reject vs
  MUST zero-fill-without-pre-reject. Ret-0-identical (dst garbage/App C);
  cap-into-overrun open R-115. Fix: implement Q14 literal w/ R-014 guard,
  or record S4.4-justified deviation + battery gate.
- D-B7 dec:- S4.2: T62912/T62913 ceiling unimplemented; quantity ambiguous
  in v2 text. Declared (G-u3-6). Fix: none until vector pinned. OPEN.
- D-B10 dec:307-312 App B PM-D2: single bytewise match loop vs dual-path
  (wide d>=len). Output-identical, perf-only. Fix at merge.
- E-B3 enc:600-602 S3.9: token() lit&7 allows 4..7, overflows u8; MUST be
  &3 (2-bit; cf term_token cap 3, dec &3). Fix one mask. Latent (no emit
  caller). No gaplog cover: BUG.
- E-B4 enc:531-534 S5.8 (Q33): L5 short clamps Dsb>=0, deviates from
  4*Dlen>Dsb+4+P when next-sb smaller (takes where spec skips). Fix: raw
  signed ds or record + per-cell gate. Latent. (G-SHORTDIR omits clamp.)
- E-B5 enc:507-558 S5.8 (Q36): +1rep0-before-cost vs chain cost->+1rep0;
  steps 5/6 fine order OPEN so interim OK, but disclaimer for order-
  sensitive cells (R-020/R-039/R-044) missing. Fix: add no-claim note.
- E-B6 enc:804-808,907-928 S3.8: meta-degenerate single-value two-1-bit-
  shape unemittable (build fails gate -> rollback; no meta rollback).
  Declared (u5 F2). Fix at emit time: dummy-symbol shape.
- E-B7 enc:734-744 S2.3: comp_gates_ok omits C3 (ds<=MAX). Fix: add bound.
  Latent (glue gates src separately). BUG (trivial).
- E-B8 enc:651-667 vs dec:287-292 S3.12.a: MTF-dedup vs plain-shift;
  lanes inconsistent, v2 silent. Both declared (G-MTF/G-u3-1). Fix: needs
  spec-query (rep-token recents trace). OPEN.

INFO (docs/coordinator, no code fix):
- D-B8/D-B10banners: "SPECFINAL.md only" stale (code cites v2 Qs). Cosmetic.
- D-B9: dec gaplogs stale vs code (u2-G1/G11/G13, u3b G-u3-4): code is
  v2-right, logs describe v1 choices. Re-pin at merge (auditor cannot
  edit lane files).
- E-B9: enc gaplogs stale vs v2 (u4d G-MAP text contradicts code's Q2-
  correct pack; G-BOFO/G-HDRBIT/G-LENENC/G-GROUP closed by Q1/Q3/Q4/Q5/
  Q6; G-E01FLOOR resolved Q34; u2 G-VIS core resolved Q28). Re-pin.
- E-B10: enc banner stale (cites Q26/Q28/Q33). Cosmetic.
- E-B11: S5.9.b label absent; content unstated in SPEC (u6b) and v2.
  Coordinator deliverable (docs), not lane bug.
- Unverifiable transient claims (probes removed): u4d 38-check selftest,
  u5 18/18 probe, u3b smoke, u6b defect probe. Re-run at merge.
- Merge invariants: fetch must guarantee p/n bounds for replay; pm tie-
  break (packages-first) + G-W23NSYM + G-QUANTUM recorded free choices;
  tok16385 tail-race policy scheduler-owned; L9 redundant L<=4 check
  (enc:541-542) dead-but-harmless cleanup.

## 6. Counts + unresolved

Counts: MAJOR 7 (D-B1/B2/B3 shipped-dec shared-root fetch gap; D-B4/B5
latent-dec; E-B1 api-open; E-B2 shipped-enc declared) / MINOR 9 / INFO 5.
Top 8: D-B1, D-B2, D-B3, E-B2, D-B4, D-B5, E-B1, E-B3 (cheapest real bug).
Unresolved (coordinator/spec-query): E-B1/O3 full-form; E-B11 S5.9.b
content; E-B8 recents dedup-vs-shift; D-B7 T62912 quantity; R-100 fo
model (blocks TIER-1); R-002 F5 (blocks byte-identity); carried opens
R-010/R-011/R-014/R-015/R-116/R-018/R-119/R-024/R-057/Q26-guess.

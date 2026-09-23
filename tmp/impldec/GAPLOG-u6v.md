# GAPLOG-u6v — P1-answer implementer (Q1+Q2 rules)

Owner: cleanroom-re u6v. Wall: STAGE-6 BUILD, SPEC-v2 + lane + AUDIT + P1-ANSWERS only.
No port-source, no evidence contact. Prior u6a-u6u landed; u6v fresh (prior attempt died pre-flush).
Target: implement P1-ANSWERS Q1 (e00 REV-8 gate) + Q2 (ZA-415 bulk) rules, prove e00-8 flip + ZA-415 accept + no regressions + compile.

## FLUSH1 — intake (P1-ANSWERS + R8 read)
- P1-ANSWERS READ fully (223 lines).
- Q1 = Rule A1 lane-head active-tag exactly-N (N=1 51B / N=2 59B+75B, tag-11 never) + A2 L0[4] T-gated + A3 L0[8] T-gated + A4-A6 51B L0 bytes. 8/8 REV rows explained; SAFE shape-gated port rules listed.
- Q2 = Rule B1 UNIFIED LENGTH ds-4<=L<=ALIGN32(ds)-4 (port widen) + B2 rep-pre/payload DATA ranges (port drop exactness) + B3 index validated (keep). S3.3.d-skip as BULK FALSIFIED.
- R8 READ (179 lines): REV-8 carried e00 plen==raw; ZA-415 remainder non-slack; R8R1 51B swap@28 / R8R2 L=30 in [29,60].
- dec.c intake started (lines 1-100). Next: read region code (modes/lane/L0 + length/index checks), then implement Q1 gate.
- NO code edits yet. NO commits.

## FLUSH2 — Q1 implemented (A1-A6 gate)
- Read full dec.c (1515 lines): lanes_parse (ib/region/starts), fetch (RAW/REPEAT/Huffman), replay, API glue. No active-tag/L0 gates existed.
- Added lz_u6v_q1_gate() after lanes_parse + call in fetch post-parse (cnt[3]=dc, any_huf).
- Gate: SKIP if !huf or dc!=0 or shape!=51/59/75 (fail-open, p100 N=7 safe). A1: tag-11 refuse + exactly-N (51->1, 59/75->2). 51B: T from inactive-head bit2; A2 L0[4] even/nonzero (+pow2 if T); A3 L0[8] nonzero + lo-nib sets ({1,2,4,a,c} T / {2,3,4,5,9,a,c} !T); A4 L0[0]{09,91}; A5 L0[6] pow2; A6 L0[1,2,3,5,7]==00, L0[9] free.
- Hardening vs P1-SAFE: any_huf required (preserves E-decode unused-lane tolerance); P1 closes 8/8 kept (all 8 Huffman-family).
- NO compile yet. Next: Q2 (need SPEC S3.3 rep-pre/payload + B1 L-field location).

## FLUSH3 — Q2 implemented (B1 reject leg + B2/B3 pins)
- Read: SPECFINAL-v2 S1-S4 (S3.1-S3.13 fetch/lanes/Huffman/token/len/dist), AMENDLOG Q1-Q8, lzmesh.h, DECISIONS M1-M2, GAPLOG-u6t (SQ-u6t-1/2 queries, zero code), GAPLOG-u6u (s313, unrelated). u6t ZA S3.3.d-skip hypothesis FALSIFIED by P1 (bulk decodes through).
- B1: added lz_u6v_b1_gate() (ds/blk/bo/fo/modes/cnt) + call in comp_block pre-fetch. Shape-narrow: bo==fo + no-Huffman + dc==0 + br>=3 + tok pattern ((tok&0xE0)==0xC0 && (tok&7)!=7); L=u8@11 or FF+u16@12..13; enforce ds-4<=L<=ALIGN32(ds)-4 else FAIL. REJECT leg only (Apple also refuses out-of-range: safe). In-range continues (accept leg = replay widen/clamp GAP, needs oracle — R8R2 in-range L=30 still refused by replay S3.10/S4.4 path; cannot close in-wall).
- B2: VERIFIED already-compliant (fetch/replay have zero data-value exactness on rep-pre/payload; only structural) — pinned comment in fetch, no behavior change. Per-field (floor,cap) sweeps = oracle followup (outside wall).
- B3: VERIFIED already-compliant (lanes_parse validates ib/region/starts-sum, pads ignored) — pinned comment, no behavior change. Narrow skip-iff-unused NOT implemented (P1 UNTESTED + LOW-VALUE + v2-violating per u6t).
- Next: verify (e00-8 proof counts + no-regress reasoning) + compile.

## FLUSH4 — verify + no-regress + compile (FINAL u6v)
- e00-8 proof (code-level, P1 per-row map vs gate): s01/s04/s09/s15/s07-sp 51B 0-actives (N=1 want) -> A1 FAIL (5); s07p 59B 2->1 (N=2) -> FAIL (1); s11 75B 2->1 -> FAIL (1); s02 L0[8]=00 lo-nib 0 (both T-sets) -> A3 FAIL (1). 8/8 close via (ii)N+(iii)L0[8]. Tag-11/A2/A4-A6 true MUSTs, 0 carried rows. No oracle/evidence run (wall); counts from P1 disposition + gate logic.
- ZA-415: 0/415 closed in-wall. B1 reject leg adds ONLY Apple-agreeing refuses (out-of-range); R8R2 in-range L=30 still refused by S3.10/S4.4 replay path (accept leg = replay widen/clamp GAP, oracle-needed). B2/B3 zero behavior delta. Bulk (B2 per-field floors/caps) = oracle followup per P1.
- No-regress: Q1 narrow (Huffman + dc0 + 51/59/75 shapes; p100/other SKIP; valid bases s01/s02/s07p/s11 carry correct N/L0 per P1, pass). B1 narrow (bo==fo + noHuf + dc0 + tok pattern + out-of-range only; valids in-range pass; non-B1 SKIP). B2/B3 comments-only. A4-A6 s01-context-only per P1 — battery-gate recommended at merge (unresearched 51B valids could differ; P1-flagged).
- Compile: `cc -std=c11 -Wall -Wextra -fsyntax-only` OK zero warnings (COMPILE-OK, this session, zero writes).
- Files: lzmesh_dec.c (Q1 gate + call, B1 gate + call, B2/B3 pins) + GAPLOG-u6v this file. No commits. Wall kept (SPEC-v2 + lane + AUDIT + P1 + R8 + h/M1-M2 + u6t/u6u gaplogs; no port-source, no evidence/bins/oracle).

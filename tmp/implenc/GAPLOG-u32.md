# GAPLOG-u32 — encoder E1-NONHUF-R1: TC1 + ONE interior-r2 (u23-esc3 live) + trailing-R term

Owner: enc-u32. Scope: `lzmesh_enc.c` NEW u32 region ONLY
(want_comp arm + encode seam + appended u32 section) + this log.
No commits. Priors frozen: u19/u21/u23/u27/u28/u29/u30 funcs verbatim;
terminator region untouched (E2b CLOSED compverify-grade).
No search outside lane. No port src. No evidence. No oracle
(merge decides ident; lane-decode black-box, zero source reads).
C11 -Wall -Wextra clean. MANDATORY real-decoder proof per flip.

## Task 1 — reads + non-HUF sub-shape pick (FLUSHED)

- Census (HUF-CENSUS-R1, M28c-DUT upper bounds, R16-durable):
  E1 16983 = HUF 13325 + NON-HUF 3658 (e00 126, e01 1122,
  e05 1203, e09 1207). Non-HUF oracle block modes: 0x000
  all-RAW 2200, 0x200 dist-REPEAT 601, 0x009 lit+tok REPEAT
  542, 0x040 len-REPEAT 379, rest small. Kinds: runs/runs-v1
  337/337 non-HUF, edge-v1 ~0/215, mixed-v1 0, zeros-v1 0/21,
  small-n 24-100 mostly non-HUF e01/e05/e09. k-shape NOT in
  footers (payload-decode gap).
- Port side on those cells: E1 = port-RAW (n+6) vs oracle-COMP
  by definition (R6 findings.jsonl ENC_DIFF + p_len==n+6).
  So target = oracle-COMP non-HUF (all-RAW/REPEAT modes)
  where port emits RAW n+6.
- Triage (OPEN-FIXES/REFRESH15 r15): u29 TRAIL PROVEN R1/R2
  scoped (96/96 ident R17); u30 TC1 Final merge-pending
  (short-bearing-live + R[1,9] term); wider-trail gap R3-R9/
  gap/lead fail-safe OPEN (SPOT-12 + FAILSAFE-42); R>=10/HUF
  trailing + k>10/lit-HUF + e00-E1 = Huffman lane (out);
  seq/text = scheduler+HUF (out); U23-TOKREPEAT + rem<9
  analogs = sibling-owned (out).
- u31 veto map (respect): u28 n29 litc11->RAW; u27 lead-12+A30
  litc13; u30 R8-on-3-live-lit litc11; u29 R>=10->litc>=11
  ->RAW. All = TIER/trivial-HUF fail-safes, R16-durable.
  u32 must shape-gate (not count-gate) around trailing
  contexts + carry trivial-HUF vetoes (litc<=10 etc).
- R16 audit: E2b-growth style-delta (no defect); u30
  R1/R2-inherit ASSUMED-until-T5-re-measures (FLAG: u32
  must re-measure term legs on u32 shapes, not inherit by
  citation); Q1-carry UNPROVEN (dec lane, not mine);
  census durable as upper bounds, HUF fraction rises as
  non-HUF drains.
- Q3 (dec-side, zero emission data): QA regime table + P1-
  UNSAFE (tag-11/N=1 refutes, s01-scope rule); QE R1-0x40
  lenient ACCEPT / R2-0x80 REFUSE / oracle emits modes-00
  (ACCEPTED-identical, not byte-identical per R16 wording
  fix). Q4-ANSWERS.md ABSENT (ENOENT, allowed path).
- PICK (ONE narrow non-HUF shape): SHAPE-R-TC2 = u30-TC1-live
  + EXACTLY ONE interior r==2 (u23-G2 esc3 lit pair, the
  mechanism u30 Task-2a deferred as "wider") + trailing R
  in [1,9] + u29-verbatim small-R terminator, L1/5/9,
  rem>=9 every live take, litc<=10 (trivial-HUF vetoes).
  Lead-short/multi-r1/adjacent/blocked-live stay future.
  Rationale: first u30-gap item (interior-r2+term combos);
  single new token rule (esc3, u23-proven); all-RAW oracle
  mode family (small counts -> S5.5 n<=10 RAW); disjoint
  from u30 (V-interior2 veto) + u23 (trailing veto) +
  u29 (all-long-live) + u19/u28 (mn>=3) + u21/u27
  (last-long/trailing vetoes) by construction.

## Task 2a — u32 shape plan SHAPE-R-TC2 (FLUSHED)

- Parse: maximal short-run tail (u30 scan) -> live runs[0..nl)
  + trailing R in [1,9]; live takes at long-run 2nd bytes
  (shorts are pending lits, no takes); NO takes in trailing
  suffix; terminator covers R (u29-verbatim class).
- Live legality: run0 r in {1,2} (direct lit, u21 rule);
  interior r==1 (lit2, U21-LIT2); interior r==2 EXACTLY ONE
  (n2==1: non-first lit3 + len extra 0x00 FIRST in its token
  slot, S3.10/S4.3, u23-verbatim rule); adjacent shorts -> 0;
  zero r2 = u30-owned -> 0; multi r2 -> 0 (future).
- Len lane per-token [lit-extra?]+[len-extra?] (S4.3, u23
  precedent: esc3 0x00 precedes that token's mc extras);
  term [R-3] iff R>=3 last (u28 pin). LIT/T0K/REPEAT folds in
  stream order (u24 pattern); trivial-HUF vetoes (litc<=10
  family, u31 map respected); bo==fo; TIER via comp_keep.
- Term class by R (u29-verbatim): R==1 tok 0x40 / R==2 tok
  0x80 (ZERO term len bytes) / R>=3 tok 0xC0 + ONE len R-3.
- Identities: live lits = sum over long runs (pend+1, pend==2
  -> 3 on the esc3 token); term lits = R; consumed = litc
  (C18); tokc = nLongLive+1; lenC = liveExtras + esc3 + (R>=3);
  distc 0; bo==fo.
- Gates: kk>=2; nl>=1 with >=1 LONG live run + n2==1 (implies
  >=1 live short); R in [1,9]; last live take rem>=9 (takes
  monotonic -> single check); L1/5/9; rep floor on shortest
  LONG live take (u21 rule).
- Disjointness (structural both directions): u30 interior-r2
  veto (->0 on u32 shapes; u32 n2!=1 ->0 on u30 shapes);
  u23/u21/u27 trailing vetoes (->0; u32 needs trailing R);
  u19/u28 mn>=3 (->0; u32 mn<3); u29 all-long-live (->0; u32
  live has shorts); periodic overlap safe by want-order LAST
  + seam else-route. New labels: none (U29-R1ABS/U29-CLASS
  inherit for R1/R2; R16 FLAG: re-measure term legs on u32
  shapes at probe, not inherit-by-citation).
- Freeze plan: u30 C1-C6 + u29 T0-T9 goldens (sizes x3) +
  u19n24/u21n25/u23n30+n28/u27A1+Bn/u28n39/run22/altAB/AABA/
  p9/o53/o79/sliver/enc0/enc1/bare+e02 (exact where recipes
  known, structural-family u32_want==0 elsewhere);
  u32_want==0 each. MANDATORY real-decoder verify (M28/M31).

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u32_want/u32_emit fwd decls after u30 decls. No other lines.
- Hunk2: want_comp !is_run arm now ... -> u29 -> u30 -> u32
  (was ... -> u29 -> u30-or-0). Prior arms verbatim.
- Hunk3: encode else route: ... u29 ? u29_emit : u30 ? u30_emit :
  u32_emit (was blanket u30_emit). Prior inputs route identically
  (frozen bytes); only u30==0 reach u32_emit. Doc comments
  re-pinned (want LIVE list + seam header u32).
- Terminator region untouched (u25/u28 frozen, E2b CLOSED).

## Task 2c — hunk4 u32 section (FLUSHED)

- Appended u32 SHAPE-R-TC2 section (~440 lines) between u30_emit
  and the u25 header (terminator region untouched): tc2_layout
  (maximal short tail + u30-live scan + n2==1 + esc3 litf=3 +
  S4.3 len order + R in [1,9] + last-take rem>=9 + term class
  by R + 3x trivial HUF->0 + u64 bo guard), want (L1/5/9 +
  long-live rep floor + comp_keep), emit (header + lit
  live+trailing + tok live+term with REPEAT-once guards +
  len S4.3 per-token [esc3-0x00?]+[mc-extras?] + [R-3] iff
  R>=3 + footer + END, invariant-checked).
- Reuse (untouched): u3 floors, u4 modes/gates/pack/footer, u7
  token_rep/escape_write/keep/header, u19_runs/RMIN. No new
  grammar (u23-esc3 + u30-live + u29-term glue, all spec-pinned).

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o /dev/null` PASS, zero warnings (hunk4 complete).

## Task 1R — storm-resume (FLUSHED)

- REUSED 100%: hunks 1-4 + Task 5 compile (no re-edit, no
  re-probe). Persist check: u32 section @4807+ (tc2_layout +
  want + emit) PRESENT; seam u30->u32 intact (verify by build).
- Census: NON-HUF 3658 PRIMARY (e00 126 / e01 1122 / e05 1203 /
  e09 1207); modes 0x000/0x200/0x009/0x040. Shape TC2 = u30-TC1
  + ONE interior r2 (esc3) + R[1,9] term, disjoint by construct.
- Q4 READ (was ENOENT at Task 1): Q4a minimal-HUF bounds respect
  (single-symbol never HUF, k=11 REFUTED, min litc=42 u2 /
  litc=14 e05-fam); Q4b veto-consistent (C1-k11-R0 RAW agree,
  small-core 65/65 RAW, run22+R1..9 RAW); Q4c HUF+match stricter.
  TC2 litc small (<=10 veto) stays non-HUF side. No shape change.
- c19b: FLUSH5 FINAL present, NO ## VERDICT (SECONDARY owed:
  re-run B2 checks + append VERDICT-or-defect, no dec edits).
- Next: Task 3 decoder-proof (hand vectors + freeze goldens).

## Task 3 — flips + legs + lane-decode (FLUSHED)

- Throwaway probe (probe.c + dump.c + objects + binary in
  tmp/u32probe/, DELETED after). All builds zero warnings
  (-Wall -Wextra). Links enc lane + sibling dec-lane object
  BLACK-BOX (compile-only contact, ZERO source reads).
  Total run: 1721 checks, 0 fails (round 2; round-1 6 fails
  were a probe-side golden bug: len escape for r30 written
  0x17, correct 0x14 = mc-7 = 20 — zero code touched).
- Flip pins (full-golden memcmp, hand-derived from S3.9/S3.10/
  S4.3/S5.3/S5.5 + M28 pin): D1 [A30,X2,B12,Y1] n45 31B R1
  modes 0x00; D2 [A30,X2,B12,Y1,Z1] n46 32B R2; D3 [A20,X2,
  B20,Y1,Z1,W1,V1,U1] n47 36B R5; D4 [P1,A30,X2,B30,
  5-trail] n68 37B R5 litc10-boundary (run0-r1); D5 [X2,A30,
  Y2,B30,Z1] n65 33B R1 (run0-r2 direct 0x87). All x e01/
  e05/e09 identical: layout outs EXACT, want==1, emit==
  golden, seam==emit, tag01 + END, framing/ds/bo==fo/footer/
  walk pins, lane-decode exact (ret==n + memcmp),
  determinism, cap(need-1)->0 + cap(need)->need; e00 RAW
  n+6 + want==0. NULL==explicit on D1 e05; bare5/e02
  reject 0.
- Term legs RE-MEASURED on u32 shapes (R16 flag, not by
  citation): R1 (D1,D5 tok 0x40 ZERO-len), R2 (D2 tok 0x80
  ZERO-len), R3+ (D3/D4 R5 tok 0xC0 + [R-3], sweep R3-R6)
  — every leg lane-decoded exact black-box.
- Veto pins (want==0 x3 + e00): V-multi (n2=2), V-adj
  (adjacent shorts), V-R10 (R=10), V-blocked (rem 3<9) ->
  seam RAW n+6 + round-trip; V-exact ([A30,X2,B30] n62,
  u23-owned) -> seam COMP tag01 + round-trip (no size
  pin); V-tier2 ([A9,X2,B9,Y1] n21: layout VALID bo18
  modes 0x40 lenB1, TIER-2 28>21 fails — TIER relation
  pin); V-u30zero (C1 shape, n2=0 -> layout 0).
- Sweep 216 cells (4 live configs x R1..9 x 2 trail
  patterns x 3 levels): 126 flips / 90 vetoes EXACT-count
  (live_lits 4/5/6/4 -> flip iff R<=6/5/4/6, litc<=10).
  EVERY flip: TIER-keep + tag01 + seam==emit + walk==n +
  lane-decode exact + determinism. Every veto: want==
  TIER(layout) relation holds; seam RAW n+6 + round-trip.
- Oracle-accepts DERIVED (no oracle contact): canonical
  COMP (C2-C6/TIER/Q18/modes/counts/bo/walk) + S1.4 shared
  decoder + Class D zero. All 141 u32 COMP emissions (15
  pin + 126 sweep) lane-decoded exact black-box (M28/M31
  lesson). Merge battery decides ident.

## Task 4 — byte-freeze check (FLUSHED)

- Code: only u32 decls + want arm + seam route + 2 doc
  re-pins + appended section touched (additive +
  routing-last); u9-u31 funcs verbatim; terminator region
  untouched (E2b CLOSED).
- Bytes (same 1721/0 run): u30 C1 26B / C2 29B / C3 30B /
  C4 28B / C5 30B / C6 34B EXACT sizes x3 + legs; u29 T1
  25B / T2 28B / T3 28B / T4 27B / T5 29B / T0 28B / T9
  34B EXACT sizes x3 + legs; u19n24 25B; g2b (u23-class)
  29B; u21-class rep COMP round-trip (no size pin);
  u27A1 n33 27B + u27B n35 30B; u28n39 32B; run22 23B;
  altAB23 24B; AABA100 28B; p9n100 tag01 + fo==bo+5 +
  legs; o53 53B + o79 79B + sliver 16394 41B at e00
  (walk==n + decode exact); enc0 FF / enc1 7B RAW;
  bare5/e02 reject 0. u32_want==0 on EVERY prior cell
  (bare 1/5/9 + 0).
- VERDICT: all prior paths byte-frozen except the intended
  E1 flips. Disjointness structural both directions
  (interior-r2 + trailing vs u30-V-interior2 / u29-all-
  long-live / u19-u28-mn>=3 / u21-u23-u27-trailing-veto).

## VERDICT

- SHAPE-R-TC2 LIVE: u30-TC1-live + EXACTLY ONE interior
  r==2 (u23-esc3: non-first lit3 + len extra 0x00 FIRST,
  S3.10/S4.3) + trailing R in [1,9] + u29-verbatim small-R
  terminator (0x40/0x80/ZERO-len + u28-proven 0xC0+[R-3])
  at 1/5/9. 5/5 golden pins + 126/126 sweep flips
  lane-decoded exact black-box; 1721/0 lane checks; C11
  -Wall -Wextra clean; no commits; scratch deleted.
- Expects merge compverify: interior-r2+trail E1 cells flip
  ENC_DIFF -> byte-ident (R>=3, proven term) or ident/
  style-delta (R1/R2 legs, re-measured on u32 shapes);
  self + oracle-accepts + p_dec_o legs decide validity.
- Gaps: multi-r2/adjacent-live + term combos; blocked-live
  (rem<9) + trailing; R>=10/HUF trailing (Huffman lane);
  k>10/lit-HUF + e00-E1 (Huffman lane, Q4a minima
  respected); seq/text general (scheduler + HUF);
  U23-TOKREPEAT + rem<9 analogs (sibling-owned);
  U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited; p33+
  (U18-PMAX).
- Byte-identity NOT claimed (S5.9.a).

# LANE-E1. keepgate exact-est. 2026-09-23.

STYLE: caveman. numbers-first. no filler.

## 0. outcome
- branch lanes/e1-keepgate. base aa250e58.
- rescore-d 585 FAIL: fixed 0. same 582. changed 3. new 0.
- changed 3 tag-fixed C/S->C/C (bytes differ, Huffman emit owed): s08-n53 e01 S59->C58 oC53. s14-n53 e05 S59->C59 oC52. s15-n53 e05 S59->C59 oC54.
- D4 leaks 0/7 fixed (still oS/pC rev). orphans 16/16 agree preserved.
- E2 kills 5,6 S66->C63/C65 tag-fixed. P8 PASS.
- smoke 1232/1232 PASS. buckets {}. 268.8s. e05.
- unit exit 0. build zero warnings.
- D1 16/16 S/S preserved. P6 B6 n50/48/47 frozen. P7 R1 C28 + s03n46 S52 preserved.

## 1. change. port/src/lzmesh_enc.c only
- new lzmesh_e1_est_total before u37_build. lit Huffman est + table + suffix lanes.
- Huffman: freq256. u4_build maxlen10 (w23 + double + Kraft exact). data bits.
- meta: bitmap + gather vals/used. mfreq11. nz<2 degenerate 2x1b. else ladder qm3/4/5 (D3 5-clause gap, no smooth used<200).
- rollback: 73+data+packed >= 8n -> RAW. n<=10 RAW. all-equal REP. Kraft fail RAW.
- lanes: bitc[0]=33+32. packed i%8. data i%8. suffix slot%8 sb. laneb ceil. payload sum. idx pack1_index_pack. bo=9+tokB+lenB+distB. fo=bo+payload+idx. total=fo+11.
- gate u37_build: Q1 + TIER-1 + Q18 kept. TIER-2 replaced: Huffman path est<raw (n+6) keep else bail. RAW path comp_keep (TIER-2 preserved).
- emit unchanged RAW (keep-only, no Huffman emit). STORE identical on bail.
- owned lines: u37_build keep + new helper. parse/finder/tables/emit untouched.

## 2. P1-P8 verdicts
- P1 alpha n60 e05 s1234: TAG-PASS. 0 REV. k3/k4 S/S (already agree pre-fix). k2 C59/C58 CC-DIFF (lens differ). LENS-CONFLICT: memo predicts port 58->59 via keepgate. black-box: port parse tok9/lit12 vs oracle tok10/lit11 (1 token diff). keepgate can't change parse. needs E3/E4 parse. evidence: P1 ladder rerun.
- P2 s45 E1: FAIL. k0 oS51/pC46 rev (not fixed). k4+ C/C tags agree (C43/C37 lens differ). flip edge k4 oracle-side only (port always C). needs tok/dist tables + parse. evidence: e12 E1 rerun.
- P3 E2 weaken: TAG-PASS. kills 5,6 S66->C63/C65. base..kills4 stay C (CC-DIFF). LENS-CONFLICT: memo approx 60/61. ours 63/65 (+3/+4, RAW emit vs oracle HUF). needs Huffman emit for exact lens. evidence: E2 rerun.
- P4 maxL pair: FAIL. s45 maxL12 pC46 (should S). G maxL11 pC56 (keep). both C, not opposite. lit-only est s45 50<51 (keep by 1B). needs tok/dist tables + parse. evidence: P4 pair rerun.
- P5 retest 23: PARTIAL. orphans 16/16 AGREE. leaks 0/7 (rev). 16/23, not 23/23. leaks need full est+parse (E3/E4). evidence: retest.py PORT=e1.
- P6 no-touch: PASS. B6 n50/48 C49 + n47 S53 frozen. k6+ S/S frozen (P1 k6/8/32/256). high-alpha S/S frozen. e00 untouched (u37 GEN only). evidence: B6 trunc + P1 ladder.
- P7 est-not-margin: PASS. R1 28/27 C28 IDENT kept. s03n46 S52 IDENT bailed. evidence: R1 + s03n46 enc.
- P8 stricter reject: PASS. kills 5,6 read C (63/65), not S. exact-est loosens weak side, never stricter. evidence: E2 kills rerun.

## 3. APPLIED-HINTS
- BYTEEXACT sec5: mode select (0 RAW, all-equal REP, n<=10 RAW, Huffman else, rollback 73+data+packed>=8n). package-merge quantum 10/5 + double + Kraft exact (u4_build). canonical ascending (lens only, emit N/A). meta 11x3 + 32 bitmap lane0-first. packed + data round-robin i%8. degenerate 2x1b. meta qm ladder D3 5-clause (gap9/d67-10/gap4-d1/gap3-d2/gap2-mf6-9, no smooth). dist-suffix raw sb slot%8. lane ceil + idx pack. per-stream rollback (Kraft fail RAW).
- BYTEEXACT sec4: greedy/cost/mins/extension/40-gate/trail-gate untouched. parse owned C2/E3/E4. E1 keep only. conform.
- BYTEEXACT sec1/2/6: hash widths/clamp/cascade/backfill/K-cap/depth-1 untouched. no K gate. no finder constants. conform.
- BYTEEXACT sec3: e00 order-visible pack + cuts untouched (u36/u35, E1 u37 only). conform.
- LANE-D4 sec1/2/4: 7 leaks evidence + keep-math mirror (bo/lanes/idx/TIER) + E1/E2 ladders + retest lists. E1 implements exact-est keep (lit Huffman + table + suffix + idx, est<raw). P8/P3-tag/P1-tag/P6/P7 PASS. P2/P4/P5-leaks FAIL (need tok/dist + parse, E3/E4).
- LANE-C2 sec1 trail-gate: kept (u37 pos+9). no parse change. conform.
- LANE-D1: 16/16 S/S preserved. D1 G1/G2/G3 still bail e01/e09 after u37_emit. zero regress. conform.
- CONFLICTS (black-box wins):
  - rollback bits: memo/HINT "bits>=8n" ambiguous (data-only vs 73+data). s62 lit18 (C49 PASS) data-only Huffman over-bails C->S (unit fail). 73+data preserves s62 (rollback RAW) but over-keeps p32 n58 (S->C, unit fail). 73+data+packed preserves both (p32 rollback RAW TIER-2 bail, s62 rollback). adopted 73+data+packed. evidence: B6 trunc + unit m21-shapep-suf.
  - P1 lens 58->59: memo predicts via keepgate. black-box parse diff (tok9 vs tok10). keepgate can't fix parse. filed E3/E4.
  - P2 k0 S / P4 opposite / P5 23/23: memo predicts via exact-est. black-box lit-only est s45 50<51 (keep by 1B), s24 gap -6 needs tok/dist tables. full 4-stream + parse owed E3/E4. E1 ships P8 + weak-side keep + zero NEW.

## 4. gate evidence
- build: cc -O2 -std=c11 -Wall -Wextra zero warnings.
- unit: exit 0 (all suites pass, m21-shapep-suf 91/0 incl p32 n58 STORE).
- smoke: 1232/1232 PASS, buckets {}, 268.8s, e05, seeds 0..76 (results/smoke/summary.json).
- rescore-d 585 re-encode: fixed 0, same 582, changed 3 (tag-fixed C/S->C/C, bytes differ, Huffman emit owed), new 0. changed: s08-n53 e01, s14-n53 e05, s15-n53 e05.
- retest: orphans 16/16 AGREE, leaks 0/7 rev (16/23). baseline tmp/d4/retest-baseline.txt.
- D1 16/16 S/S preserved (rescore-c2 vectors). B6 n50/48/47 frozen. R1/s03n46 preserved. E2 kills C63/C65 (P8).
- NEW 0: smoke PASS + orphans + D1 + B6 + R1 + rescore same/changed (no PASS->FAIL).

## 5. files
- code: lanes/e1-keepgate (tmp/wt-e1). port/src/lzmesh_enc.c (+~150, keep lines only).
- this filing: tmp/byteexact/LANE-E1.md.
- evidence: tmp/wt-e1/port/results/smoke/summary.json. retest.py PORT=e1. rescore-d re-encode logs.

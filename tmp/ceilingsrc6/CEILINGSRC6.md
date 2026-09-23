# CEILINGSRC6 — rule-formalizer: split DECISION (sum? tot? n?) predict-verify fresh
Wall: KICKOFF o1/l500; 03 o1/l500+o501/l500+o1001/l500+o1201/l100(full1200);
02 o1/l500+o501/l501(1-1001); 10 o133/l166 ONCE closed, never again;
sibling CEILINGSRC5 o1/l500+o144/l100(full144). No search/grep/rg docs.
Writes tmp/ceilingsrc6/ only. No commits.
Target: host /usr/lib/libcompression.dylib arm64e via own dlopen harness
(dlopen OK enc=0x1963549d8 dec=0x1963095a4, enc_scratch1388428 dec_scratch65536, same SRC5).
Family FRESH: alph64 seed999 L5 (python Random(999).randrange(64)). Predictions BEFORE run
in PREDICTIONS.md (mtime 19:12, before sweep*.log 19:13+, proof predictions-first).
Q: split rule FORM? tot? sum? n? margin? collapse why 83B? predict fresh, verify.

## 0. Predictions (from PREDICTIONS.md, committed pre-run)
H-tot: split at fixed tot (19120/35472/65136 or max65168). SAME tots fresh.
H-sum: split at sum=tc+lc+litc+5dc budget+6/+7 full, +30..+60 final, collapse>=62480.
SAME sums fresh, n shifted, tots consequence. EXPECTED TRUE.
H-n: split at fixed n (16403/49191/111611). SAME n fresh +-0.
H-margin: collapse at tot65168 only, max enforced.
Predicted fresh L5: T1 last1/first2 16403+-300 sum16424/16391 tot19120/19088 tail20..60;
T2 last2/first3 49191+-500 sum32827/32774 tot35472/35408 tail40..80;
T3 last3 111611+-500 sum62479 tot65136, collapse60..140B singleRAW, first4 sum62454 tot65104 tail80..170, start-tail26 EXACT.
Non-final EXACT 16391/32774/62454. Max tot<=65168.

## 1. Measured fresh alph64 seed999 L5 (PREDICTED vs MEASURED)
T1: PRED last1 16403+-300 sum16424 tot19120 / first2 b0 16391 tot19088 tail20..60.
MEAS last1 n=16016 ds16016 sum16395(+11) tot19056 (90/131/15754/84 HUFF/HUFF/RAW/HUFF);
first2 n=16017 b0 ds16008 sum16387(+3) tot19056 +RAW9. n -387 OUT, sums -29/-4, tots -64/-32, tail9 OUT (small).
T2: PRED 49191+-500 32827/32774 35472/35408 tail40..80.
MEAS last2 n=47591 b1 ds31583 sum32778(+10) tot35408 (287/362/30719/282 all-HUFF);
first3 n=47592 b1 ds31575 sum32770(+2) tot35408 +RAW9. n -1600 OUT, sums -49/-4, tots -64/0 (first3 tot EXACT), tail9 OUT.
T3: PRED 111611+-500 62479/62454 65136/65104 collapse60..140 tail80..170.
MEAS last3 n=107834 b2 ds60251 sum62458(+10) tot65136 (547/684/58607/524 all-HUFF);
first4 n=107835 b2 ds60243 sum62450(+2) tot65136 +RAW9. NO COLLAPSE. n -3777 OUT, sums -21/-4, tots 0/+32 (last3 tot EXACT), collapse PRED FAIL (0B vs 60..140), tail9 OUT.
T4 (extra): MEAS last4 n=168399 b3 ds60573 sum62477(+29) tot65104 (458/580/59199/448);
first5 n=168400 b3 ds60550 sum62454(+6) tot65104 +RAW24. NO COLLAPSE. Full +6/tot EXACT SRC5, final +29 vs +31 (-2 close). n -5656 vs SRC5.
Seed99 (alph64!) T3 collapse PROOF: last3 n=110189 b2 ds62422 sum62479 EXACT(+31) tot65136 EXACT (11/26/62392/10 toks RAW);
collapse 110190..110230 (41B) singleRAW enc=n+6; first4 n=110231 b2 ds62397 sum62454 EXACT(+6) tot65104 EXACT +RAW67.
b0 sum16391 EXACT b1 sum32774 EXACT tots 19024/35408. Start-tail26 EXACT (110190-47767-62397=26). Width41 (PRED 60..140 OUT narrow), end-tail67 (PRED 80..170 OUT just under).
Sums EXACT across alphabets when parse similar (few tokens).

## 2. WHERE split (token boundary, ds-exact, all edges)
T1: same 90/131/84, lens last byte 52->44 (-8), litc15754->15746 (-8), ds16016->16008 (-8). Tail RAW9 covers [16008:16017]. Split at 16008.
T2: same 287/362/282 (HUFF, no dump), litc30719->30711 (-8), ds31583->31575 (-8). Tail RAW9 at 47583.
T3: same 547/684/524, litc58607->58599 (-8), ds60251->60243 (-8). Tail RAW9 at 107826? b0+b1=47583, +60243=107826, tail9 ->107835. Yes.
T4: same 458/580/448, litc59199->59176 (-23), ds60573->60550 (-23). Tail RAW24 at 168376? b0+b1+b2=107826, +60550=168376, +24=168400. Yes.
Seed99 T3: same 11/26/10, litc62392->62367 (-25), ds62422->62397 (-25). Tail RAW67 at 110164? b0+b1=47767+62397=110164+67=110231. Yes.
Verdict WHERE: always after complete terminator token (L2 rep0), ds excludes terminator 2B, dssum=in all cells. Truncation size = overshoot diff (8/8/8/23/25). NOT fixed n (shifts 387..5788). NOT fixed tot (jitter 32..64). IS budget+parse-overshoot.

## 3. Collapse rule (sum>=62480 global, start-tail26 invariant)
Firing exact: (tc+lc+litc+5dc)//16>0xf40 i.e. sum>=62480. Holds fresh:
- seed999 T3 final62458/would-be62459 (<62480) -> NO collapse, clean split. T4 final62477/would-be62478 (<62480) -> NO collapse. Correctly predicts absence.
- seed99 T3 final62479/would-be62480 -> collapse41B. Correctly predicts presence byte-exact.
- L1 @seed99-collapse n=110190: b2 sum61043 (<62480) -> NO collapse (3-block). L9 same n: collapse (singleRAW, same L5). Levels same rule, parse differs.
- 14/15 alph64 seeds NO collapse T3/T4 (sums<62480); 1/15 (seed99) collapse. SRC5 alph96: collapse common (large overshoot). Frequency = overshoot distribution, not alphabet.
Why 83B SRC5? last3 62479 ok, n+1 would-be62480 rejected -> 3-block impossible. Natural 4-block (b2_full+tail) parser-unreached until tail 26->109. Window tail26..108=83. T4 tail26..157=132. Seed99 tail26..66=41, end67. Start-tail26 INVARIANT (all 3 windows). End-tail varies (109/158/67) via parser-stop (U1 still OPEN, now bounded 67..158). Width = end-tail-26.
NOT 2nd-level total>input (seed99 3-block COMP,COMP,RAW total <input, yet singleRAW). Global fallback confirmed.
NOT tot-triggered: collapse tots 65136 (seed99, SRC5) same as safe 65136 (seed999 T3 full, seed5555 SRC5). No tot65168 collapse anywhere. Max tot family-dependent (alph64 max65136, alph96 max65168), structural (sum+waste+2576), not checked.

## 4. Levels / maxtot / determ / prefix / roundtrip
L9 vs L5 fresh: T1/T2 IDENT (same nblocks/ds/sums/tots). T3 DIFF by 2B (L9 b2 ds60241 548/685/58592/525 tot65104 vs L5 ds60243 547/684/58599/524 tot65136, same sum62450). SRC5 L9=L5 all edges (few-match data, hash-size irrelevant); fresh matchy data hits hash_bits diff (L9 2^21 vs L5 2^18). Rule SAME (sum+2 full), parse shifts. Seed99 collapse L9=L5 (singleRAW).
L1 vs L5 fresh: same RULE, parse lit-only (1 token): b0 full 16391 EXACT (+7), b1 full 32774 EXACT (+6) (SRC5 exact!), T1 later (16017 still single sum16023<budget), T3 b2 sum58687 (no collapse). No level-specific const.
Maxtot200k alph64 15 seeds: 65136x6 (999,2,2024,42,0,500), 65104x8, 65072x1. No 65168. SRC5 alph96: 65168x6. Max tot = sum_cap + waste_max, waste family/seed-dependent. Margin368 NOT const (fresh min margin 400? 65536-65136=400). Encoder never compares tot.
Determ: re-enc byte-ident (det1.lz vs det2.lz cmp IDENT, 107834B). Roundtrip: all cells match=1 (100+ cells).
Prefix: b0+b1 bytes IDENT 36104B 100k/200k (first-diff at 36105, b2 start). b0 stable 16017..200k, b1 stable 47592..200k. Causal prefix fn holds (non-collapse). Collapse breaks prefix (COMP vs RAW leading bytes, global fallback).

## 5. Score (PREDICTED vs MEASURED)
H-n: FAIL (shifts 387/1600/3777/5656B, all OUT; seed99 -1422). Fixed-n falsified.
H-tot: FAIL (tots jitter 32..64, full sums +3/+2/+2 vs +7/+6/+6; max tot 65136 vs 65168 family-dependent). Tot consequence, not trigger. (Partial: 3/8 tots EXACT by waste coincidence: T2-first3 35408, T3-last3 65136, T4-full 65104.)
H-margin: FAIL (collapse at 65136, safe 65136 exists; no 65168 collapse; min margin 400 fresh vs 368 SRC5). No margin check.
H-sum: PARTIAL-PASS (rule FORM correct, exact-sum prediction too strong). Budgets EXACT (16384/32768/62448). Full +2..+7 (PRED +6/+7, MEAS +3/+2/+2/+6, 1/4 EXACT T4). Final +10..+29 fresh vs +31..+59 SRC5 (overshoot parse-dependent, many-small-token -> small overshoot +10, few-large-token -> large +31..+59). Collapse sum>=62480 EXACT (predicts presence/absence byte-exact incl seed99 41B and seed999 0B). Start-tail26 EXACT (3/3 windows). Width/tail PRED OUT (41 vs 60..140, 9 vs 20..170: fresh tails tiny 9B due to small truncation -8).
Overall: rule FORM verified, constants refined (overshoot range, not fixed sums).

## 6. Verdict
Rule FORM exact: per-block estimated-cost budget b0=16384 b1=32768 b2+=62448 (S5.4.a); token cost lit+lc+1 (+5 new_dist) (S5.4.b); position-stop -> terminator L2-rep0 token, ds=decode-2 (S5.3.a/S5.4.c); non-final sums = budget + parse-dependent overshoot (full +2..+7, final +10..+59; many-token/small-litrun -> +2/+10, few-token/large-litrun -> +7/+59); final overshoots then splits with tiny RAW tail (9..158B, fresh 9/9/9/24, SRC5 34/54/109/158, seed99 67). Tail turns COMP when larger (COMP 174B+ fresh, 414B SRC5). Sums, not tots/n, drive split. Tots = sum+round32waste+2576 consequence (waste 70..140, max tot structural 65136..65168 family-dependent). No tot/n/margin const checked.
Collapse explanation: S5.4.d sum>=62480 -> WHOLE single RAW global fallback (not per-block). Non-final sums<=62455 <62480 so final-only. Window = tail26..(end-1), start26 invariant (parser would-be full+26), end = natural split tail (67/109/158, U1 mechanism still OPEN but bounded). Width 0B (no-collapse, sums<62480, 14/15 fresh) / 41/83/132B (collapse). Predicts fresh presence/absence byte-exact.
Port-harness MUSTs (byte-identity? YES, MUST port split identically):
- MUST split at same token/input-pos per budget+terminator rule (causal prefix fn S2.9.b/S5.2); different splits = valid but NOT Apple bytes; byte-gate fails. Verify leading-block bytes ident (36104B proof).
- MUST port: budgets 16384>32768>62448; token cost; L2-rep0 terminator ds-2; per-block raw fallback (COMP>=raw); whole-RAW if ANY block sum>=62480 (global, not per-block); whole-RAW if total>input. Both globals break prefix; test.
- MUST NOT port tot-threshold/margin368/n-threshold; tot decoder-side REJECT >65536 only; encoder tot<=65168 emergent, do not enforce. Max tot varies (65136 fresh, 65168 SRC5).
- MUST verify per cell: walk dssum=in, sums/tots/budgets, roundtrip match=1, determ cmp IDENT, prefix-ident (non-collapse), collapse windows (3->1->4) AND no-collapse edges (3->4 direct, T3/T4 fresh).
- MUST include vectors: fresh T1 16016/16017, T2 47591/47592, T3 107834/107835 (no-collapse), T4 168399/168400 (no-collapse), seed99 collapse 110189/110190..110230/110231 (41B), SRC5 111612..111694 (83B), 174056..174187 (132B). Naive budget-only (fixed +6/+7) fails fresh (+3/+2); naive no-S5.4.d fails collapse; naive fixed-n fails all.
Evidence lines below; full logs in dir.

## Evidence lines (tots/sums per edge; logs in dir)
T1 fresh last1 n16016 tot19056 sum16395(+11); first2 n16017 b0 tot19056 sum16387(+3)+RAW9. (PRED 16403/16424/19120/16391/19088 tail20..60: n-387 sums-29/-4 tots-64/-32.)
T2 fresh last2 n47591 b1 tot35408 sum32778(+10); first3 n47592 b1 tot35408 sum32770(+2)+RAW9. (PRED 49191/32827/35472/32774/35408: n-1600 sums-49/-4 tots-64/0.)
T3 fresh last3 n107834 b2 tot65136 sum62458(+10); first4 n107835 b2 tot65136 sum62450(+2)+RAW9. NO collapse. (PRED 111611/62479/65136/collapse60..140/62454/65104: n-3777 sums-21/-4 tots 0/+32 collapse 0B.)
T4 fresh last4 n168399 b3 tot65104 sum62477(+29); first5 n168400 b3 tot65104 sum62454(+6)+RAW24. NO collapse. (Full EXACT SRC5.)
Seed99 T3 last3 n110189 tot65136 sum62479 EXACT(+31); collapse41B 110190..110230 RAW; first4 n110231 tot65104 sum62454 EXACT(+6)+RAW67. b0 16391 b1 32774 EXACT. Start-tail26 EXACT.
Maxtot200k alph64: 65136x6 65104x8 65072x1. No 65168. (SRC5 alph96 65168x6.)
L9: T1/T2 IDENT L5; T3 diff2B same sum62450 (548/685/525 tot65104 vs 547/684/524 tot65136). Seed99 collapse L9=L5.
L1: b0 16391 b1 32774 EXACT (1-token parse); T1 later; seed99-collapse-n 3-block sum61043 no-collapse. Same rule.
Determ IDENT (cmp); prefix b0+b1 IDENT 36104B (first-diff 36105); roundtrip match=1 all.
Collapse hunt: 1/15 alph64 seeds collapse T3 (seed99 41B), 0/15 T4. 14/15 no-collapse (sums<62480).

## Unresolved
- U1 (SRC5 U1 narrowed): collapse-window END (natural-split tail 67/109/158) mechanism still OPEN; fresh bounds 67..158, start26 invariant, width0/41/83/132. Parser budget-stop vs S5.4.d race unobserved black-box. Needs tail-shape sweep at fixed n (vary tail content, hold n) or parser-internals.
- U2: overshoot predictor (full +2..+7, final +10..+59) exact fn of last-token shape? Fresh -8 trunc -> +2/+10, SRC5 -33/-53/-25 -> +6..+7/+31..+59, T4 -23 -> +6/+29. Last lit-run size vs cost? Needs token-level cost model (S5.4.c literal_position+remaining_budget formalization).
- U3: L9 vs L5 divergence at T3 fresh (2B, same sum diff mix/tot) vs IDENT SRC5/seed99. Hash_bits size steps (OF-08) suspected (matchy data hits table-size diff). Needs multi-MB prefix test (hash_bits clamp 18 vs 21 steps) – SRC5 U4 still open.
- U4: HUFFMAN token/lens undumped (fresh 90..547 tokens HUFFMAN, counts+roundtrip only). Need Huffman decoder S3.7/3.8 (SRC5 U5). RAW lens (b0) verified exact; HUFFMAN sums (counts) verified, contents not.
- U5: theoretical tot65186 unreached (max 65168 SRC5, 65136 fresh). Gap 18/50. Waste-maximizing mix unknown (SRC5 U2).
- U6: terminator-2 decoder mechanics still encoder-side only (SRC5 U3).
- U7: S5.4.d non-final impossibility (+7<+32 bound) proven, no direct negative test (dc-heavy crafted 62480 non-final? SRC5 U6).
- U8 (new): tail COMP vs RAW threshold (fresh COMP 174B+, RAW 9..67B; SRC5 RAW 34..158B, COMP 414B). Per-block raw fallback (COMP>=raw) boundary content-dependent, not sized. Needs tail-size sweep at fixed prefix.

## Files
PREDICTIONS.md (pre-run) probe.c probe save_enc.c save_enc gen.py sweep.py bisect_edge.py maxtot.py collapse_hunt.py
sweep_t1_coarse.log t1_bisect.log cell_t1_last1.dump.log cell_t1_first2.dump.log
sweep_t2_coarse.log t2_bisect.log cell_t2_last2.dump.log cell_t2_first3.dump.log
sweep_t3_coarse.log sweep_t3_fine.log t3_bisect.log cell_t3_last3.dump.log cell_t3_first4.dump.log
sweep_t4_coarse.log sweep_t4_fine.log t4_bisect.log cell_t4_last4.dump.log cell_t4_first5.dump.log
maxtot_alph64.log collapse_hunt_t3.log collapse_hunt_t4.log seed99_scan.log seed99_t3a.log seed99_t3b.log seed99_window.log seed99_last3.log seed99_first4.log
levels_push.log det1.log det2.log det1.lz det2.lz pref100k.log pref200k.log pref100k.lz pref200k.lz p100_head.bin p200_head.bin
test100.bin t16403.bin t20000.bin cell_*_*.bin lv_*.bin seed99_*.bin det.bin pref100k.bin pref200k.bin CEILINGSRC6.md (this file). No commits.

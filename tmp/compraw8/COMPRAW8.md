# COMPRAW8 — gate-validator: T2>8193→RAW? PREDICT-THEN-VERIFY 63/63 verdicts, 44/48 sizes
Style: terse fragments. Predictions disk-first (PREDICTED.md 18:53:11 < harness 18:53:39 < RUN8.log 18:53:58, stat-proven). Depth max. Checkpointed.
Harness: compraw8_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, own build, no compression.h).
Input: TOTAL 8192, P 2000, island 'A'*S overwrite [2000:2000+S), seas random.Random(seed).getrandbits(8). Seeds FRESH 300,301,302. Sizes 30..70 step2 (21). 63 cells x2 algos (e05/e01) =126 encodes.

## Formula+gate (from COMPRAW7.md ONLY, before runs)
- T2(S)=8232-S. Basis: S39 8193,S40 8192,S41 8191,S42 8190,S46 8186,S47 8185,S48 8184. Slope -1 sea-independent (4 seeds).
- Gate R2: T2>8193→RAW 8198 else COMP T2. Basis: S38 extrap 8194 RAW both; 8190+3=8193 kept; 8191+3=8194 RAW; 8193 kept.
- Pred: S30-38 RAW 8198 (15 cells); S40-70 COMP 8232-S (48 cells). Same all seeds. Assume no take (e05==e01).

## Results (PREDICTED vs MEASURED)
- e05 verdict 63/63. e01 verdict 63/63. Flips (e05!=e01) 0/63.
- T2-size (COMP cells): e01 44/48, e05 no-flip 44/48. 4 size misses, verdicts still hit (all COMP under gate).
- RAW identity 30/30 (tag00 dec8192 n8198 payload==input endFF). COMP single-block+END 96/96. Determinism 3x stable 6/6 (4 misses+2 hits).
- Max COMP 8192 (s300/302 S40, s302/S44 miss). Min RAW-T2 8194 (S38). No COMP over gate. No RAW under gate.

## 63 evidence (pred -> e05/e01; foot tok/lit; flip)
s300/S30 RAW8198 -> 05 RAW8198 eda74b12 / 01 RAW8198 eda74b12 f0 HIT
s300/S32 RAW8198 -> 05 RAW8198 2f49459b / 01 RAW8198 2f49459b f0 HIT
s300/S34 RAW8198 -> 05 RAW8198 8517557e / 01 RAW8198 8517557e f0 HIT
s300/S36 RAW8198 -> 05 RAW8198 26494797 / 01 RAW8198 26494797 f0 HIT
s300/S38 RAW8198 -> 05 RAW8198 c15969b0 / 01 RAW8198 c15969b0 f0 HIT
s300/S40 COMP8192 -> 05 COMP8192 a9adce79 t2/8159 / 01 COMP8192 a9adce79 t2/8159 f0 HIT
s300/S42 COMP8190 -> 05 COMP8190 9678c6b0 t2/8157 / 01 COMP8190 9678c6b0 t2/8157 f0 HIT
s300/S44 COMP8188 -> 05 COMP8188 2aae3633 t2/8155 / 01 COMP8188 2aae3633 t2/8155 f0 HIT
s300/S46 COMP8186 -> 05 COMP8186 fc1a2056 t2/8153 / 01 COMP8186 fc1a2056 t2/8153 f0 HIT
s300/S48 COMP8184 -> 05 COMP8184 e3d4c986 t2/8151 / 01 COMP8184 e3d4c986 t2/8151 f0 HIT
s300/S50 COMP8182 -> 05 COMP8182 1dc8531c t2/8149 / 01 COMP8182 1dc8531c t2/8149 f0 HIT
s300/S52 COMP8180 -> 05 COMP8180 e789100d t2/8147 / 01 COMP8180 e789100d t2/8147 f0 HIT
s300/S54 COMP8178 -> 05 COMP8178 57652c58 t2/8145 / 01 COMP8178 57652c58 t2/8145 f0 HIT
s300/S56 COMP8176 -> 05 COMP8176 c085d46d t2/8143 / 01 COMP8176 c085d46d t2/8143 f0 HIT
s300/S58 COMP8174 -> 05 COMP8174 ce17d22a t2/8141 / 01 COMP8174 ce17d22a t2/8141 f0 HIT
s300/S60 COMP8172 -> 05 COMP8172 860064d1 t2/8139 / 01 COMP8172 860064d1 t2/8139 f0 HIT
s300/S62 COMP8170 -> 05 COMP8170 5db061de t2/8137 / 01 COMP8170 5db061de t2/8137 f0 HIT
s300/S64 COMP8168 -> 05 COMP8168 8a6e99cb t2/8135 / 01 COMP8168 8a6e99cb t2/8135 f0 HIT
s300/S66 COMP8166 -> 05 COMP8166 6e13431d t2/8133 / 01 COMP8166 6e13431d t2/8133 f0 HIT
s300/S68 COMP8164 -> 05 COMP8164 9e094253 t2/8131 / 01 COMP8164 9e094253 t2/8131 f0 HIT
s300/S70 COMP8162 -> 05 COMP8162 72c3d21c t2/8129 / 01 COMP8162 72c3d21c t2/8129 f0 HIT
s301/S30 RAW8198 -> 05 RAW8198 6993ae01 / 01 RAW8198 6993ae01 f0 HIT
s301/S32 RAW8198 -> 05 RAW8198 7b930e78 / 01 RAW8198 7b930e78 f0 HIT
s301/S34 RAW8198 -> 05 RAW8198 117cc6d4 / 01 RAW8198 117cc6d4 f0 HIT
s301/S36 RAW8198 -> 05 RAW8198 ffa2a282 / 01 RAW8198 ffa2a282 f0 HIT
s301/S38 RAW8198 -> 05 RAW8198 7f7cc230 / 01 RAW8198 7f7cc230 f0 HIT
s301/S40 COMP8192 -> 05 COMP8192 c2b67543 t2/8159 / 01 COMP8192 c2b67543 t2/8159 f0 HIT
s301/S42 COMP8190 -> 05 COMP8190 2e42c4e2 t2/8157 / 01 COMP8190 2e42c4e2 t2/8157 f0 HIT
s301/S44 COMP8188 -> 05 COMP8188 ae7d60b7 t2/8155 / 01 COMP8188 ae7d60b7 t2/8155 f0 HIT
s301/S46 COMP8186 -> 05 COMP8186 108cd3f0 t2/8153 / 01 COMP8186 108cd3f0 t2/8153 f0 HIT
s301/S48 COMP8184 -> 05 COMP8183 25163c2b t2/8150 / 01 COMP8183 25163c2b t2/8150 f0 VHIT/SMISS-1
s301/S50 COMP8182 -> 05 COMP8182 b51c2dc7 t2/8149 / 01 COMP8182 b51c2dc7 t2/8149 f0 HIT
s301/S52 COMP8180 -> 05 COMP8180 bbed91c7 t2/8147 / 01 COMP8180 bbed91c7 t2/8147 f0 HIT
s301/S54 COMP8178 -> 05 COMP8178 a8d9785e t2/8145 / 01 COMP8178 a8d9785e t2/8145 f0 HIT
s301/S56 COMP8176 -> 05 COMP8176 cd65284d t2/8143 / 01 COMP8176 cd65284d t2/8143 f0 HIT
s301/S58 COMP8174 -> 05 COMP8174 e3ad1895 t2/8141 / 01 COMP8174 e3ad1895 t2/8141 f0 HIT
s301/S60 COMP8172 -> 05 COMP8172 4f0957b7 t2/8139 / 01 COMP8172 4f0957b7 t2/8139 f0 HIT
s301/S62 COMP8170 -> 05 COMP8170 6738195c t2/8137 / 01 COMP8170 6738195c t2/8137 f0 HIT
s301/S64 COMP8168 -> 05 COMP8168 26ebb05d t2/8135 / 01 COMP8168 26ebb05d t2/8135 f0 HIT
s301/S66 COMP8166 -> 05 COMP8166 4a77731c t2/8133 / 01 COMP8166 4a77731c t2/8133 f0 HIT
s301/S68 COMP8164 -> 05 COMP8164 30dd04d3 t2/8131 / 01 COMP8164 30dd04d3 t2/8131 f0 HIT
s301/S70 COMP8162 -> 05 COMP8162 4f051a9b t2/8129 / 01 COMP8162 4f051a9b t2/8129 f0 HIT
s302/S30 RAW8198 -> 05 RAW8198 4a542004 / 01 RAW8198 4a542004 f0 HIT
s302/S32 RAW8198 -> 05 RAW8198 e73038ea / 01 RAW8198 e73038ea f0 HIT
s302/S34 RAW8198 -> 05 RAW8198 e8a990f7 / 01 RAW8198 e8a990f7 f0 HIT
s302/S36 RAW8198 -> 05 RAW8198 ffb5b845 / 01 RAW8198 ffb5b845 f0 HIT
s302/S38 RAW8198 -> 05 RAW8198 954d6bbd / 01 RAW8198 954d6bbd f0 HIT
s302/S40 COMP8192 -> 05 COMP8192 2291211d t2/8159 / 01 COMP8192 2291211d t2/8159 f0 HIT
s302/S42 COMP8190 -> 05 COMP8190 ad2e9cfb t2/8157 / 01 COMP8190 ad2e9cfb t2/8157 f0 HIT
s302/S44 COMP8188 -> 05 COMP8192 cfba062a t3/8153 / 01 COMP8192 cfba062a t3/8153 f0 VHIT/SMISS+4
s302/S46 COMP8186 -> 05 COMP8186 e3750fdd t2/8153 / 01 COMP8186 e3750fdd t2/8153 f0 HIT
s302/S48 COMP8184 -> 05 COMP8184 89ffc712 t2/8151 / 01 COMP8184 89ffc712 t2/8151 f0 HIT
s302/S50 COMP8182 -> 05 COMP8182 8591a22b t2/8149 / 01 COMP8182 8591a22b t2/8149 f0 HIT
s302/S52 COMP8180 -> 05 COMP8180 f126b19d t2/8147 / 01 COMP8180 f126b19d t2/8147 f0 HIT
s302/S54 COMP8178 -> 05 COMP8182 2359bcae t3/8143 / 01 COMP8182 2359bcae t3/8143 f0 VHIT/SMISS+4
s302/S56 COMP8176 -> 05 COMP8176 3759d660 t2/8143 / 01 COMP8176 3759d660 t2/8143 f0 HIT
s302/S58 COMP8174 -> 05 COMP8174 98c552f9 t2/8141 / 01 COMP8174 98c552f9 t2/8141 f0 HIT
s302/S60 COMP8172 -> 05 COMP8172 dbc485cc t2/8139 / 01 COMP8172 dbc485cc t2/8139 f0 HIT
s302/S62 COMP8170 -> 05 COMP8170 f2c68212 t2/8137 / 01 COMP8170 f2c68212 t2/8137 f0 HIT
s302/S64 COMP8168 -> 05 COMP8172 3f3b04b9 t3/8133 / 01 COMP8172 3f3b04b9 t3/8133 f0 VHIT/SMISS+4
s302/S66 COMP8166 -> 05 COMP8166 d659d4f6 t2/8133 / 01 COMP8166 d659d4f6 t2/8133 f0 HIT
s302/S68 COMP8164 -> 05 COMP8164 edbc777f t2/8131 / 01 COMP8164 edbc777f t2/8131 f0 HIT
s302/S70 COMP8162 -> 05 COMP8162 5e350eac t2/8129 / 01 COMP8162 5e350eac t2/8129 f0 HIT

## Miss autopsy (4 size, 0 verdict; all flip0 both algos determinism 3x stable)
Baseline T2 (44 hits): fl0000 bs0 dis0 tok2 ln11 lit8199-S. n=20+lit+tok+ln=8232-S. Toks c7(ls3ESC r0l7ESC)+c0(ls3ESC r0l0). c7=island (v0 lit2006 incl 7 backext + v1 match S-7 d1); c0=terminator (v2 lit=downstream + len2 rep0).
M1 s301/S48 -1: sea[2048]=41 extends island run +1. S48 end2048, downstream[0]=41. Lit8150 vs 8151. Toks same c7+c0. Lens same shape, v2 6147? tail same. Both algos. Verdict COMP unaffected (8183<8193). Sea micro-feature, not gate threat.
M2-4 s302/S44,S54,S64 +4: extra rep0 len2 at absolute 4470 (sole sea 3-run b5x3 @4469 s302-only; s300/s301 zero 3-runs>=2070). Toks c7+c0+c0. Ln11->16 (+5: downstream split v2=[end:4470) + v3=3720 tail [4472:8192), shared suffix ff850e0000). Lit-2 vs formula, tok+1 ln+5, net +4. Cost pessimal (+4 larger) yet taken. Run bytes b5b5b593 identical S40-66 all 10 checked. Selectivity: split iff S%10==4 (44/54/64; S34 same phase but RAW gate-masked). Neighbors identical run bytes, no split (tok2). Mechanism OPEN (fast-path S-coupling, both algos, deterministic; not lazy flip; rep0 should fire always yet gated). Verdicts COMP unaffected (8192/8182/8172 all <=8193).
COMPRAW7 sea-independence refined: holds 44/48; fails on sea micro-features (3-run splits +4, boundary-41 -1). Both algos, systematic.

## Verdict: GATE-CONFIRMED (verdicts), SIZE-PARTLY (44/48)
Gate T2>8193->RAW holds 63/63 both algos, 0 flips, no cross-gate cases. Boundary S38 RAW vs S40 COMP sharp. Size formula holds 44/48; 4 systematic sea-dependent deviations autopsied, verdicts unaffected.
Port-harness rule: NO formula shortcut for byte-identity; MAY for correctness-only.
- Byte-identity (S5.1/S5.2): MUST NOT use T2 formula to choose COMP/RAW. MUST encode actual + compare per S5.3 step3-4 + clone finder (COMPRAW7: takes +3/+9, splits +4, extensions -1 shift sizes; near S39 edge 8193 a +4 error flips verdict; flips 0/63 here but 1/20 spectrum in COMPRAW7, so T3 attempts occur; gate applies to actual attempt size, not predicted T2). Harness MUST byte-compare vs Apple, never formula alone. MUST NOT hardcode 8193 for other TOTALs (8193=TOTAL+1 single-block here; implement S5.3 logic).
- Correctness-only (S5.9): MAY choose freely (any valid parse decodes; all 126 outputs valid framing here). MAY use gate as heuristic. Label clearly, never as byte-identity ref. Decoder unchanged (all forms valid S3/S4).

## Artifacts
compraw8_enc.c, compraw8_enc, run8.py/log, PREDICTED.md/csv (18:53:11/19), MEASURED.csv, RUN8.log/stdout, autopsy8.py/log, tokdump8.py/log, run3check.py/log, verify8.py/VERIFY.log, COMPRAW8.md, work/ (63 .bin +126 .lz +6 det).

## Unresolved
1. S%10==4 gating of s302 splits (run bytes identical, split only 44/54/64; fast-path S-coupling mechanism; needs S30-70 step1 map + finder instrumentation).
2. General gate for other TOTAL/P (8193 likely TOTAL+1 single-block; test TOTAL 4K/16K/64K, P variants).
3. Take rate 0/63 here vs 1/20 COMPRAW7 spectrum (takes rare; need larger seed sweep to bound flip rate vs S).
4. M1 boundary-41 class scope (how often sea[island_end]==41 extends run; 1/63 here).

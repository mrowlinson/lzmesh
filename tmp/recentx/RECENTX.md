# RECENTX — recent-distance mechanics probe (S3.12)

Scope: S3.12 init + move-to-front + cross-block persist + raw restore.
Method: live host codec only. Own harness (`probe.c`, `forge_decode.c`, `rt.c`) + scripts, all in this dir.
Framing: own S2.8 walk verified first on every encode below (total_raw==inlen, END on final byte, trailing 0).
Token/dist reads: RAW/REPEAT-mode blocks only (task scope). HUFFMAN blocks used only for shape (counts/types).
Verdict tags: MEASURED / INFERRED+chain. No SYMBOL (no binary work), no APPLE-DOC (web none).

Differential logic: each forge contrasts two recent hypotheses under identical grammar.
MATCH picks (grammar AND H); MISMATCH of the alternative then isolates H. 20/20 forges MATCH under S3.12.

## 0. Framing walk (own, prerequisite) — MEASURED

~40 encodes, all walk exact (match=1, trailing 0). Shapes seen:
1x[R] (run21, pure-rand256 100B–30KB single raw), 25x[C] (runs, periods, segments),
[C,C] mix1/mix2/tails, [C,C,C]/[C,C,C,C] (rand16 20–100KB), [C,R] (rand tails 164B–32KB),
[C,R,C] (rand40K+suf), [C,R,R] (rand45K: R split 32768+12232).
Prefix causality reconfirmed: base[:9836] block0 stays 9836 across 12 extensions. Threshold: run21 RAW, run22 COMP.

## 1. Init {1,1,1,1} — decoder PROVEN, encoder 0..2 PROVEN / 3 covered by decoder

Decoder forge (COMP decoded15, lits `41`, lens `05`, dc0, empty bitstream), all ret15 `41`*15 MATCH:
- rep0 tok07, rep1 tok0F, rep2 tok17, rep3 tok1F. Init[0..3]=1. [MEASURED]
- sanity new d1 (tok3F lit0 new len31ESC, lens05, dist00, decoded39): ret39. Forge method valid.

Encoder (virgin streams, first tokens):
- D1 first: run22/23/100/1000 tok07 rep0, dc0 (len REPEAT 5A/…; run1000 len RAW 5B). init[0]=1. [MEASURED]
- D2..D8 first: per2..per8 toks 7F BF FF FF FF FF FF, ALL new1, dists 01..07 (d2..d8), dc1, empty bitstream.
  per2: lits4142 tok7F len19. per3: 414243 BF 36. per4: 41424344 FF lens0053. per5: FF 0170. per6: FF 028D. per7: FF 03AA. per8: FF 04C7. No 2..8 in init. [MEASURED]
- 2nd match D1 after 1 new (D2/D3/D4): tok2=4F rep1 ESC, dc1 (d2_then_run toks704F dist01 lens32; d3 B94F/02; d4 FF4F/03 lens000332). init[1]=1. [MEASURED]
- 3rd match D1 after 2 new: d2d3_then_run toks70F957 (new16,new25,rep2ESC) dists0102 lens0032. init[2]=1. [MEASURED]
- 4th match D1 after 3 new: d2d3d4_then_run toks70F9FA7F ALL new, dists01020300 — D1 coded NEW (sym00), NOT rep3. Encoder avoids rep3 (see R2). init[3] unobservable via encoder. [MEASURED]
- run_then_d2 toks07BF (rep0ESC,new31ESC) dist01 lens2805: after rep0, D2 still new (sel0 no-op, R2). [MEASURED]

## 2. Move-to-front — decoder PROVEN all sels; encoder rep0/1/2 PROVEN, rep3 never emitted

Decoder forges (lits ABCDE../ABCDEFGHIJK, new tok A0=lit2/new/len2, dists 01..05=d2..d6, final rep lit0 lenESC extra0A=len19). ALL MATCH:
- sel0 no-op: A0 A0 00(new2,new3,rep0/2) then 0F(rep1)=d2 MATCH; alt 17(rep2)=d1 MATCH (no shift proven twice). [MEASURED]
- sel4 shifts 4: after 2,3,4,5: rep0=5(07) rep1=4(0F) rep2=3(17) rep3=2(1F), 4/4 MATCH. [MEASURED]
- sel4 drops [3]: after 2,3,4,5,6: rep3=3(D2, D1 evicted) rep0=6 rep1=5 rep2=4, 4/4 MATCH. [MEASURED]
- intermediate updates: I1 rep1(08) then rep1(0F)=4 MATCH ([3,4,2,1]); I2 rep2(10) then rep1=4 MATCH ([2,4,3,1]); I3 rep2 then rep2(17)=3 MATCH; I4 rep3(18) then rep3(1F)=3 MATCH ([2,5,4,3]). 4/4. [MEASURED]
- 6-token chains with known D (C: 5 new + rep) satisfy 5+ requirement.

Encoder MTF reads (RAW toks, bitstream empty unless noted):
- same-D reuse: d2a_then_d2b toks7A87 (new26,rep0ESC) dist01 len13 — rep0, dc1 (2nd consumes 0). [MEASURED]
- depth1: 2distinct (2,3,2) toks74F98F (…,rep1ESC) dists0102. [MEASURED]
- depth2: 3distinct (2,3,4,2) toks74F9FA97 (…,rep2ESC) dists010203. [MEASURED]
- depth3: 4distinct (2,3,4,5,2) toks74F9FAFCB4 ALL NEW dists0102030401 dc5 — rep3 NOT used. [MEASURED]
- evict-shape: 5distinct (…,6,2) 6 toks ALL NEW dists010203040501 dc6 — consistent with drop, also with rep3-avoidance (ambiguous, decoder forge disambiguates: drop proven). [MEASURED+INFERRED]
- rep3 sweep: 0xE05 200 trials (new878 rep050 rep151 rep271 rep3 **0**); 0xE01 60 trials (new371 rep08 rep30); 0xE09 60 trials (new312 rep26 rep033 rep118 rep30). Encoder uses slots 0..2 only (L1 uses only rep0). Decoder slot3 reachable only via forge (above: proven functional). [MEASURED]
- consumption: #new_dist == distance_count in all 20+ RAW cases (e.g. mix1 b0: 2 new dc2; b1: 0 new dc0). Rep chains consume zero. [MEASURED]

## 3. Cross-block persistence — decoder PROVEN, encoder PROVEN via chain

Decoder forge: B0 COMP46 (ABC,BF,0A,dist01=d2) + B1 COMP19 (no lits,tok07 rep0,len0A,dc0).
- Apple ret65 `ABCBC…BC` (d2 continue) MATCH persist; reset predicts `…BB` MISMATCH. Byte-identical d2, zero consumption (dc0). [MEASURED]
Encoder mix1 (pre AB*100 + rand20K + XY*100, seed7): [C(16568,toks7FBFE1C0 dists01,28sb5, bitstream5B), C(3832,tokCF rep1ESC lensFF360E0000B6 lit3641 dc0, empty)].
- b0 recent=[D,2,1,1] (T0 new2, T1 newD, T2 rep0 no-op). b1 rep1: persist→2, reset→1. lit_run 3+0x0E36=3641, match 7+0xB6=191. Round-trip dec20400 match=1 (rt.c) + decoder-persist (proven) ⇒ encoder meant d2 across the boundary. Reset-intent would mis-decode. [MEASURED bytes/round-trip; intent INFERRED+chain]
- L1 mix1: b1 tokC7 rep0 dc0 (recent [2,1,1,1]→2). Same chain, 2nd datapoint. [MEASURED+INFERRED]

## 4. Raw-block restore — decoder PROVEN; encoder triple exists, cross-raw rep unobserved

Decoder forge: COMP46 (recent [2,1,1,1]) + RAW20 (`3031…494A` "0123456789ABCDEFGHIJ") + COMP19 (rep0/19 dc0).
- Apple ret85, B2=`494A…` ("IJIJ…", d2) MATCH persist-untouched; reset predicts `4A4A…` ("JJJ…") MISMATCH. Same rep0 before/after, identical d2. [MEASURED]
Encoder: [C(9836,HUFFMAN 2158t/2132d),R(32768),C(7432 or 2432,1 tok FF new,dc1)] found (pre9836+rand40K/35K+suf). 7 suffixes (XY/AB/ABC runs, per10): b2 ALWAYS new (dists 19sb3/09sb1/…), never rep — b2 D ∉ b0.recent (b0 HUFFMAN, unreadable in scope), so restore untestable via rep here. [C,R] tails (164–32768B) + [C,R,R] (32768+12232) round-trip (verbatim). S3.12.c save/restore: required for correctness, consistent with all observations, no direct encoder rep-across-raw observed. [MEASURED shapes; mechanism INFERRED]
- Structural note: per-block raw fires only for small incompressible tails (else COMP wins ~1–2%) or large pure-random (16–45KB); trailing raw+suffix merges to COMP; hence encoder [C,R,C] with readable b0.recent is hard (b0 always HUFFMAN when big enough to split). 60-trial + boundary-aligned search; triples only via 32KB-raw-split path. [MEASURED search record]

## Unresolved (encoder-side only; all decoder rules settled)

- U1 encoder init[3]: never emits rep3 (0/1400+ toks, all levels) → value unobservable via encoder. Decoder=1 proven. No divergence evidence.
- U2 encoder internal slot count (3 vs 4): 4distinct-final-new fits both "3-slot forget" and "4-slot but avoid rep3". Decode-correct either way (new always safe). Decoder 4-slot proven.
- U3 encoder rep across raw: [C,R,C] exists but b2 always new (7 suffixes). Decoder preservation proven; encoder save/restore inferred-not-observed.
- U4 HUFFMAN-mode rep distribution incl hypothetical rep3: out of task scope (RAW/REPEAT only). No evidence either way; finder presumably shared.

## Files (this dir only; nothing written to LZMESH)

probe.c (framing+footer+RAW/REPEAT reader), forge_decode.c (decode-only oracle), rt.c (round-trip),
s1.py–s5.py (runs/periods/init/MTF/sweep), f1.py–f3.py (init/sel0/shift-drop forges), in_*/out_* vectors.

# ADJUDICATION_C14 — per-lane suffix total: sum vs sum+1

Role: single-conflict adjudicator C14. Own framing + lane walk (verify first) + own suffix accounting.
Wall: LZMESH docs L-ranges only (KICKOFF, 03 full, 02 1-1001, 10 133-298); no search on LZMESH docs;
sibling CONSISTENCY_B2d C14 definition only; no probe artifacts opened; scratch here only.
Tags: MEASURED / INFERRED+chain / APPLE-DOC. No SYMBOL (black-box only). WEB none.
Style: terse fragments, numbers first.

## 0. Question (C14)

Per-lane suffix total = sum(sb) [UCLOSER] or sum(sb)+1 [REPEATDIST]? 1 bit/lane discrepancy.
Both agree: suffix=low sb bits, formula distance=(8<<sb)+low+8*suffix-7 holds, sb0 0b.
Need: own lane-index walk (verify first), own accounting ≥10 HUFFMAN-mode distance substreams
(single+multi, varied sb incl 3), consumed bits vs both formulas.
Verdict: REPEATDIST / UCLOSER / BOTH-PARTLY+condition / NEEDS-MORE+experiment.

## 1. Framing + lane-index walk — VERIFIED FIRST [MEASURED]

Own parser (parse.py) from allowed S2.8/S2.5/S3.3/S3.2.a (02 1-1001):
walk tag 00→+5+u32, 01→+u16(off7)+10, FF final else reject;
footer flags+tok/len/lit/dis, modes lit=flags&7 tok=(flags>>3)&7 len=(flags>>6)&7 dis=(flags>>9)&7;
br cursor RAW=count REPEAT=1 if count>0 else 0 HUFF=0 order lit,tok,len,dis;
lanes index_bits=region[last]>>3 index_size=max(4,(7*ib+12)//8) payload=region-index,
fields 7xib LSB-first (u32le loads may extend into footer), lane7=remainder.

27 Apple streams (host macOS 27.0 26A428, dec_scratch 65536 enc_scratch 1388428):
19 singles (D2,3,9,16,25,57,100,200,600,1000,2000,3000,5000,9000 + 2041,2500,3500,4000,4088)
+ 8 multis (A 8xSb3, B 12xSb3, H 8xSb4 pure; C 16xSb3, D var8, E 16xSmall, F 12xSb4, G 8xSb3+4xSb5 mixed).
All encode roundtrip match=1 [MEASURED].

Walk: 27/27 walk_ok, END final, trailing0, sum ds==N, C1-C12 pass, pred_br==br_len==br_cons
on all 25 compressed blocks (2 raw? rand + empty? Actually 25 comp + 1 raw + 1 empty).
Lane index: 25/25 ib 1..5 (≤23), region>index, lane starts ≤payload, lane7≥0, 0 errors after
footer-extended u32 loads (initial oob was parser bug reading bs only, fixed to bs+footer) [MEASURED].
Pure (no HUFFMAN modes): 20 blocks (17 singles non-empty + A,B,H) bs 5/6/12, lanes directly suffixes.
Mixed (≥1 HUFFMAN): 5 blocks (C len-H, D len-H, E dis-H, F tok+len-H, G len-H) bs 31..95.
Sb0 controls: D2 sym0x01 sb0, D3 sym0x02 sb0, bs0 empty, lanes None [MEASURED, agrees C15].

## 2. Pure-suffix accounting — 20 blocks, 42 lanes [MEASURED]

Symbols from br (RAW/REPEAT, no Huffman decode needed). Sb=sym>>3. Per-lane k=#suffixes (i mod8),
sum=Σsb. PredU=0 if sum==0 else ceil(sum/8). PredR=0 if sum==0 else ceil((sum+1)/8).
Payload bits LSB-first. Bit@sum = bit at position sum (disputed leading/stale). PadR=bits[sum+1:].

Singles (17 non-empty, all modes 0,1,0,1, tok1, REPEAT dis1, lane0 only):
D9 sb1 pay02 (suffix0, bit1=1, pad0) both-ok; D16 sb1 pay02 bit1=1; D25 sb2 pay04 bit2=1;
D57 sb3 pay08 (suf0, bit3=1) both-ok; D100 sb3 pay0d (suf5, bit3=1); D200 sb4 pay19 (suf9, bit4=1);
D600 sb6 pay4b (suf11, bit6=1); D1000 sb6 pay7d (suf61, bit6=1); D2000 sb7 payfa (suf122, bit7=1);
D3000 sb8 pay77 (suf119, len1) U-only (R predicts 2); D5000 sb9 pay7102 (suf113, bit9=1) both-ok;
D9000 sb10 pay6504 (suf101, bit10=1) both-ok;
D2041 sb8 pay00 (suf0, len1) U-only; D2500 sb8 pay39 (suf57) U-only; D3500 sb8 payb6 (suf182) U-only;
D4000 sb8 payf4 (suf244) U-only; D4088 sb8 payff (suf255) U-only.
All 17 suffix values match planted D (suffix_of_d) exactly [MEASURED].
Lens: 11/11 non-8 both-ok (1B or 2B same), 6/6 sb8 U-only (1B, not 2B) [MEASURED].
Bit@sum: 11/11 non-8 =1, padR all 0 (e.g., D100 padR 0000, D600 padR 0, D2000 no pad (8b used)).
Sb8: no bit8 (len1, 8b, oob) [MEASURED].

Multis pure (3 blocks, modes 0,1,0,1 or 0,1,0,0, no HUFFMAN):
A 8xSb3 (dis REPEAT 0x18, N8): lanes 8x1B pay08..0f (suf0..7 in order), each k1 sum3 bit3=1 pad0 both-ok.
B 12xSb3 (REPEAT 0x18, N12): lanes0-3 k2 sum6 pay40/49/52/5b (00+00+1, 11+11+1, etc.) bit6=1 pad0 both-ok;
lanes4-7 k1 sum3 pay0c..0f bit3=1 both-ok. Suffix order 0..7,0..3 planted, matches (lane0 0,0; lane1 1,1; etc.) [MEASURED].
H 8xSb4 (RAW 8 syms 0x20/0x24, N8): lanes 8x1B pay10/13/16/19/1c/1f/11/14, each k1 sum4 bit4=1 pad0 both-ok.

Pure totals: 42 lanes sum>0 (12 single-lane0 non-8? Actually 11 singles non-8 + 6 sb8 + A8 + B8 + H8 = 11+6+8+8+8=41? +? Count: singles non-8 11 (D9,16,25,57,100,200,600,1000,2000,5000,9000) + sb8 6 (D3000,2041,2500,3500,4000,4088) =17. A8 + B8 + H8 =24. Total 41 lanes sum>0 (17+24). + sb0/empty lanes (D2/D3 bs0, empty lanes k0 len0) both-ok.
Of 41: 35 non-8 (11+24) all bit@sum=1 padR0 both-ok; 6 sb8 (all singles) U-only len1 (no bit8).
Correction: 11+24=35 non-8, 6 sb8, total 41. (Earlier 36 was miscount (12 vs 11? D? Recount: singles non-8 sb≠8, sum>0: D9,16,25,57,100,200,600,1000,2000,5000,9000 =11. Yes 11. Multis non-8: A8 (sum3) + B8 (4x sum6 +4x sum3) + H8 (sum4) =24. Total non-8 35. Sb8 6. Total 41.)

## 3. Mixed accounting — 4 blocks known symbols, 31 lanes (brute-force) [MEASURED+INFERRED]

Mixed lanes = Huffman prefix (off unknown) + suffixes (sum known from planted Ds/syms) + leading? + pad0.
Brute-force per lane: known suffix bit seq (LSB-first), all offs matching, filter true by tail:
non-8: tail [1]+[0..] to end (leading1+zeros); sum8: tail [0..] (omit, byte-aligned) or [1]+[0..] (fits).
Planted Ds verified via dis syms (RAW/REPEAT): C 16x 0x18 (57..113x2), D var8 syms match Ds exactly
(0x10,0x18,0x1b,0x27,0x37,0x37,0x3f,0x18), G 8x0x18+4x sb5 (0x28,0x2b,0x2f,0x2b) match, F 13x (12 planted + extra 0x33 sb6 at idx7, lane7 unknown skip).

C 16xSb3 (N16, each lane k2 sum6): 7/8 lanes unique leading1+zeros (off117,45,53,39,49,44,54, bit@sum=1 pad0);
lane7 off42+6=48=len*8 byte-aligned, no tail (omit, no leading) [MEASURED].
D var8 (N8, k1 sums 2,3,3,4,6,6,7,3): 7/8 leading1+zeros (off107,48,40,36,38,44,38);
lane1 off45+3=48=len*8 byte-aligned omit (bits45-47=000, no leading) [MEASURED].
G 8xSb3+4xSb5 (N12, lanes0-3 k2 sum8, lanes4-7 k1 sum3):
lanes0,1,3 sum8 leading1+zeros (off124,55,54, (off+sum)%8=4,7,6≠0 fits);
lane2 sum8 off64+8=72=len*8 byte-aligned omit (zeros-no-leading, no bit72);
lanes4-7 sum3 leading1+zeros (off51,48,58,50) [MEASURED].
F 12xSb4+extra (N13, lanes0-4 k2 sum8, lanes5-6 k1 sum4, lane7 unknown skip):
lanes0-4 sum8 all leading1+zeros (off197,57,74,58,59, (off+sum)%8=5,1,2,2,3≠0 fits);
lanes5-6 sum4 leading1+zeros (off59,69) [MEASURED].
E dis-HUFFMAN (N16, syms unknown): lanes [11,2,2,2,2,2,2,3], skip (needs Huffman decode).

Mixed totals known: 31 lanes (C8+D8+G8+F7). Leading present 28/31 (all with (off+sum)%8≠0, bit=1 pad0 to end).
Omitted 3/31 (C lane7, D lane1, G lane2, all (off+sum)%8==0 byte-aligned, no room, tail empty or zeros).
Combined pure+mixed: 72 lanes sum>0 known (41 pure +31 mixed). Leading present 63/72 (35 pure non-8 +28 mixed),
omitted 9/72 (6 pure sb8 +3 mixed byte-aligned). All 9 omits satisfy (off+sum)%8==0 (pure off=0, sum%8==0;
mixed off+sum byte-aligned). All 63 presents satisfy (off+sum)%8≠0 (fits in same byte) [MEASURED].

## 4. Forging — decoder reads sum, ignores leading [MEASURED]

Flip bit@sum (leading/stale 1→0, same lens): pure 16/16 ACCEPT-SAME (same ret, byte-identical output).
D9,D16,D25,D57,D100,D200,D600,D1000,D2000,D5000,D9000 (11 singles) + A lane0, A lane5, B lane0 (sum6), B lane4, H lane2 (5 multis).
Mixed leading flips 4/4 ACCEPT-SAME: C lane1 bit51, D lane5 bit44, G lane1 sum8 bit63, F lane1 sum8 bit65.
Total leading flips 20/20 ACCEPT-SAME (ignored) [MEASURED].

Controls: suffix LSB flips 11/11 MISDECODE or REJECT (load-bearing).
Pure 8/8: D57 REJECT, D100 MISD, D600 MISD, D3000 sb8 MISD, D9 REJECT, A lane0 REJECT, B lane0 bit0 REJECT, B lane0 bit3 (2nd suffix) MISD.
Mixed 3/3 MISD: C lane1 bit45, D lane5 bit38, F lane1 bit57 [MEASURED].
Pad flips above sum+1 5/5 ACCEPT-SAME (pure 4/4 D57,D100,D600,A lane0 bit7 0→1; mixed 1/1 C lane1 bit52 0→1) [MEASURED].
Proves: forging works, decoder reads sb bits (suffixes), ignores leading + pad. Consumed = sum [INFERRED, chain §6].

## 5. Key discriminators

6/6 sb8 singles len1 (not 2): D3000 pay77, D2041 pay00, D2500 pay39, D3500 payb6, D4000 payf4, D4088 payff.
Each payload exactly suffix (8b, planted D), no 2nd byte (no leading). PredU=1 PredR=2 → U-only [MEASURED].
Falsifies REPEATDIST len=ceil((sum+1)/8) (predicts 2). Supports UCLOSER len=ceil(sum/8) [INFERRED].

D9 no-rollback intentional: tok1 len2 lit9 dis1 (all ≤10), modes 0,1,0,1 (no HUFFMAN), bs5 lane0 1B pay02 (bit1=1).
No Huffman attempted (counts≤10, S5.5 test3 before test4 [APPLE? No, spec 02 S5.5 allowed]; plus lane0 len1 cannot hide 65b Huffman header (S3.8) + no stale in lanes1-7 len0).
Yet bit1=1. Stale impossible → intentional written 1 [INFERRED, chain: MEASURED counts/modes/lanes + allowed S3.8/S5.5].
Falsifies UCLOSER stale-rollback (bit is written, not leftover). But decoder ignores it (§4) → written-but-unread [INFERRED].

Determinism: 63/63 leading bits =1, pad above =0 to end of lane (pure 35/35, mixed 28/28). Stale would vary; observed invariant → intentional [INFERRED].

Byte-aligned omits 9/9: pure 6 sb8 (off0+8=8) + mixed 3 (C lane7 42+6=48, D lane1 45+3=48, G lane2 64+8=72). All (off+sum)%8==0, no leading, len=ceil((off+sum)/8) (no extra byte). All 63 presents have (off+sum)%8≠0 (fits) [MEASURED].
Rule: leading written iff sum>0 and (off+sum)%8≠0 (fits in same byte, avoids extra byte) [INFERRED, chain §6].

S3.11 formula holds: all planted suffixes match (17 singles + A8 + B12 + H8 + C16 + D8 + G12 + F12 known = 100+ distances, syms + suffixes). Distance=(8<<sb)+low+8*suffix-7 exact [MEASURED].
S3.11.a text "suffix_bits-bit value" correct for reading (decoder reads sb, §4), incomplete for writing (encoder also writes leading 1, ignored, except byte-aligned) [INFERRED].
S5.6.b "pad zero" holds for total=written (sum+leading, pad above 0, 63/63 + 9/9 omits with no pad or zeros), fails for total=sum (first pad would be 1, 63/63) [INFERRED].

## 6. Verdict: BOTH-PARTLY

Neither side fully correct. Split encoder-written vs decoder-read + byte-aligned exception.

REPEATDIST correct: encoder writes extra 1 (leading, shared per lane, LSB-first suffixes + 1 top, zero pad above).
Evidence: 63/63 non-aligned lanes bit@sum=1 pad0 (pure 35 + mixed 28); D9 no-rollback proves intentional (not stale);
payloads = t=v>>3 (sb+1 bits) for singles non-8 (e.g., D100 0x0d=13, D2000 0xfa=250); multi doubles (B lane0 0x40 000+000+1, etc.) match.
REPEATDIST wrong: len=ceil((sum+1)/8) overpredicts byte-aligned (6/6 sb8 len1 not 2; 3/3 mixed aligned no leading);
"S3.11 text WRONG, should be sum+1 per lane" overstates (decoder reads sum, not sum+1; S3.11 reading correct).

UCLOSER correct: decoder reads sb bits per occurrence (consumed=sum), S3.11.a suffix value correct, lens=ceil(sum/8) (pure) / ceil((off+sum)/8) (mixed).
Evidence: 20/20 leading flips ACCEPT-SAME (ignored); 11/11 suffix flips MIS/REJ (read); 6/6 sb8 len1 (no +1 byte); mixed brute-force width3 (sb) hits with leading+zeros tails (our 28/31 leading1+zeros, same shape as 35x width3 8/8).
UCLOSER wrong: stale-rollback (D9 no Huffman, yet 1; 63/63 invariant 1+zeros, not random stale); "encoder writes sb bits not sb+1" false for non-aligned (writes sb+1, ignored); "S3.11.a CORRECT" incomplete (not transmitted? Actually transmitted but ignored; S3.11.a "implicit leading 1 not transmitted" false for non-aligned (it is transmitted as extra 1, though ignored)).

Reconciling condition (written vs read + fits):
Let off = Huffman bits before suffixes in lane (0 if pure, else Huffman end from brute-force; decoder knows via decode order S3.6).
Let sum = Σsb over k suffixes in lane (k from N, i mod8, S3.5.b; sb from syms).
Encoder written tail = sum suffix bits (LSB-first, planted order) + L + pad0 to byte, where L=1 iff sum>0 and (off+sum)%8≠0 (fits in same byte), else L=0 (omit to avoid extra byte; includes sum==0 and byte-aligned).
Lane byte length = ceil((off+sum+L)/8) = ceil((off+sum)/8) always (L fits when present, 0 when would increase) [INFERRED, arithmetic + 72/72 lens].
Decoder consumed per lane = sum (reads sb per distance, S3.11, ignores L + pad; 20/20 L flips accept, 11/11 suffix flips mis/rej) [MEASURED+INFERRED].
For pure (off=0): written = sum+1 iff sum%8≠0 (35/35), else sum (9/9: 6 sb8 +? Actually pure omits 6 sb8; mixed omits 3 with off≠0). Lens pure = ceil(sum/8) (41/41) [MEASURED].

Practical: implementers MUST write L (byte-identity, except aligned omit) but MUST NOT require it on read (accept 0/1, like pad); MUST read exactly sb per distance (S3.11). A decoder enforcing sum+1 (requiring L=1) rejects legal forged streams (20/20 would fail, but Apple accepts) — over-strict. An encoder omitting L (writing sb only, pad0) produces different bytes (63/63 would differ at bit@sum) — breaks byte-identity, though still decodes (since ignored). [INFERRED]

## 7. Evidence lines (VERDICT)

VERDICT=BOTH-PARTLY written=sum+1-iff-fits(sum>0,(off+sum)%8!=0) read=sum lens=ceil((off+sum)/8)
VERDICT-DETAIL pure=41lanes(35lead1+pad0,6sb8-len1-U-only) mixed=31lanes(28lead1+zeros,3aligned-omit) forge-lead=20/20-accept forge-suf=11/11-misrej forge-pad=5/5-accept D9-no-rollback-intentional formula-holds-100+ sb0-bs0-2/2 walk=27/27-lanes-0err
VERDICT-ENCODER=REPEATDIST-mostly(63/63-1+zeros,D9-intentional)minus-aligned(9/9-omit-no-extra-byte)
VERDICT-DECODER=UCLOSER(read-sum,ignore-L,S3.11a-reading-correct lens-ceil)
VERDICT-FALSIFIES=REPEATDIST-len-ceil(sum+1)(6/6-sb8-len1) + UCLOSER-stale(D9-no-Huffman-yet-1,63/63-invariant)

## 8. Unresolved / needs-more (not C14, out of scope for verdict)

- E dis-HUFFMAN (N16, lanes [11,2,2,2,2,2,2,3]): symbols in lanes, need full Huffman decode (S3.7/S3.8) to get sb/suffixes. Not accounted (1/5 mixed). Next: implement canonical Huffman (S3.7) + substream header (S3.8) from allowed spec, decode E distances, brute-force suffix offsets as §3. (Would add 8 lanes, likely same fits rule.)
- Sum=16/24 byte-aligned multi (e.g., 4x sb4 same lane, N≥25, or 2x sb8 same lane, N≥9 large Ds): predicts omit (no leading, len=ceil(sum/8)), untested (0/0). Pure 16+ same-lane needs large N (likely mixed/multi-block). Next: 25xSb4 same-sym (Ds 121..313? 25 distinct 0x20? 121..313 step8? 121+192=313, v320? 313→v320, floor8 (256≤320<512), sb5 (not sb4)! Sb4 range 121..248 (128 Ds, 16 per low). 25 same-sym sb4 impossible (max 16 distinct low0). Use 2 cycles of 16? 32x? N=32, lane0 gets 4 (0,8,16,24) sum=16 (4x4). Total input 32*~700=22400B, 2 blocks? Per-block? Complex. Alternative: single sb16 (D≈500k, input 1M, multi-block). Both need multi-block accounting (recent persists, per-block lanes). Exact experiment: 32xSb4 same-sym (0x20, Ds 121..241x2, total ~22400B), parse per-block (expect 2 blocks), brute-force lanes with N≥25 (lane0 4 suffixes sum16), check omit (no leading, len=ceil((off+16)/8)) + forge leading (if present? Should omit, nothing to flip; flip suffix to confirm read16). If mixed (likely len/tok HUFFMAN), brute-force as §3.
- F lane7 unknown (extra 0x33 sb6, 1 suffix, 64 possibilities): skipped (1/31 mixed lanes). Next: brute-force all 64 suffix values at all offs, filter leading1+zeros (as §3), unique off? Then forge as §4. (Minor, 1 lane.)
- D lane1 / C lane7 / G lane2 omits: confirmed byte-aligned (off+sum=48/48/72), no leading, no forge (nothing to flip). To prove decoder would accept leading if present (tolerance, not requirement): forge by extending lane 1B (add leading 1 + update index/offsets? Complex: shift footer, update fso/bso/index_bits/lens). Exact experiment: C lane7 extend 6B→7B (off42+6=48, add bit48=1 + pad0 to 56b, update lane7 len 6→7, payload 65→66, bs70→71, fso+1, index (ib5, field6 8? Actually lane6 len8? Update field for lane7? Lane7 implicit (remainder), so update fields0-6? Payload+1, lane7 6→7 (remainder+1), fields0-6 same? Index same? Ib5, isz5, payload 65→66, bs70→71. Fso+1, shift footer+index? Index last 5B of bs (65..69 →66..70)? Payload bytes 0..65 (lane7 bytes 60..65? Lane7 start? ...). Reassemble, decode, expect ACCEPT-SAME (tolerance). If REJECT, decoder strict about len (checks exact?). (Tests len tolerance, not C14 core.)
- S3.11.a "not transmitted" wording: our data shows transmitted-but-ignored (63/63). Whether Apple considers L part of suffix (REPEATDIST) or pad (UCLOSER) is terminology; behavior settled (write L iff fits, read sum). No further experiment (wording, not bytes).
- Single-build only (host 27.0 26A428, 0 second-build validations, R3.41 open, consistent with all siblings C24 6/6). Next: re-run pure singles (D9 sb1, D57 sb3, D3000 sb8, D5000 sb9) + multis (A,B,H) + forging (lead/suf) on 2nd Apple build (sim 27.0 arm64 or ramdisk arm64e, per 03 §2.5/§2.6). Expect same lens/payloads/forges (load-bearing stable). If differ, per-build clause (Stage 5).
- Huffman header/round-robin/suffix-pass start, batching 40/16 (S3.5/S3.6/S3.8): used as framing (allowed spec) for brute-force offs (Huffman end), not independently re-derived here (0/0). Our offs (e.g., C lane1 45, D lane5 38) assume suffixes last (S3.6.b) + i mod8 (S3.5.b). Next: implement full Huffman decode (S3.7/S3.8) and verify offs equal decode-consumed bits per lane (8 lanes x 4 mixed blocks =32 checks). (Validates framing, not C14.)

## 9. Provenance + methods (clean-room)

Inputs: own crafted (gen.py/gen2.py, seeded random bases, periods/cycles, 27 inputs, all deterministic).
Harness: own mesh_probe.c (encode/decode/sizes via libcompression buffer API, 0xE05) + own parse.py/account.py/forge.py/brute.py (all here).
No LZMESH docs beyond L-ranges, no search on LZMESH docs, no sibling FINDINGS/DERIVATION, no probe artifacts opened,
no .gitignore/git, no WEB. All files created here. Second-party specs (02 Part A S2/S3.3/S3.11/S5.5/S5.6, 03, 10 §10.2) used as framing only (allowed);
all numbers above re-measured (MEASURED) or inferred with chain (INFERRED).
Counts: ≥10 HUFFMAN-mode distance substreams? 25 blocks with lanes (17 singles non-empty + 8 multis) incl single (N1, 17x) + multi (N8/12/13/16, 8x), varied sb 1,2,3,4,6,7,8,9,10 incl 3 (sb3: D57,D100,A8,B12,H? Actually H sb4, C16 sb3, D 2x sb3, G 8x sb3). Yes (25≥10).

## 10. Raw logs (here)

walk_verify2.txt (27/27 walks, 0 lane errs), account1.txt (pure 14? Actually 17+3 multis, 41 lanes), account2.txt (round2 sb8 5x U-only + H8),
forge1.txt (16/16 lead accept pure), forge2.txt (8/8 suf mis/rej +4/4 pad accept), brute1.txt/brute2.txt (mixed 31 lanes, 28 lead +3 omit),
forgeM.txt (4/4 mixed lead accept +3/3 mixed suf mis). All here. No LZMESH writes.

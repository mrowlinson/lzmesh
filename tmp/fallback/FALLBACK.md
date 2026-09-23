# FALLBACK.md — encoder fallback + terminator probing (clean-room)

Scope: S5.3 steps 3,4 + S5.3.a-b + S3.12.c. Part A S5.3 = UNPROVEN hypotheses. Tested live.
Host: macOS 27.0 26A428, arm64, xcrun clang 21.0.0. Selectors e00,e01,e05,e09.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback/. Tools: probe.c, tokdump.c (own).
Framing walk (own, S2.8): tag00 +5+u32, tag01 +u16(@7)+10, ff end. Verified exact on 12 vectors
(empty,1,2,run22,run100,run10k,run16M,rand1k,rand100k,text10k,period3,mixed15k): sum ds==inlen,
ff lands final byte, trailing 0, decode round-trip match. MEASURED.
Run16M bytes = S3.13 exact: 01 00000001 1000 1000 41 07 fff6ffff00 0900 0100 0500 0100 0000 ff. MEASURED.

## 1. Per-block raw fallback (S5.3 step3)

Claim H1: per block, attempt COMP; if COMP not strictly smaller than raw region, or no dst fit,
restore recents + emit RAW same region; else emit COMP + save recents.

### 1a. Size trigger is C6 (footer_off < decoded_size), NOT total < raw_total. CONFIRM. MEASURED.

4 boundary COMP blocks kept even though total exceeds raw total by 1..4. All pass C6.
Over = tot-(ds+5). Diff_single = over+6 (if single). C6: fo<ds.

- fo-ds=-1, over+4 (max): seed0 alph171 50k blk2. ds847 fo846 tot856 raw852. Header @46064:
  01 4f030000 0f00 4e03. Footer @46910: 0a00 0100 0500 4f03 0000. Region6 @46073:
  c0 ff4c030000. Total 46921. Flags 0x000a L2 T1(REPEAT c0) N0 L5 D0.
- fo-ds=-2, over+3: seed6 alph172 50k blk2. ds855 fo853 tot863 raw860. Header @46106:
  01 57030000 0f00 5503. Footer: 0a00 0100 0500 5703 0000. Region: c0 ff54030000.
- fo-ds=-3, over+2: seed1 alph169 50k blk2. ds847 fo844 tot854 raw852. Header @45964:
  01 4f030000 0f00 4c03. Footer: 0a00 0100 0500 4f03 0000.
- fo-ds=-4, over+1 (min over): seed4 alph169 50k blk2. ds847 fo843 tot853 raw852. Header:
  01 4f030000 0f00 4b03. Footer same as above.

No COMP observed with fo>=ds (C6 violation). 0/200+ blocks. MEASURED.
Counterpart RAW: alph180 50k blk2 RAW ds859 (attempted fo inferred >=859, C6 fail). MEASURED flip
pair: same 50k shape, alph170 tail COMP (fo843<847) vs alph180 tail RAW (fo>=859).

Mixed streams (COMP+RAW same output, total<input, whole kept). MEASURED:
- text50k+rand20k (seed1234): COMP66324 tot16408 (fo16398<66324) + RAW3676 tot3681 =20090<70000.
  COMP header 01 14030100 0840 0e40. Footer 0000 0300 0c00 ee3f 0200. Tokens RAW e1 ff c0.
- text50k+rand50k: COMP66324 + RAW32768 + RAW908 =50095<100000.
- 50k rand+1k text: RAW16385 + RAW32768 + COMP1847 tot1051 =50215<51000. RRC.
- alph224 50k: CCR (2 COMP + tail RAW847). Total 49142<50000.
- alph250 50k: RCR. Total ~49976<50000.

Verdict: size trigger = C6 (fo<ds strict). S5.3 step3 phrase "not strictly smaller than raw bytes"
CORRECT to "footer_off >= decoded_size". Byte-identity must implement C6, not tot comparison.

### 1b. Destination-fit trigger. CONFIRM with quirk. MEASURED.

Seed0 50k (total 46921, last COMP856 vs RAW852, saves 4 on flip):
- cap46921 -> 46921 CCC (last C). Exact fit.
- cap46920 (total-1) -> 0. FAIL, even though flipped total 46917 fits with 3 spare.
- cap46919 -> 46917 CCR (last flips C->R). Fits +2 spare.
- cap46918 -> 46917 CCR. Fits +1.
- cap46917 (flipped exact) -> 46917 CCR.
- cap46916 (flipped-1) -> 0.
Deterministic x3 each. Non-monotonic: 46920 fails, 46919 succeeds.

Model INFERRED+chain: per-block fit checks block alone (no ff reserve). Last block COMP856 fits
exact in remaining 856 (cap46920), emits COMP, then ff @46920 out of bounds (cap 46920 = idx0..46919)
-> return 0. At cap46919 remaining 855, COMP856 no fit -> tries RAW852 fits -> emits RAW, ff fits.
Explains all 6 points + single cases:
- 10k text (COMP78+ff=79): cap79->79, cap78->0 (COMP fits exact, ff fails; RAW 10005 no fit).
- 1k random (RAW1005+ff=1006): cap1006->1006, cap1005->0.
- RRC mix (50215): cap50215->50215, cap50214->0, smaller->0 (last COMP1051<<RAW1852, flip larger, no help).

Verdict: dst-fit fallback EXISTS (COMP->RAW when COMP no fit but RAW fits). S5.3 step3
"or does not fit remaining destination" CONFIRM. Add quirk: ff not reserved, cap==pos+COMP_tot
exact emits COMP then fails on ff (returns 0) instead of flipping to smaller RAW. Byte-identity
must reproduce quirk (check block alone, append ff after, fail 0 if ff no fit).

### 1c. Scratch-cap reject S5.4.d ((len+lit+tok+5*dist)/16 > 0xf40). OPEN. No trigger observed.

Max observed metric 2048 (32768-lit block: (5+32768+1)/16). All COMP blocks 100..2100, threshold
3904 never reached. Budget cap 0xf3f0=62448/16=3903 sits just below 3904, so S5.4.d likely
unreachable via normal budget (needs overshoot >16). No RAW block proven to be scratch-reject
vs C6-fail (attempted counts discarded, indistinguishable). Needs overshoot test (long-match
budget overrun >16) to force sum>62464 while fo<ds. OPEN.

## 2. Whole-output fallback (S5.3 step4 + S5.3.b)

Claim H2: after loop, if total output exceeds input size, discard all, emit single whole-input
raw block + ff. Step4 distinct from per-block (S5.3.b).

### 2a. Threshold is sum(blocks) > inlen (strict, EXCLUDING ff), not incl-ff > inlen. CORRECT. MEASURED.

Ties (sum==inlen) kept, not collapsed:
- Single: 1500B alph195. Enclen1501 (sum1500==inlen1500) kept COMP. Header 01 dc050000 0f00 d205
  (fo1490). Footer 0a00 0100 0500 dc05 0000. Region c0 ffd8050000. Token REPEAT c0 (term).
  Sibling diff0 (enclen1500, sum1499==inlen-1) kept COMP fo1489. Max kept single sum==inlen,
  no kept single sum>inlen (502 singles, max sum-inlen 0).
- Multi: 40000B alph250. Enclen40001 RC kept. Sum=16390+23610=40000==inlen. Blk0 RAW16385
  (00 01400000 + payload). Blk1 COMP ds23615 fo23600 tot23610 @16390: header 01 3f5c0000 0f00
  305c. Footer 0a00 0100 0500 3f5c 0000. Region c0 ff3c5c0000. Max kept multi sum-inlen 0
  (tie found; 200-seed sweep max -2 otherwise).

Collapse on minimal over:
- Tie 40000 RC (sum40000) + 1-byte new-symbol mutation in blk1 region (pos16385/20000/30000/39999
  77->251/252/255, alphabet 250->251, new entropy) -> single R 40006 collapsed. 12/12 new-symbol
  muts collapse; 4/4 same-alphabet muts (->0) keep RC same sizes; 8/8 muts in blk0 RAW region
  keep RC (RAW size fixed, blk1 window? blk1 unchanged). Input diff 1B flips output RC40001->R40006.
  Pre sum inferred 40001+ (over >=1) triggers. MEASURED collapse, INFERRED exact pre (+1..+5,
  discarded, not directly readable).

No kept multi with sum>inlen (0/500+ mixed). All kept mixed sum<=inlen. All collapsed post
single R inlen+6 (payload verified == input via decode match + RAW verbatim spot checks).
Pure random 50k: pre 3-RAW sum50015 (16390+32773+852) >50000 -> single 50006. MEASURED.

S5.3.b (two-level fallback distinct) CONFIRM: per-block RAW (mixed R/C kept, total<input) and
whole single-R (total>input) both observed. Different outputs, different triggers (C6 vs sum>inlen).

Verdict: S5.3 step4 CORRECTED: "total output" = sum(block totlens) BEFORE ff (ff appended step5).
Condition strict > (== kept). Spec text "exceeds the input size" holds if read as excl-ff; if read
as incl-ff, WRONG (single 1501>1500 kept). Byte-identity: collapse iff sum_blocks > inlen.

## 3. Block-terminating token (S5.3.a) + recent-distance persist/restore (S3.12.b-c)

Claim H3: block terminated by artificial token (remaining lits + len2 match at rep-slot 0) if any
source remains uncovered at block end. Len2 = S3.9.b (match_code0, len_short0 when new0).

### 3a. Terminator len2 rep0. CONFIRM (refined: truncated, lit almost always escape). MEASURED.

Byte-region reads (token mode RAW/REPEAT only; HUFFMAN skipped per role):
- 16 terminator blocks (last/repeat token c0 = lit3,new0,rep0,len0): text+rand b0 (RAW e1 ff c0),
  sandwich b0 (RAW ff c0), a170 50k b0,b1,b2 (REPEAT c0 x3), OVER seeds b0,b1,b2 x4 (11 c0),
  single-tie 1500 (REPEAT c0), multi-tie blk1 (REPEAT c0), kind0 blk0 (RAW ff c0). All c0 lit3.
  >=10 blocks satisfied (16).
- Non-terminator lasts (long match, exact fill, no truncation): v_mixed single RAW tok2 last c7
  (lit3,new0,rep0,len7 escape, long); v_run10k REPEAT 07 (lit0,rep0,len7 escape, len9999);
  sandwich last REPEAT ff (lit3,new1,len31 escape, lit13945+len59739=73684 exact); CRC blk2
  REPEAT c7/cf (rep0/rep1 long, dist0). Last blocks ending at input end with real long match
  have NO terminator (exact, S5.3.a "if remains uncovered" false). Last random blocks (no real
  match) DO have terminator c0 even though last (lit==ds, match truncated).

Truncation INFERRED+chain: terminator blocks have lit runs summing to ds (or ds-1+first-byte),
match len2 extra beyond ds (e.g., a170 blk1: lit32768==ds32768 + match2 =32770 vs ds32768, over2;
blk2: lit847==ds847 +2; single-tie: lit1499+first1=1500==ds +2). Decoder must truncate last match
to ds (stop at block fill, ignore remaining 2). Consistent with C21 (no tokens remain, mid-token
remainder discarded) + round-trip correct. Non-terminator lasts sum exact (sandwich last
13945+59739=73684). Explains correctness for random (terminator dist1 bytes need not match,
truncated, never emitted).

Lit_short distribution: 16/16 lit3 (escape, 0xc0). Lit 0/1/2 terminators (0x00/0x40/0x80) NOT
observed (0/100+ terminator hunts across text/period/low-alph). Predicted when block ends 0..2
lits after last match (rare alignment). OPEN (existence unproven, likely rare but legal).

Last-token 0x47 case (save/restore test blk1 last): lit1,new0,rep0,len7 escape (long, not len2).
Last with long match, no terminator. Consistent.

Verdict: S5.3.a CONFIRM for blocks needing artificial termination (non-last + last-random):
last token len2 (len_short0) at rep0. CORRECTED refinement: lit almost always escape (remaining
large); match truncated to ds (never emitted). Small-lit (00/40/80) OPEN.

### 3b. Recent persist across blocks/RAW (S3.12.b). CONFIRM. MEASURED+INFERRED.

CRC sandwich (60k text +60k rand +60k text, tags CRC):
- Trial0 blk2 (COMP after RAW): REPEAT c7 (lit3,new0,rep0,len7 escape, long), dist_count0.
  No new dists in block, rep0 long match len59959 (lit10928+59959=70887==ds). Rep0 must come
  from before RAW (blk0 set 1 new dist, RAW no updates). Dist1 impossible (text no 59959-run;
  input bytes MEASURED no doubles; decode correct so dist must match, hence dist!=1).
  Therefore recents persisted across 32768B RAW. MEASURED tokens/dist0 + INFERRED dist!=1 chain.
- Trial1 blk2: REPEAT cf rep1 long dist0 (second slot persists too).

Initial recent[0]=1 CONFIRMED (run10k first block rep0 dist1 run, dist0, decode correct).
Slots1-3 initial OPEN (likely 1, needs first-match-at-distX test).

### 3c. Encoder save/restore parser recents across RAW attempt (S3.12.c). OPEN (design + inconclusive run).

Why hard: emission uses decoder recents (clean, persist), parser uses working recents (polluted
if no restore). Observing rep in next COMP proves emission persist (3b), not parser restore.
Parser restore affects CHOICE (lazy rep vs new, +1/+2 takeover), not correctness. Both restore
and no-restore decode correctly (spec note correct in principle).

Discriminating design (two COMP regions separated by one RAW, B/B' tail-fixed):
- B/B' 32768B, same base random seed, same tail 1k, differ only 20B plant (len20 at dist1000 vs
  dist3000, pos16000). Both force RAW (1 small match saves ~15 < overhead ~30, C6 fail).
  Pre-B recents = initial or A-set (add A: 200B with dist100 len50 to set restored [100,...]).
- C: run20 'Z'*20 + 20k text, or better C with dist1000 len20 at pos0 + distX at pos1 to trigger
  lazy takeover iff starting rep0==1000 (polluted) vs 100/new (restored). Starting rep0 differs
  (1000 vs 3000/1), lazy +1 rep0 check differs, first-token lit/match shift observable in byte
  region (RAW tokens) + dist_count.
- Predict: restore -> C block identical across B/B' (parser starts clean). No-restore -> C differs
  (rep0 1000 vs 3000, different lazy). Control window: B tails identical (C small-dist window same).

Run (simplified, no A, C run20+20k text, B plant1000 vs 3000, 20B diff): outputs IDENTICAL
(RAW16385 + COMP36403 tokens c7 e1 ff, enclen32869 both). INCONCLUSIVE (single-match no-choice:
C first match dist1 len10 run, rep in both clean [1..] (slot0) and polluted [1000,1..] (slot1),
Step1 "rep->take as is" same path; emission uses decoder clean -> rep0 both). Proves C independent
of B content in this shape, not restore. Needs lazy-triggering C (new-vs-rep at pos0 + rep0 match
at +1) per design above. OPEN, blueprint ready.

First-byte to lits CONFIRMED (v_mixed enc[9]=0x41==input[0], tie/OVER regions start with lit;
first COMP lit_count>=1 always). Parse pos at 1 OPEN (pos0 no history, 0-vs-1 indistinguishable).

## Per-claim register

- S5.3 step3 size trigger (COMP vs RAW): CORRECT to C6 (fo<ds). MEASURED (4 overs + flips).
- S5.3 step3 dst-fit (+restore/emit RAW): CONFIRM + quirk (block-alone check, ff post-fail, 46920->0
  vs 46919->R). MEASURED.
- S5.3 step3 save/restore recents (emission): CONFIRM implied (decode correct across RAW; 3b).
  Parser restore: OPEN (design ready, run inconclusive).
- S5.3 step4 whole fallback (Ss5.3.b distinct): CONFIRM distinct; CORRECT threshold to sum_blocks
  (excl ff) > inlen strict (ties kept). MEASURED.
- S5.3.a terminator len2 rep0: CONFIRM (16 c0); CORRECTED truncation + lit-escape-always observed;
  small-lit OPEN. MEASURED.
- S3.12.b persist: CONFIRM (rep long dist0 after RAW, dist!=1 chain). MEASURED+INFERRED.
- S3.12.c parser save/restore visible: OPEN (emulation-clean explains all; lazy design pending).
- S5.4.d scratch-cap: OPEN (max 2048/3904, likely unreachable).
- S5.3 step2 init {1,1,1,1}/first-byte/pos1: slot0=1 + first-byte CONFIRM; slots1-3 + pos1 OPEN.

## Exact bytes index (offsets from block start unless noted)

- OVER max (ds847 fo846): header 01 4f030000 0f00 4e03; footer 0a00 0100 0500 4f03 0000;
  region c0 ff4c030000. File tail: ..39 0a00010005004f030000 ff.
- Tie single (ds1500 fo1490): header 01 dc050000 0f00 d205; footer 0a00 0100 0500 dc05 0000;
  region c0 ffd8050000.
- Tie multi blk1 (ds23615 fo23600): header 01 3f5c0000 0f00 305c; footer 0a00 0100 0500 3f5c 0000;
  region c0 ff3c5c0000.
- Mixed COMP66324: header 01 14030100 0840 0e40; footer 0000 0300 0c00 ee3f 0200; toks e1 ff c0;
  lens 1c07ff02c30000ffc13f0000.
- Sandwich last exact (ds73684): token REPEAT ff; lens ff76360000ff3ae90000 (lit13945 len59739).
- CRC persist blk2 (ds70887): token REPEAT c7 (rep0 long) dist0; lens ffad2a0000ff2eea0000.

## Unresolved list

1. S5.4.d reachability (needs overshoot >16 while fo<ds).
2. Small-lit terminators 00/40/80 (needs block-end 0..2 after match; 0/100+ so far).
3. Parser save/restore (needs lazy C per blueprint; run simplified inconclusive identical).
4. Initial recents slots1-3 (needs first-distX rep test).
5. Whole pre exact for collapsed +1 (discarded; inferred from 1B-flip, not directly read).
6. HUFFMAN-token terminators (role excluded; need lane reader from sibling).

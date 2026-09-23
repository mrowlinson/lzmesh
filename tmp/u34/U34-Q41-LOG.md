# U34-Q41-LOG — Q41-SUFFIX (query-probe, suffix-pass formula)

Lane: QUERY-PROBE. Rig: `tmp/queryprobe/oq.py` (FIXED, unmodified).
Reads (wall): oq.py FULL (86 lines) + SPECFINAL-v8 S3.11 zone + U34-Q40-LOG.md FULL +
MAILBOX.md tail (#111 staging L5263-5271 + R154-160 rows; file ends L5290).
Seed base: 90000 (disjoint from Q40 40000/50000/60000/777000). Cap: 800 encodes.
NO commits (brief).

## 0. Wall note (honest)
- S3.11 locate required read_file probes (L200-229, L300-339); zone read L340-409
  exposed S3.10-tail + S3.11 + S3.12 + S3.13-head. S3.11 ONLY is used below;
  S3.10/S3.12/S3.13 content is NOT cited, NOT used. Over-read flagged, unused.
- TRUE oq.py API (re-read after `probe`/`one` AttributeError; first read misrendered):
  `encode(data, alg)`, `verdict(blob, alg, raw_len)` -> (status, ret, out),
  `parse_comp(blob)` -> dict{ds,bo,fo,len,blklen,end_ok,modes,tc,lc,litc,dc,
  m1..m4,hibits,ib,idx_size} or err string. NO `probe`, NO `tags`. alg=0xE05.
  All Q41 observations are (OUT_LEN, parse_comp, rt-ok) + input params/sha.
- ENCODE CENSUS vs CAP 800: smoke 2 + batch A 250 + batch B 282 + reruns 288
  (144 pairs x2) = 822. CAP EXCURSION +22 (+2.75%). Flagged; no further encodes.

## 1. S3.11 text (v8 L348-359, verbatim zone)
Rule: After the batch-40 payload pass, each lane MUST make a suffix pass over
EmitBuf bytes [bw, nIO) while rem<32 to emit (flush) bits. Suffix pass ends when
rem>=32 or output is full. Remainders <32 are expected and NEED NOT be emitted.
Lanes where nH==0 MUST NOT emit pad bits: pass terminates immediately during skips,
never observing more than 12 skips (see S3.12). Pads bits are emitted ONLY after
the FIRST observed Huffman use; pre-first-use skips MUST emit nothing (see S3.12).
Evidence: CR-970 [single-host27].
OPEN: suffix-pass formula (exact skip-subtract amounts).

## 2. Formula candidates + discriminating predictions (black-box via oq.py)
- C-SKIP8: each skip subtracts exactly 8 (bit-domain rem step = 1 byte).
  Predict: pad/flush-byte count (OUT_LEN minus content) steps with period 8 in
  skip-run length; paired prefix sweep (T-PAIR-PREFIX) shows OUT_LEN steps of 8B
  per 8 added pre-first-use skips IF pre-first-use skips counted (else flat).
- C-SKIPLAST: each skip subtracts lastL (last Huffman code length, adaptive).
  Predict: step period varies with code-length profile (u-dependent); u-sweep shows
  non-constant OUT_LEN step sizes correlated with lastL proxy (litc/dc shape).
- C-SKIP1: each skip subtracts exactly 1 (unit steps).
  Predict: OUT_LEN steps of 1B per added skip (fine-grained staircase).
- C-SKIP0: skips subtract nothing; pass ends at first skip run (12-skip bound is
  observational, not a rule).
  Predict: OUT_LEN flat in skip-run length beyond the first skip; T-PAIR-PREFIX flat
  in s for all s>=1.
- C-NH0 (nH==0 clause): lanes with nH==0 emit ZERO pad bits.
  Predict (T-PAIR-NH0): input pairs equal except one lane nH 0-vs->0 differ in
  OUT_LEN by exactly that lane's pad contribution; a fully-nH==0 suffix adds 0B.
- C-FIRSTUSE (first-use gate): pre-first-use skips emit nothing.
  Predict (T-PAIR-PREFIX): OUT_LEN flat in prefix-skip length s (content equal).

## 3. Method (Q40 seed discipline, new base)
- seed = 90000 + 7k + pass, k = input index, pass = 0 fresh / 1 rerun.
- Fresh `random.Random(seed)` per input. sha256 recorded per input.
- Families (suffix-targeting: vary dc/tc/lanes-proxy-u):
  A: 2-seg concat periodic(p1)+periodic(p2), vary p1/p2/split -> tc~2, dc varies.
  B: periodic(p) + random tail(t), vary p/t -> tc varies, dc small.
  C: random over u symbols, vary u/n -> lane-count proxy sweep, dc~0.
  D: repeat-with-gap (matches at distance d), vary d/rep -> dc sweep.
  E: 3-seg concat -> tc~3.
  F: single-symbol run + periodic (nH==0-lane candidates).
  T-PAIR-PREFIX: fixed Huffman-rich body + zero-prefix of length s in 0..20.
  T-PAIR-NH0: paired inputs, one lane single-symbol (nH==0?) vs two-symbol.
- Batches ACTUAL: A (250 fresh, k=0..249) broad coverage; B (282 fresh, k=250..531)
  controlled sweeps: B1 n=1..100 p=9 (k=250..349); B2 u=2..40 n=300 (k=350..388);
  B3 zero-prefix s=0..40 + FIXED body per(9,200,Random(424242)) (k=389..429);
  B4 split 140..160 FIXED bases (Random(111)/Random(222)), centers (p1,p2)=(10,13)
  [k=430..450] and (18,5) [k=451..471]; B5 run [7]*L L=1..60 (k=472..531).
  B3/B4 use fixed sub-bases (documented controlled-sweep exception; input seed still
  90000+7k). Reruns: 144 pairs (A every-10th 25 + B3 all 41 + B4 all 42 + B5/10 +
  B1/13 + B2/13), signature = full (OUT,ds,bo,fo,modes,tc,lc,litc,dc,rt).
- Driver: heredoc python, sys.path tmp/queryprobe, oq.encode/verdict/parse_comp,
  alg 0xE05. No file writes except this log. No commits.

## 4. Batch A (broad coverage) — results (k=0..249, 250 encodes, rt-ok 250/250)
- COMP 221 / RAW(tag=00) 29. OUT==fo+11: 221/221. end_ok True all COMP.
- modes: {512:82, 8:56, 0:22, 1042:15, 18:15, 10:13, 2:7, 74:4, 514:3, 64:2,
  584:1, 66:1}. (m1m2m3m4): 0001:82, 0100:56, 0000:22, 2202:15, 2200:15,
  2100:13, 2000:7, 2110:4, 2001:3, 0010:2, 0111:1, 2010:1.
- dc: 0,1,2,3,7,9,13,14,16,19,23,24,26,27,28,30,34,37,53,56,57,58,108,111,112,
  116,120,211,223,226,227,228. tc: 1,2,3,8,10,11,15,16,19,20,22,23,25..30,32,
  33,35,36,41,59,63,66,121,125,129,231,236,238,239,245. lc: 1..12,14,16..18,
  20..23,25..27,29,30. ib: 1,4,5,6,7 (absent iff fo==bo).
- fo-bo: {0:17, 5:94, 6:41, 7:9, 12:2, 21:3} + large tail (45..772, 55 rows:
  all m1=2 Huffman-lits rows, fo-bo grows with litc, e.g. litc=900 -> 769..772).
- bo-9 range 2..862. A-family (m=0008,tc=2,dc=2): bo-litc = 16 + (lc-4) EXACT for
  n=300(lc=4->16), n=900(lc=12->24), n=510(lc=8->20,lc=4->16), n=120(lc=4->16)
  except k=0 (lc=2 -> 14, fits!) — i.e. bo = litc+12+lc for these 41 rows.
- KEY PAIR (same bo, fo+-1, all other header fields equal):
  k=1 A n=300 u=22 s=90007 sha=4f0cd6f4 OUT=56 bo=39 fo=45 m=0008 tc=2 lc=4
    litc=23 dc=2 (p1=10,p2=13,sp=150)
  k=13 A n=300 u=21 s=90091 sha=49bc9f19 OUT=55 bo=39 fo=44 m=0008 tc=2 lc=4
    litc=23 dc=2 (p1=18,p2=5,sp=150)
  -> the [bo,fo) byte count (6 vs 5) is content-determined (periods/symbols), not
  count-determined. Followed up in B4 (split is NOT the knob).
- fb=0 rows exist with AND without Huffman modes (k=0 m=0008 litc=5; k=50 m=0200
  litc=67; k=200 m=0000; k=228/240/244 m=0000; k=241 m=0200) while m=0000 rows
  k=4/16/20/24/32/36 show fb=6/6/6/6/6/5 -> [bo,fo) is NOT purely suffix pads
  (all-RAW-mode rows can carry 5-6 [bo,fo) bytes). Weakens any fb-as-pads test.

## 5. Batch B (paired discriminators) — results (282 encodes, rt-ok 282/282)
- B1 n-sweep p=9 (n=1..100): n<=35 RAW (OUT=n+6, tag=00); n=36..41 COMP m=0248
  tc=1 litc=9 dc=1 OUT=37 bo=21 fo=26 fb=5; n=42..46,48..100 m=0208 OUT=38 bo=22
  fo=27 fb=5; n=47 single-point blip back to m=0248/OUT=37 (fresh-random base per
  n = content noise, documented confound). OUT flat 38 over n=48..100 (53 added
  bytes, zero change). NO period-40/8/32 steps. RAW->COMP threshold n=36.
- B2 u-sweep n=300 (u=2..40): mode ladder u=2:m=0452(tc=42,dc=36,OUT=124) ->
  u=3..8:m=0412 -> u=9..13,15:m=0012 -> u=14,16..23,25,26,31,32,34..36:m=0002 ->
  u=24,27..30,39:m=0202 -> u=33,37,38,40:m=000a(dc=0,tc=1,litc=300). OUT rises
  124->247 monotonic-ish; bo small (10..57); fo-bo 103->221. tc falls 42->1 as
  u rises (matches vanish). No lane-count step discontinuities; mode choice is
  statistic-driven, content-sensitive (u=2 m=0452 here vs m=0002/0042/0040 in A).
- B3 prefix s=0..40 (FIXED body): s=0 OUT=38(m=0208,tc=1,litc=9); s=1 OUT=39
  (litc=10); s=2 OUT=40(litc=11); s=3..9 OUT=40 FLAT (m=0200,tc=2,litc=10);
  s=10..40 OUT=41 FLAT (lc 2->3 at s=10; tc=2,litc=10). fb=5 throughout.
  40 zero-bytes cost +3B total; stretches s=3..9 (7B) and s=10..40 (31B) show
  ZERO marginal cost. BUT prefix parses as a match token (tc=2 for s>=3), so
  this measures match-length absorption, NOT skip cost. Samples:
  s=0: sha=a7d25301 OUT=38 bo=22 fo=27 m=0208 tc=1 lc=2 litc=9 dc=1
  s=10: sha=8d302ab0 OUT=41 bo=25 fo=30 m=0200 tc=2 lc=3 litc=10 dc=1
  s=40: sha=edccbbc2 OUT=41 bo=25 fo=30 m=0200 tc=2 lc=3 litc=10 dc=1
- B4 split 140..160 (FIXED bases): c1(p1=10,p2=13) ALL 21 splits IDENTICAL
  OUT=56 bo=39 fo=45 fb=6 m=0008 tc=2 lc=4 litc=23 dc=2 (e.g. sp=140
  sha=9d54b5bf; sp=150 sha=1c7ad1d1; sp=160 sha=fce2237b). c13(p1=18,p2=5) ALL
  21 IDENTICAL OUT=55 bo=39 fo=44 fb=5 (e.g. sp=140 sha=8ab09d39; sp=150
  sha=edc055ab; sp=160 sha=bf45800e). Split position does NOT move (bo,fo);
  the k=1/k=13 fb 6-vs-5 split is (periods,symbols)-content, stable +-10.
- B5 run L=1..60: L<=21 RAW (OUT=L+6); L>=22 COMP m=0049 (m1m2m3m4=1110,
  NO Huffman substream) tc=1 lc=1 litc=1 dc=0 OUT=23 bo=12 fo=12 fb=0,
  IDENTICAL all 39 rows (e.g. L=22 sha=8925c252; L=60 sha=2e491c14).
  Non-Huffman extreme: zero [bo,fo) bytes, OUT flat in L. RAW->COMP at L=22.

## 6. Reruns — results (144 pairs, 288 encodes, 0 mismatches)
- A every-10th (25) + B3 all (41) + B4 all (42) + B5 every-6th (10) + B1 every-8th
  (13) + B2 every-3rd (13): full-signature recompute pairs, all IDENTICAL.
  Encoder deterministic on this box for all probed classes. B3-flat / B4-identical
  / B5-flat claims are determinism-backed (B3 41/41, B4 42/42 rerun-clean).

## 7. Tally (per candidate CONFIRM/REFUTE/UNTESTED)
- C-SKIP8 (skip subtracts 8): UNTESTED. No input knob isolated skip counts. B3
  31-flat and B1 53-flat stretches are token-structure absorption (matches absorb
  length; B3 tc=2 proves prefix is a token, not skips), not skip evidence. No
  period-8 steps seen anywhere, but absence is not refutation without a skip knob.
- C-SKIP1 (skip subtracts 1): UNTESTED (same reasoning; no +1B/skip staircase
  attributable to skips; content confounds unseparated).
- C-SKIPLAST (skip subtracts lastL): UNTESTED (u-sweep shows no adaptive step
  pattern tied to code-length proxy, but skip counts unknown -> no test).
- C-SKIP0 (skips free / pass ends at skips): UNTESTED, consistent (all flat
  stretches compatible; B4 split-invariance compatible; no contradiction in 532
  fresh + 288 rerun; isolation not achieved -> cannot CONFIRM).
- C-NH0 (nH==0 lanes emit zero pad bits): UNTESTED, lean-consistent. B5
  (all-substream-non-Huffman m=0049) gives fb=0 + OUT flat over L=22..60 (39/39,
  rerun-backed) = zero pad-like bytes at the no-Huffman extreme. BUT batch A
  shows m=0000 (all-RAW) rows WITH fb=5..6 (k=4/16/20/24/32/36), proving [bo,fo)
  carries non-pad bytes (index?), so fb=0 is necessary-not-sufficient evidence
  and per-lane pad separation is impossible black-box. No contradiction found.
- C-FIRSTUSE (pre-first-use skips emit nothing): UNTESTED (B3 prefix turned out
  to be match-token content, not pre-first-use skips; no skip construction exists
  black-box).
- Structural CONFIRMs (not S3.11, recorded): OUT==fo+11 on 221/221 batch-A COMP
  (programmatic) + all 226 batch-B COMP consistent (B1/B3/B4/B5 exhaustive per
  constant segments; B2 8/39 spot-checked across ladder; 144/144 rerun signatures
  consistent); RAW<->COMP thresholds (B1 n=36, B5 L=22, RAW OUT=n+6 both);
  bo=litc+12+lc on 41/41 A m=0008 rows; determinism 144/144 pairs.

## 8. S3.11 standing + gaps
- STANDING: S3.11 HOLDS-uncontested (zero contradictions in 822 encodes), OPEN
  formula (exact skip-subtract amounts) REMAINS OPEN. Black-box (OUT,bo,fo,header)
  probing CANNOT isolate skip counts: length growth is absorbed by match tokens
  (B1/B3/B5 flat stretches), and the 1B [bo,fo) flips (k=1/k=13 class, B4-stable)
  are fine-content effects with no count model. Suffix-pass emission, if present
  in [bo,fo), is inseparable from index/table bytes (m=0000 rows carry fb=5..6
  with no Huffman substream at all).
- GAPS (for Q42+ lanes): (1) skip-count knob (needs EmitBuf/bitstream visibility
  or white-box); (2) [bo,fo) layout (index vs pads vs tables per mode class);
  (3) fb 0/5/6 flip rule (content threshold unknown; B4 split excluded); (4) 12-
  skip bound + rem units (white-box only); (5) per-lane pad separation (needs
  per-lane emission bytes, not totals); (6) B1 confound (fresh base per n; rerun
  with fixed base if n-steps ever matter); (7) cap accounting (822/800, +22).

# Q15-ANSWERS — pack7's 5 legs: input bytes + coverage goldens

Rig: oq.py dlopen Apple libcompression, alg 0xE01 all, rt=verdict roundtrip.
Wall: sibling ONLY (GAPLOG-pack7 + Q11-ANSWERS/REQUEST/run_q11.py +
SPECFINAL-v2 §5.5/§5.6 + oq.py). No Q7/Q9/Q10/pack reads. No commits.
KEY RULE: every leg files INPUT bytes alongside OUTPUT.
Status: FINAL — all 5 legs p/q/r/s/t done (FLUSH1 p+q, FLUSH2 r/s/t).

## Budget
Used: 14 encodes / 30 (7 vecs x2; determinism x1 + rerun-hash x1 each,
all reruns byte-ident). Headroom 16.

## Leg (p) — e5 EXACT input byte order — CONFIRMED

Input = C exactly: block [01..07] x10 ++ block [01..2C] x10
(code: `bytes(list(range(1,8))*10 + list(range(1,0x2D))*10)`, n=510 u=44).
Re-derived from Q11-REQUEST L30-32 in-wall restatement (= Q10 e5 layout)
+ run_q11.py L52 (block-repeat order pinned: whole-block x10, NOT
interleaved). Re-encode reproduces the filed e5 profile (Q11-REQUEST L16:
44 RAW lits + 2 matches, 80B) EXACTLY.

e5: n=510 u=44 tag=01 COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 body=59B rt-ok rerun-ident
sha256=7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d
body opens with 44 verbatim lits 01..2C (m1=0 lit-RAW) then tok/len/dist
payloads; body_len=59 (NOT 43 — 43B is not e5's body, see leg r note).
IN_HEX[510B]: 010203040506070102030405060701020304050607010203040506070102030405060701020304050607010203040506070102030405060701020304050607010203040506070102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c
OUT_HEX[80B]: 01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff
Verdict: (p) DONE. e5 layout = C, pack7 "repeats-first" hypothesis
CONFIRMED as exact order; e5 DIF was coverage-only, input now pinned.

## Leg (q) — HUF-kept vector input bytes (h1-class) — IDENT

h1 = SHUF(C, seed=7), exact run_q11.py recipe (xorshift32 + Fisher-Yates
i=n-1..1, j=draw()%(i+1)). Re-encode output is BYTE-IDENTICAL to filed
Q11 h1 FULL golden (L133, 402B IDENT via programmatic compare).
Input bytes (never before filed) below alongside output.

h1: n=510 u=44 tag=01 COMP out=402 modes=0x000a m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 body=381B rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
IN_HEX[510B]: 010a040c220404201a0604212b260b09260616032314061b1b0a1a180c1c1011182701050e01050604081d1322231e17260e140f250e12011d2a082526061920070c040d030f191f0a270d131715082b021e061d180717161d010907141a0910081b1e02212428190301120d0d0e05242426172b072a1f041b0b022a0f051a011226011e0a0728080b16100527101b2b23110d22052a14280906101d0e28070d161a27100f0e191e2c1c080a13141b050309200512060413112718072204182619121c24070c1b2909022b09030328210c2b1921020b032a172329230223290501280407131f2a0201232a130c20122508071e02280611072b152c2b04170c051505030323252929081d041403052c050a1f071422262c1a0b060501160f010306181c161f05201c151102031f240b13200f181a1e0b1127020d1301270f020d07060406020429050505110a02150d092c271a23022522261f25192103240615252813181c07100b21051f090311041b29172c2408222b100207191206102c0e0a01262c2505190f02011e15130e1b0f1b111c02111d1e0a2421282b2522290a021403151f080c1801220e1216031f181c101503161d07071a241d060121202a0b1a2a2802250c170617200c140307120e24212303211604021c06041c2701200104070b040f2c062927090717201d2c15290114221e06190d16042a0312
OUT_HEX[402B]: 01fe0100000f008701c0fffa010000020005007e000000c283cbde07b62fabe05b207d4fb52ab78cc6b36c76008ab416554d570e19c9bf110156f0d6103c574d3b08c2da02e32b4a2b5774b1711fb881aded36d2eb29dd0493f28aade4fde931f62d25ce78b2330046b1c8415fbb7eb00b1be331de2ef02e056e69f94d3b04433bb8821f4f3a038e5f469891071e331eaf73fef369bfc7a36e7d231794950003e31b810e32f7a69d5f06db143f22dfa1224c9742b11926b42c604317a0951247a9a7bcc2b44e88fa46e19a2d11e365524d278d45fbb18896f595235d3f4f922108e7c66385e4f6ff9f8310a20715d4cca3f9b70dc0053d789708e3b05d1ea03adaafecd25d246c88be5b286e50ad7e4e77436c4f74dde3d56836ca8174af2cd02b0c12aee7df04e3704d07f24de759eca527ffe5ef859d373e6e8f429cc626e40c783dc2d04a3ae094cffb0bcdcf78c336905f0ae378798f7407fc4fdb706a0c8ae4db8fcc368848a06124900b3db36b4969d7fa1ebabeafaae360719f30a7f90476ebb66ddb320a0001000500fe010000ff
Verdict: (q) DONE. h1-class input+output filed together; recipe
reproduces filed golden byte-exact (seed-7 SHUF deterministic).

## Leg (r) — 43B source vector — DONE (defined-golden)

Source: C[0:43] = [01..07]x6 ++ 01 (n=43, u=7). Rationale: pack2
43B source out-of-wall (pack7 gap-4, parent cite still owed); this
leg files a DEFINED 43-byte-input golden so byte-compare is
unblocked. Oracle emits COMP 30B: 7 verbatim lits + d7 match.
bo==fo=19 (empty-region class, cf pack7 battery d06/f-leg).
NOTE: e5 body (leg p) = 59B, so 43B is not e5's body either —
pack2 cite still needed for the original 43B-body vector.

r43: n=43 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=2
litc=7 dc=1 bo=19 fo=19 ib=n/a(bo==fo) body=9B rt-ok rerun-ident
sha256=b8b3f3e11de0ea995be7390af44b02215369a0a42b00c3e1ea84318dabb29bad
IN_HEX[43B]: 01020304050607010203040506070102030405060701020304050607010203040506070102030405060701
OUT_HEX[30B]: 012b0000001300130001020304050607ff030648020100020007000100ff
Verdict: (r) DONE with caveat. 43B-input golden filed; original
pack2 43B-body source remains parent-owed.

## Leg (s) — d8/d9 sb-boundary goldens — DONE (boundary VISIBLE)

Fresh analogs (Q7 walled): all-distinct 8-block x63 (forces min-d=8)
and 9-block x56 (forces min-d=9), n=504 both. Both COMP lit-RAW +
1 match, but STRUCTURE DIFFERS: d8 bo==fo=25 (empty region,
out=36B) vs d9 bo=26 fo=31 (5B region present, out=42B). The
d=8/d=9 sb boundary shows as +6B output / +5B fo-region.
Predictions: d8 = sb0/suf0/low7 (unique); d9 ambiguous
sb0/suf1/low0 vs sb1/suf0/low0 — symbolic decode parent-side
from the filed bytes.

d8: n=504 u=8 tag=01 COMP out=36 modes=0x0208 m=0101 tc=1 lc=6
litc=8 dc=1 bo=25 fo=25 body=15B rt-ok rerun-ident
sha256=c8f23ec5b45a29674f2175ddd62c159e797acede404a2e28bdd083b1c9f4f82c
IN_HEX[504B]: 0102030405060708 x63 (full: res_q15_s.json d8.in_hex)
OUT_HEX[36B]: 01f8010000190019000102030405060708ff04ffcf0100000708020100060008000100ff
d9: n=504 u=9 tag=01 COMP out=42 modes=0x0208 m=0101 tc=1 lc=6
litc=9 dc=1 bo=26 fo=31 ib=1 body=21B rt-ok rerun-ident
sha256=ce84bc6ac7587695b6fa9e8e6a30fead59e46ba40bdfc4aaa7e89b00abc44efc
IN_HEX[504B]: 010203040506070809 x56 (full: res_q15_s.json d9.in_hex)
OUT_HEX[42B]: 01f80100001a001f00010203040506070809ff05ffce01000008020100000808020100060009000100ff
Verdict: (s) DONE. d8/d9 goldens filed; boundary structurally
confirmed (empty vs +5B region).

## Leg (t) — 2nd T5-shape vectors — DONE (shape class CONFIRMED)

t5a = BLOCK51 pure (S5.5 T5 n=51 u=44 case: 01 01..07 07 08..2C).
Oracle stores: tag-00 RAW 57B = n+6 exact, payload byte-identical.
t5b = bytes 01..33 x10 (51-distinct block x10, n=510 u=51).
Oracle emits COMP 84B with counts IDENTICAL to h6 (modes 0x0208,
tc=1 lc=6 litc=51 dc=1, bo=68 fo=73, body 63B); body = 51
sequential lits + 12B tail `ff2fffaa0100001207010000` shared
verbatim with h6's tail (Q11 L164). Same T5-shape class, distinct
lit-run — the h-shape check pack7 asked for.

t5a: n=51 u=44 tag=00 RAW out=57 rt-ok rerun-ident
sha256=534a39706ee985bae5e68b8d7da2192a735c0d64c9331144e5c05450a32c4d7e
IN_HEX[51B]: 010102020303040405050606070708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c
OUT_HEX[57B]: 0033000000010102020303040405050606070708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff
t5b: n=510 u=51 tag=01 COMP out=84 modes=0x0208 m=0101 tc=1 lc=6
litc=51 dc=1 bo=68 fo=73 ib=1 body=63B rt-ok rerun-ident
sha256=33deeada8eaac3f426397a01d2d1a61153f673ecf07c4cd16793b9f9e4b55431
IN_HEX[510B]: 0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f30313233 x10 (full: res_q15_t.json t5b.in_hex)
OUT_HEX[84B]: 01fe010000440049000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f30313233ff2fffaa01000012070100000808020100060033000100ff
Verdict: (t) DONE. T5 pure-51 stores (RAW); 2nd 510B T5-shape is
h6-identical in counts/geometry.

## Final verdicts

- All 5 legs filed, 7/7 vectors rt-ok, 7/7 reruns byte-ident.
- Input+output hex TOGETHER for every vector (full bytes in
  res_q15_{p,q,r,s,t}.json; compacted by repetition-notation for
  d8/d9/t5b inputs above, full hex in JSON).
- Pack7 gaps closed: e5 layout pinned (C exact); h1-class input
  filed + recipe byte-reproduces golden; d8/d9 + T5-shape coverage
  goldens filed. Pack2 43B-body source still parent-owed (defined
  43B-input golden filed as unblock).

## Budget final
14 encodes / 30 (7 vecs x2). Headroom 16. No commits per brief.

## Erratum L106 (2026-09-17, parent/doc-lane N5)
t5b sha256 had typo `33deeada8eaaac3f...` (extra `a`). Corrected to
`33deeada8eaac3f426397a01d2d1a61153f673ecf07c4cd16793b9f9e4b55431`,
verified = sha256 of res_q15_t.json t5b.hex bytes (recomputed match) =
JSON sha256 field. Adopt-N5 CLOSED.

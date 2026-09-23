# Q16-ANSWERS — AFTERGREEN remainder half: gap-i sweep + 1B-WATCH + skew (F3/F4/tc14 gaps)

Rig: oq.py dlopen Apple libcompression, alg 0xE01 all, rt=verdict roundtrip.
Wall: sibling ONLY (Q15-REQUEST/ANSWERS/run_q15.py + VERDICT-R31-SUPPLEMENT
+ MAILBOX tail #97). No Q7/Q9/Q10/Q13/pack/SPEC reads. No commits.
KEY RULE: every leg files INPUT bytes alongside OUTPUT.
Status: FINAL — all 3 probe legs u/v/w done (FLUSH1 u, FLUSH2 v+w);
F3/F4 + tc14 recorded as gaps with reasons (0 encodes).

## Budget
Used: 22 encodes / 30 (11 vecs x2; determinism x1 + rerun-hash x1 each,
all reruns byte-ident). Headroom 8.

## Leg (u) — gap-i hypothesis = 43B-body linkage sweep — DONE (NOT FOUND in-wall)

Sweep C[:n], n=40..46 (u=7 all). g43 (n=43) reproduces the filed Q15
r43 golden EXACTLY (sha b8b3f3e11de0..., out=30, modes 0x0248,
bo==fo=19, body=9B) — independent re-proof of leg (r). All six
neighbors are out=31, modes 0x0208, bo==fo=20, body=10B, differing
in exactly one body byte that tracks n (ff03 <n-40>: 00/01/02 /
04/05/06 for g40/41/42/44/45/46).
No vector yields outlen or body 43B (max out=31, max body=10).
Verdict: (u) DONE. 43B-linkage NOT present in-wall n=40..46; the
pack2 43B-body cite stays parent-owed; sweep bounds the in-wall
search. g43/r43 re-proof is a bonus rig-stability pin.

g40: n=40 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=5833171081599eb4ee94b37e4d1ccc8272a265e49fa16afcc193ff8a8928e80c
IN_HEX[40B]: 01020304050607010203040506070102030405060701020304050607010203040506070102030405
OUT_HEX[31B]: 01280000001400140001020304050607ff03000608020100020007000100ff
g41: n=41 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=3309d84bab689b567505b9ea06b87946c5444ad0b947b34b05ea3c3172604983
IN_HEX[41B]: 0102030405060701020304050607010203040506070102030405060701020304050607010203040506
OUT_HEX[31B]: 01290000001400140001020304050607ff03010608020100020007000100ff
g42: n=42 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=4966954cccd2bda6ee9a0d8ef90c09df8f8a8054c7ceba6be343c8b3656178c0
IN_HEX[42B]: 010203040506070102030405060701020304050607010203040506070102030405060701020304050607
OUT_HEX[31B]: 012a0000001400140001020304050607ff03020608020100020007000100ff
g43: n=43 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=2
litc=7 dc=1 bo=19 fo=19 body=9B rt-ok rerun-ident
sha256=b8b3f3e11de0ea995be7390af44b02215369a0a42b00c3e1ea84318dabb29bad
(= Q15 r43 sha EXACT — re-proof)
IN_HEX[43B]: 01020304050607010203040506070102030405060701020304050607010203040506070102030405060701
OUT_HEX[30B]: 012b0000001300130001020304050607ff030648020100020007000100ff
g44: n=44 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=485e8b2747cc8671502cafa872a2dce04bbbe70f5893bc1e7d36123dc50d75fe
IN_HEX[44B]: 0102030405060701020304050607010203040506070102030405060701020304050607010203040506070102
OUT_HEX[31B]: 012c0000001400140001020304050607ff03040608020100020007000100ff
g45: n=45 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=62aa5d2a6897fbe818bdf8e976084830bab004f4545c14fec61de54b46e56581
IN_HEX[45B]: 010203040506070102030405060701020304050607010203040506070102030405060701020304050607010203
OUT_HEX[31B]: 012d0000001400140001020304050607ff03050608020100020007000100ff
g46: n=46 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=b173b2c579c4bab7f73efde8905f99bb0cdc3331d014ace0ec48f148b8ddb1fa
IN_HEX[46B]: 01020304050607010203040506070102030405060701020304050607010203040506070102030405060701020304
OUT_HEX[31B]: 012e0000001400140001020304050607ff03060608020100020007000100ff

## Leg (v) — skew-candidate goldens — DONE (both COMP, paths DIFFER)

Same scale as e5/h1 (n=510, u=44), only distribution skewed.
sk1 (extreme: 01 x467 + 02..2C x1): COMP 72B, modes 0x0000
m=0000, tc=2 lc=6 litc=44 dc=0, bo==fo=61 (empty region),
body=51B (44 sequential lits + 7B tail). No matches at all.
sk2 (moderate: 01 x200 + 02..0A x8 + 0B..2C x7): COMP 101B,
modes 0x0010 m=0200, tc=44 lc=2 litc=50 dc=0, bo=61 fo=90
(29B region), body=80B. litc=50 > u=44 (repeat lits), tc=44.
Neither takes the h1 lit-HUF path (h1: 402B, m=2100) nor the e5
2-match path (dc=2); skew produces its own small-COMP shapes.

sk1: n=510 u=44 tag=01 COMP out=72 modes=0x0000 m=0000 tc=2 lc=6
litc=44 dc=0 bo=61 fo=61 body=51B rt-ok rerun-ident
sha256=a2baf9e69420d7a798ff247cd42b6a40a5d99aa09ab6aa0c457a90dfe3c0555d
IN_HEX[510B]: 01 x467 ++ 02..2C x1 (full: res_q16_v.json sk1.in_hex)
OUT_HEX[72B]: 01fe0100003d003d000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c07c0ffc9010000280000020006002c000000ff
sk2: n=510 u=44 tag=01 COMP out=101 modes=0x0010 m=0200 tc=44 lc=2
litc=50 dc=0 bo=61 fo=90 body=80B rt-ok rerun-ident
sha256=99dc7dda83d6896c8e1f90937f12719304c728d94c09a76cc8727764d68833dd
IN_HEX[510B]: 01 x200 ++ 02..0A x8 ++ 0B..2C x7 (full: res_q16_v.json sk2.in_hex)
OUT_HEX[101B]: 01fe0100003d005a000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2c2c2c2c2c2cbe04d904000002020002680128000800080e26002e00080011002a2222022010002c00020032000000ff
Verdict: (v) DONE. Skew goldens filed; extreme-skew takes
empty-region lit-RAW-44 (dc=0), moderate-skew takes a 29B-region
litc-50 shape — both distinct from e5 and h1 classes.

## Leg (w) — 1B-WATCH analog — DONE (LINEAR +1B response)

w0 = C exactly: reproduces the filed Q15 e5 golden BYTE-EXACT
(sha 7294a0f509c2..., e5match=True; out=80, modes 0x0008,
m=0100, tc=2 lc=8 litc=44 dc=2, bo=64 fo=69, body=59B) —
rig-stability proof.
w1 = C with byte[0] 01->02: COMP 81B (+1B), same modes/m/tc/lc
(0x0008/0100/2/8), litc=45 (+1: leading 02 duplicated in lit
run `02 02 03..`), dc=2, bo=65 fo=70 (+1 each), body=60B (+1);
tail payload otherwise identical (`ff6b0100000613060200000808...
002d000200ff` vs `...002c000200ff` — counts byte tracks litc).
Verdict: (w) DONE. 1B input flip yields a minimal linear +1B/+1lit
response with structure preserved — watch baseline filed.

w0: n=510 u=44 tag=01 COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 body=59B rt-ok rerun-ident e5match=True
sha256=7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d
IN_HEX[510B]: = C (full: Q15 leg-p IN_HEX + res_q16_w.json w0.in_hex)
OUT_HEX[80B]: 01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff
w1: n=510 u=44 tag=01 COMP out=81 modes=0x0008 m=0100 tc=2 lc=8
litc=45 dc=2 bo=65 fo=70 body=60B rt-ok rerun-ident
sha256=e0cebbe8ea4bc4e9db23b011b015ffae6c0a10d01418207c1e1ea7f37e5970e5
IN_HEX[510B]: 02 ++ C[1:] (full: res_q16_w.json w1.in_hex)
OUT_HEX[81B]: 01fe01000041004600020203040506070108090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff042422ff6b010000061306020000080800020008002d000200ff

## Gaps (0 encodes; recorded with reasons)

- F3/F4: the ONLY in-wall F3/F4 are R60-F3 (#93-body-scope) +
  R60-F4 (T5/XWALL-scope) audit INFO items (mailbox #97 audit
  rows; supplement §5: DISPOSED, checks ride A61/next-verdict).
  They are file-read scope items, NOT oracle-probeable — no
  oracle vector can satisfy them. 0 encodes burned. If parent
  meant queryprobe-internal F3/F4, definitions are owed (no such
  items exist in-wall).
- tc14: no in-wall definition (no SPECFINAL/Q13/pack read
  allowed; no tc=14 in any Q15/Q16 parse — max tc seen is 44
  on sk2, Q15 max was 2). 0 encodes. Parent-owed definition.
- gap-i proper: GAPLOG-pack7 walled, so gap-i was probed only
  under the labeled 43B-linkage hypothesis (leg u). If gap-i is
  a different gap, its definition is owed.

## Final verdicts

- 3/3 probe legs filed, 11/11 vectors rt-ok, 11/11 reruns byte-ident.
- 2 bonus re-proofs: g43 == Q15 r43 golden exact; w0 == Q15 e5
  golden exact (rig stability across rounds).
- Input+output hex TOGETHER for every vector (full bytes in
  res_q16_{u,v,w}.json; compacted by repetition-notation for
  sk1/sk2/w0/w1 inputs above, full hex in JSON).
- ib column: not derived in-lane (derivation rule out-of-wall);
  fo-bo region sizes filed instead (u: 0 all; sk1: 0; sk2: 29;
  w0/w1: 5). Parent-side decode from filed bytes.

## Budget final
22 encodes / 30 (11 vecs x2). Headroom 8. No commits per brief.
Logs: run_q16_u.log + run_q16_v.log + run_q16_w.log (this dir).

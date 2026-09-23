# COMPRAW9 PREDICTED — disk-first (before harness build, before any encode)
Style: terse fragments.
Seed: 400 FRESH single (isolate P/S/TOTAL/level; no sea-rep dimension).
Input recipe: sea=random.Random(400).getrandbits(8)×TOTAL; island 0x41 overwrite [P:P+S). TOTAL 8192 default.
Algos: (a)(b)(d)=E05 only; (c)=E00/E09. NULL scratch. dlopen /usr/lib/libcompression.dylib. No takes/flips assumed.
Formula (null, from COMPRAW8 ONLY): T2(S)=8232-S (TOTAL8192). Gate: T2>8193→RAW8198 else COMP T2.
TOTAL-general (null): T2=TOTAL+40-S; thresh=TOTAL+1; RAW=TOTAL+6; T2>thresh→RAW else COMP.
Framing pred: RAW=tag00 dec=TOTAL n=TOTAL+6 endFF; COMP=single tag01+END n=T2.

## (a) pos sweep 30 cells (P×S, E05, TOTAL8192)
S36 T2 8196→RAW8198. S38 T2 8194→RAW8198. S39 T2 8193→COMP8193 (boundary keep). S41 T2 8191→COMP8191. S47 T2 8185→COMP8185. Same all P in {0,500,1000,3000,4000,6000}.
Null: POS-INDEPENDENT. Alt: P0 first-byte/backext shift ±few; P6000 tail-short shift.

## (b) size extremes 5 cells (P2000 E05 TOTAL8192)
S10 T2 8222→RAW8198. S20 T2 8212→RAW8198. S80 T2 8152→COMP8152. S100 T2 8132→COMP8132. S200 T2 8032→COMP8032.
Null: formula linear holds to S200. Alt: long-island match chunking breaks slope.

## (c) level 4 cells (P2000 S38/S41)
Null SAME-GATE both levels: S38→RAW8198; S41→COMP8191.
Alt SPEC-INFORMED (S5.7 L0 literals-only, from allowed PartA): E00 no matches→RAW8198 both (S41 flips vs null); E09==E05 (null holds).
Score null primary, alt secondary.

## (d) TOTAL-general 2 cells (P2000 S40 E05)
T4096: T2 4096 thresh 4097 RAW4102→COMP4096. T16384: T2 16384 thresh 16385 RAW16390→COMP16384.
Null: T2=TOTAL+40-S, gate=TOTAL+1. Alt: fixed 8193 thresh (then T4096→RAW, T16384→COMP).

## Verdict rules (pre-committed)
GATE-UNIVERSAL iff (a)30/30 verdicts + (b)5/5 + (d)2/2 (E05) AND sizes within ±0 (sea-micro ±5 autopsied, verdicts unaffected) AND (c) E09 2/2; E00 judged vs alt separately.
POS-DEPENDENT iff systematic P-linked verdict/size deviation beyond sea-micro.
SIZE-LIMITED iff extremes break slope/gate.
LEVEL-SPLIT iff E00≠E05 per alt (expected, not gate threat); E09≠E05 is gate threat.

41 rows in PREDICTED.csv. Mtime must precede harness+logs (stat-proven).

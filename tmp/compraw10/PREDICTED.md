# COMPRAW10 PREDICTED — disk-first, before harness build/run
Time: 2026-09-16T23:07:16Z (mkdir). Predictions frozen here.
Style: terse fragments.

## Input contract (from COMPRAW9.md ONLY)
TOTAL 8192. Sea random.Random(400).getrandbits(8) FRESH per cell. Island 0x41 overwrite [P:P+S).
E05 primary, E00/E09 level cells. TARGET_DYLIB /usr/lib/libcompression.dylib dlopen encode-only NULL scratch.
C(P)=n+S where n=COMP size TOTAL8192 E05. Slope -1 S-indep.

## COMPRAW9 C(P) taken
P0 8221 (ln6,prefix1). P500 8226 (ln11,pre1). P1000 8228 (ln11,pre3).
P2000 8232 (ln11,pre7). P3000 8237 (ln11,pre12). P4000 8237 (ln11,pre12).
P6000 8234 (ln11,pre9). C=8214+prefix+ln. So C=8225+prefix for P>=500.
Prefix(P): 1,1,3,7,12,12,9. Non-monotonic 12->9.

## Form fit — reject 3, keep piecewise
Linear: fit endpoints 0->6000 slope 0.00133. Pred P3000 5 vs meas 12. Miss +7. REJECT.
Sqrt: monotonic rising. Cannot explain 12->9 drop. REJECT.
Saturating: monotonic to ~12. Fits 0..4000. Fails P6000 9 vs 12 (-3). Unless noise. REJECT as exact (keep as null-alt).
Piecewise-linear: KEEP. Segments:
 segA P 0..500: prefix 1 flat.
 segB P 500..3000: prefix 1+(P-500)*11/2500. Slope 0.0044.
 segC P 3000..4000: prefix 12 flat.
 segD P 4000..6000: prefix 12-(P-4000)*3/2000. Slope -0.0015.
 segE P >6000: extrapolate segD slope -0.0015. prefix 9-(P-6000)*3/2000.
Formula: C(P)=8225+prefix(P) for P>=10 (ln11). P0 special ln6.
Rationale: captures rise+plateau+fall. Sea-micro noise acknowledged ±2 but trend kept.

## Predicted C at 6 new P (point + range)
P250 segA: prefix 1. C 8226. Range 8226-8227.
P750 segB: 1+250*0.0044=2.1 -> prefix 2. C 8227. Range 8227-8228.
P1500 segB: 1+1000*0.0044=5.4 -> prefix 5. C 8230. Range 8229-8231.
P2500 segB: 1+2000*0.0044=9.8 -> prefix 10. C 8235. Range 8234-8236.
P5000 segD: 12-1000*0.0015=10.5 -> prefix 10. C 8235. Range 8235-8236.
P7000 segE: 9-1000*0.0015=7.5 -> prefix 8. C 8233. Range 8232-8234.
ln11 all six (P>>10). No v0-absent case.

## Predicted n (choose S to guarantee COMP)
Primary S80: n=C-80. P250 8146. P750 8147. P1500 8150. P2500 8155. P5000 8155. P7000 8153.
Secondary S47: n=C-47. P250 8179. P750 8180. P1500 8183. P2500 8188. P5000 8188. P7000 8186.
All <=8193 -> COMP. Verdict COMP all 12.
Gate: T2=C(P)-S. COMP iff T2<=8193 else RAW8198. TOTAL8192 only.

## LEVEL-SPLIT predictions
Which differs: E00 differs (literals-only S5.7, no island match). E09 same as E05.
E05 form: T2=C(P)-S, thresh TOTAL+1=8193, RAW TOTAL+6=8198.
E09 form: SAME as E05. Same C(P), same gate, same bytes-shape.
E00 form: NO-MATCH. Always RAW8198 for S38/S41 P2000 TOTAL8192. Attempt>thresh.
Cells (re-run COMPRAW9 c01-c04):
 c01r P2000S38E00 -> RAW8198. (null+alt agree)
 c02r P2000S41E00 -> RAW8198. (E00 no-match; E05 would COMP8191)
 c03r P2000S38E09 -> RAW8198. (same gate as E05; T2 8194>8193)
 c04r P2000S41E09 -> COMP8191. (==E05; C8232-41; t2ln11lit8158)
Extra: c01r bytes == c03r bytes (RAW deterministic). c04r bytes == E05 P2000S41 bytes-shape (if run).
E00 larger-S OPEN: predict RAW still at S80 (no Huffman gain enough). Not tested this probe (keep 4 cells).

## Scoring
C-HIT exact. C-CLOSE |meas-pred|<=1. Else MISS with delta.
V-HIT verdict COMP/RAW correct. S-HIT n exact.
Framing must 100%: walk-exact, END FF, dec==TOTAL.
Det 3x stable on 2 cells.

## Falsifiers
If new C flat 8232±1 all P -> prefix noise, piecewise REJECT, saturating/noise wins.
If P7000 >=8236 -> fall REJECT, saturating wins.
If E09 != E05 bytes/size -> level-same REJECT.
If E00 COMP at S41 -> no-match REJECT.

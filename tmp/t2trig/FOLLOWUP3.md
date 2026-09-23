# FOLLOWUP3 — exact split + 9-byte hypothesis. committed before J/K runs.
brackets: first-3 in [31495,31550] (F11 31494->2, H01 31550->3). first-4 in [79890,79950] (G11 79889->3, I01 79950->4).
hypothesis H9: trailing block needs >=9 bytes (parser lookahead, S3.9.c). else absorbed.
pred: first-3 n=31498 (31489+9). first-4 n=79893 (79884+9).
style: terse fragments.

## J. 31495-31510 step1 (16). BASE L5.
- J01 31495 -> 2 (trail 6 <9). J02 31496 -> 2 (7). J03 31497 -> 2 (8).
- J04 31498 -> 3 (trail 9). first-3. enc jump >=20 vs J03.
- J05-J16 31499-31510 -> 3. b2 raw = n-31489 (10..21). B0/B1 stable (9455/22034, middle-block footers len=0/modes2202 for B1? note: B1 middle vs last footer differs — for J04+ (3 blocks), B1 middle (len=0); for J01-J03 (2 blocks), B1 last (len=1). record.)
- falsifier: transition not at 31498 (record true n, revise H9).

## K. 79890-79905 step1 (16). BASE L5.
- K01 79890 -> 3 (trail 6). K02 79891 -> 3 (7). K03 79892 -> 3 (8).
- K04 79893 -> 4 (trail 9). first-4. enc jump >=20.
- K05-K16 79894-79905 -> 4. b3 raw = n-79884.
- falsifier: same.

## L. leading-bytes proof (no new probes, analysis only).
- D01 leading = B0_blen+B1_blen = 4513+10294 = 14807. cmp -n 14807 d01 d03, d01 d04. pred: identical.
- D01 vs A06: HEAD + blocks + enc len identical (rebuild reproducibility). A06 enc not dumped (v1), so full cmp impossible; record limitation.

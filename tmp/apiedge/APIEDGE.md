# APIEDGE — 0xE05 buffer-API edge matrix [MEASURED]

Host: macOS 27.0 26A428 arm64, Xcode 27 SDK, clang 21.0.0. [MEASURED]
Method: 1 process = 1 API call. Python driver `run_matrix.py`, timeout 10s/case, 0 hangs. [MEASURED]
Harness: `apiedge_one.c` (30 cases) + `apiedge_extra.c` (6 probes) + `bothnull.c` (6). Built `-O2 -lcompression`. [MEASURED]
Inputs: A=`'A'*4096`, B=text-repeat 4096, R=deterministic PRNG 4096 (seed 0x1234). BlobA=enc(A). [MEASURED]
Total: 214 matrix cases + ~60 supplementary. 7 crashes (all SIGSEGV on NULL+len>0). 0 timeouts. [MEASURED]

SDK contract: clang `-Wnonnull` fires on NULL dst/src → header marks both `_Nonnull`. NULL+len>0 = contract violation, crash allowed. [APPLE-DOC]

## 0. Scratch sizes [MEASURED]

enc: e00=323468, e01=1372044, e05=1388428, e09=8728460.
dec: e00=65536, e01=65536, e05=65536, e09=65536.
e05 enc 1388428 + dec 65536 match 03-appendix predictions exactly.

## 1. Baselines, e05, NULL scratch, dst 66560 [MEASURED]

27 = enc(A 4096). hash 1bdb8dfac8302feb. hex `01 00 10 00 00 10 00 10 00 41 07 ff f6 0f 00 00 09 00 01 00 05 00 01 00 00 00 ff`.
79 = enc(B 4096). hash 5af94b0f81cbb216.
4102 = enc(R 4096). hash 5c3d0112d25b472c. hex starts `00 00 10 00 00 ...` (raw block + END, +6 overhead).
4096 = dec(BlobA 27 → 64K). hash 914b441997857325. TAILDIRTY=0.
4096 = dec(BlobB 79 → 64K). hash d83c1d995a893df0. TAILDIRTY=0.

## 2. Encode NULL matrix, e05 [MEASURED]

| dst | dstsize | src | srcsize | RET | crash | note |
|---|---|---|---|---|---|---|
| NULL | 65536 | valid | 4096 | — | SIGSEGV | |
| NULL | 65536 | valid | 0 | — | SIGSEGV | touches dst even for empty input |
| NULL | 0 | valid | 4096 | 0 | no | |
| NULL | 0 | valid | 0 | 0 | no | |
| valid | 65536 | NULL | 4096 | — | SIGSEGV | |
| valid | 65536 | NULL | 0 | 1 | no | byte `ff`, src NULL ok iff len 0 |
| valid | 0 | NULL | 4096 | — | SIGSEGV | reads src before dstsize check |
| valid | 0 | NULL | 0 | 0 | no | |
| NULL | 0 | NULL | 0 | 0 | no | both-NULL zero safe |
| NULL | 65536 | NULL | 4096 | — | SIGSEGV | |
| NULL | 65536 | NULL | 0 | — | SIGSEGV | dst NULL+big always crashes on enc |

Rule enc: NULL safe iff corresponding size==0, EXCEPT dst NULL+size>0 crashes even when srcsize==0.

## 3. Decode NULL matrix, e05, BlobA blen=27 [MEASURED]

| dst | dstsize | src | srcsize | RET | crash | note |
|---|---|---|---|---|---|---|
| NULL | 65536 | valid | 27 | — | SIGSEGV | |
| NULL | 0 | valid | 27 | 0 | no | |
| valid | 65536 | NULL | 27 | — | SIGSEGV | |
| valid | 65536 | NULL | 0 | 0 | no | DIRTY=0, src NULL ok iff len 0 |
| valid | 0 | NULL | 27 | 0 | no | checks dstsize first (≠ enc) |
| valid | 0 | NULL | 0 | 0 | no | |
| NULL | 0 | NULL | 0 | 0 | no | |
| NULL | 65536 | NULL | 27 | — | SIGSEGV | |
| NULL | 65536 | NULL | 0 | 0 | no | ≠ enc: dec srcsize 0 short-circuits before dst touch |

Asymmetry [MEASURED]: enc src-NULL+len>0+dst0 → CRASH. dec src-NULL+len>0+dst0 → 0 clean.
Asymmetry [MEASURED]: enc dst-NULL+big+srclen0 → CRASH. dec dst-NULL+big+srclen0 → 0 clean.

## 4. src_size 0, all 4 selectors [MEASURED]

Enc, dst 65536: 8/8 RET=1, byte `ff`, hash af64724c8602eb6e, TAILDIRTY=0.
e00 null/valid, e01 null/valid, e05 null/valid, e09 null/valid — all identical 1 byte `ff`.
Enc, dst 0: 8/8 RET=0 clean (all algs × null/valid).
Dec, srcsize 0: 16/16 RET=0 clean, DIRTY=0 (4 algs × null/valid × dst 65536/0).

Verdict: enc empty → 1-byte END `ff` iff dst≥1, else 0. Selector-independent. src NULL/valid irrelevant.
Verdict: dec empty → always 0. Selector-independent.

## 5. dst_size 0 [MEASURED]

Enc valid/null × srclen 4096/0, dstsize 0: 4/4 RET=0 clean.
Dec valid/null dst, BlobA, dstsize 0: 2/2 RET=0 clean.
Dec garbage blen 323/24/185/188/425, dstsize 0: 5/5 RET=0 clean.

## 6. Scratch NULL vs explicit, byte-compare via cmp [MEASURED]

3/3 enc IDENTICAL: A 27 B, B 79 B, R 4102 B (explicit scsz 1388428, prefilled 0xCC).
1/1 dec IDENTICAL: BlobA → 4096 B (explicit scsz 65536).
Hashes match: enc A 1bdb8dfac8302feb, B 5af94b0f81cbb216, R 5c3d0112d25b472c; dec 914b441997857325.

Verdict: scratch content/size (NULL vs correctly-sized explicit) does not affect output bytes.

## 7. Exact ladders [MEASURED]

Enc A (exact 27): 0→0 clean untouched; 1→0 untouched; 13→0 DIRTY; 26→0 DIRTY prefix; 27→27; 28→27; 91→27; 65536→27.
Enc B (exact 79): 78→0 DIRTY; 79→79; 80→79.
Enc R (exact 4102): 0→0 untouched; 5→0 untouched; 6→0 untouched; 4101→0 DIRTY; 4102→4102; 4103→4102.
Enc returns content length, never capacity. exact-1 → 0. exact+1 → exact.

Dec A (truth 4096, blen 27): 0→0; 1→1; 2048→2048; 4095→4095; 4096→4096; 4097→4096 TAILDIRTY=0; 8192→4096 TAILDIRTY=0; 65536→4096 TAILDIRTY=0.
All undersized (1,2048,4095) IS_PREFIX=1 of full 4096 (verified byte-compare). [MEASURED]
Oversized tail untouched (3/3 TAILDIRTY=0). Enc oversized tail untouched (4/4: 28,43,91,65536 TAILDIRTY=0). [MEASURED]

Verdict enc: too-small → 0. No partial success signal.
Verdict dec: too-small → capacity with correct prefix, NO error signal. Oversized → truth, tail preserved.

## 8. Overlap [MEASURED]

Enc A 4096, buf 135168: same→27; dst+1024→27; dst+1→27; src+1024→27. 4/4 clean, hash 1bdb8dfac8302feb.
3/3 file cmp IDENTICAL vs baseline (same, +1024, +1). In-place encode byte-identical.
Dec BlobA, buf 131099: same→0 clean; dst+1→0 clean. 2/2 no crash, always fail.

Verdict: enc tolerates arbitrary overlap incl. in-place, output identical. Dec overlap fails closed (0), crash-free.

## 9. Unaligned [MEASURED]

Enc A: src1 (mod1/0)→27; dst1 (0/1)→27; both1 (1/1)→27; src3dst7 (3/7)→27. 4/4 cmp IDENTICAL, hash 1bdb8dfac8302feb.
Dec BlobA: src1 (1/0)→4096; dst1 (0/1)→4096; both1 (1/1)→4096. 3/3 cmp IDENTICAL, hash 914b441997857325.

Verdict: no alignment requirement. Odd addresses byte-identical.

## 10. Encode too-small residue staging (A, exact 27) [MEASURED]

0–8 → 0, NDIRTY=0 (untouched; header 9 B doesn't fit).
9 → 0, 9 B `00 00 10 00 00 10 00 10 00` (gold header with tag 00).
11 → 0, 11 B (header + `41 07`).
12–15 → 0, 11 B + AA tail (stage needs 5, total 16 > dst).
16–25 → 0, 16 B `00 ... 41 07 ff f6 0f 00 00` + AA tail (byte region done, footer 10 B doesn't fit).
26 → 0, 26 B true prefix (tag now 01, footer done, END missing).
≥27 → 27 success, tail AA preserved.

Stages: 9 (header) → +2 (lit+tok) → +5 (lenbytes) → +10 (footer) → +1 (END). Each stage all-or-nothing. [INFERRED chain: NDIRTY steps 0/9/11/16/26/27 + residue hex + byte-region split 1+1+5 from allowed 02 S3.13]
Tag 00 for dst 9–25 = unpatched default; 01 appears only once footer fits (26). [INFERRED chain: tag byte vs dstsize + prefix match]
R (raw, exact 4102): 5,6 → untouched (no raw-header staging; full-size check first). 4101 → DIRTY. [MEASURED]

Verdict: enc too-small → 0 BUT dst may hold staged prefix (up to dstsize bytes, tag possibly 00). Ignore dst on 0.

## 11. Decode garbage [MEASURED]

100/100 RET=0, 0 crashes, 0 timeouts, dstcap 65536. blen 1–512 (90) + 0,1,2,5,9,10,64,1024,4096,65536 (10).
7/100 DIRTY=1 at off 0 (idx 0,7,21,35,42,56,84). 93/100 DIRTY=0.
13/13 raw-tagged (blob[0]=0x00): msb(ds)==0 (7) ⇔ DIRTY=1; msb==1 (6) ⇔ DIRTY=0. Perfect split.
ds values: dirty e.g. 5158b885,13bf07bb,5c387465,20a298e4,528b7bfe,0923d720,0ce98af5; clean e.g. f1d5e4fb,fdcc2207,be87e8e8,b5859882,e63870c6,fa9aea7c.
Small-dst same blobs: dst0→0 (7/7); dst1→1 on dirty-class (5/5), →0 on clean-class (2/2); dst16→16 dirty-class, →0 clean-class; dst64: idx0,21,35,42→64, idx7→0 DIRTY, idx14,28→0 clean.
Guard before copy iff ds>0x7fffffff (bit31). Else copy-then-fail on truncation. [INFERRED chain: 13/13 msb⇔dirty + need≫remaining all 13 + tiny-dst capacity returns]

Verdict: garbage + large dst → 0 crash-free. BUT dst may be clobbered (raw-tagged, msb 0). AND garbage + tiny dst → capacity with garbage prefix (false success). Never trust (ret==capacity) on untrusted input; never trust dst on 0.

## 12. Selector [MEASURED]

Dec BlobA → 65536: e00=4096, e01=4096, e05=4096, e09=4096, hash all 914b441997857325. Selector ignored.
Enc B 8192: e00=4680, e01=78, e05=79, e09=79. B 65536: 37138/78/79/79. B 262144: 148186/78/79/79.
Enc R 8192/65536: all equal (8198 / 65542). Enc A 8192: all 27 (e00 hash differs, size same).
Anomaly: e01 beats e05/e09 by 1 B on repeating-sentence pattern at 3 sizes. e05==e09 bytes identical (hash match). Monotonic e00<e01<e05<e09 does NOT hold for this pattern.

## 13. Both-NULL [MEASURED]

enc NULL,0,NULL,0 → 0 clean. enc NULL,64K,NULL,4K → SIGSEGV. enc NULL,64K,NULL,0 → SIGSEGV.
dec NULL,0,NULL,0 → 0 clean. dec NULL,64K,NULL,27 → SIGSEGV. dec NULL,64K,NULL,0 → 0 clean.

## Verdicts (task questions)

- dst NULL: crash iff dstsize>0 (enc always; dec except srclen 0). 0-size safe. [MEASURED]
- src NULL: crash iff srclen>0, except enc crashes even with dst0 while dec dst0 short-circuits to 0. len-0 safe. [MEASURED]
- scratch NULL vs explicit: byte-identical 4/4. [MEASURED]
- dst_size 0: always 0 clean (11/11). [MEASURED]
- src_size 0: enc 1 byte `ff` iff dst≥1 else 0, all 4 selectors identical. dec always 0, all 4 identical. [MEASURED]
- exact/exact-1/exact+1: enc 27/0/27 (A), 79/0/79 (B), 4102/0/4102 (R). dec 4096/4095/4096. [MEASURED]
- src==dst: enc identical + in-place safe. dec 0 fail-closed. [MEASURED]
- unaligned: 7/7 identical, no requirement. [MEASURED]
- enc too-small: 0, staged partial possible (see §10). [MEASURED]
- dec garbage: 100/100 0 crash-free large dst; 7 dirty; tiny dst false-success on raw-class. [MEASURED]

## Unresolved

- 1 B e01<e05 cause (parser Heuristic? block split?). 3 sizes, 1 pattern only. Other corpora not swept.
- Enc R-4101 residue prefix bytes not dumped (only DIRTY=1). Assumed true prefix, not verified.
- Overlap dec with dst far before src (non-overlapping but same allocation) not tested; only same/+1.
- Garbage beyond 100 + tiny-dst threshold per-blob (between 16–64K) not bisected.
- Scratch undersized/oversized explicit (wrong size) not tested — only NULL vs correct size.
- Signals beyond SIGSEGV (SIGBUS on unaligned? none seen) — arm64 only, no x86.
- Multi-block / large (>64K) edge ladders not run; single-block A/B/R only.
- Thread-safety / reentrancy not probed.

## Repro

`cc -O2 -o apiedge_one apiedge_one.c -lcompression && python3 run_matrix.py`
`cc -O2 -o apiedge_extra apiedge_extra.c -lcompression` for §10–11 small-dst.
`results.csv` 214 rows + `out/*.bin` goldens. Each row = 1 process, rc -11 = SIGSEGV.

# T2TRIG predictions deck — committed BEFORE probes run
mtime-target: before any encode/decode measurement
role: t2trig (T2-entry trigger)
wall: clean-room. sources: KICKOFF, docs/03 full, docs/02 lines 1-1001, docs/10 offset133/166. no other reads. no search on LZMESH docs.
style: terse fragments.

## 0. operational defs
- T2 = second-split trigger under test. sibling covers T1. no T1 cells here (no n<20k, no stored/compressed threshold, no single-block internals).
- H0 (task hint): b1 stops at absolute raw 49161. first-T2 n = 49162 (smallest n yielding b0+b1 complete + trailing block).
- b-chain derivation: B0=0x4000=16384, B1=0x8000=32768 (S5.4.a doubling). sum=0xC000=49152. +COMP_HEADER 9 (S1.6) = 49161 = 0xC009. exact hit. candidate n-range = 49161+-100 fine, 30k-85k coarse.
- H_S5 (alt, from S5.4.e): b0~9503 b1~22028 b2~48503 cum 9503/31531/80034. then no transition at 49161-49162 (both 3 blocks). fine cells all 3 blocks. falsifies H0.
- discriminator per split: block walk per S2.8 (tag 00 raw 5+u32; 01 compressed u16@7+10; FF end). footer per S2.5 (flags/modes/counts). T2-label if token_count==0x4000 or length_count==0x4000 (S5.4.c caps) or scratch formula (S5.4.d) near limit; else T1-label (budget). record both.
- MOK = dec_len==n AND memcmp==0. every accepted cell must MOK. rejected levels (enc==0): record REJ, skip decode, not failure.
- BASE pattern: xorshift32(seed 0x12345678) mod 8 -> bytes 'A'+r ('A'..'H'). alph 8. deterministic. level default 5 (selector 0xE05).
- selector = 0xE00+level. accepted per S5.7.a: 0,1,5,9 only.
- prefix-causality (S2.9.b): leading blocks stable when prefix shared. pos sweeps test this.

## 1. cell list (53 cells)
cols: id | n | content | level | pred_nblocks | pred_b1end | pred_enc | pred_mok | notes
enc preds: ranges, not exact. jump signal: new block => enc delta >=30B vs baseline step <5B.

### A. boundary fuzz (26). content=BASE level=5 unless noted.
- A01 | 30000 | BASE | 5 | 2 (H0) / 2 (H_S5) | b0~9500, b1 partial | 10500-16500 | MOK | coarse. both hyps agree 2 blocks (H0: b1 partial; H_S5: b1 partial, cum31531>30000).
- A02 | 35000 | BASE | 5 | 2 (H0) / 3 (H_S5) | H0: b1 partial; H_S5: b2 partial | 12250-19250 | MOK | diverges. H0 says still 2 (b1 ends 49161). H_S5 says 3 (cum31531<35000).
- A03 | 40000 | BASE | 5 | 2 (H0) / 3 (H_S5) | same | 14000-22000 | MOK |
- A04 | 45000 | BASE | 5 | 2 (H0) / 3 (H_S5) | same | 15750-24750 | MOK |
- A05 | 48000 | BASE | 5 | 2 (H0) / 3 (H_S5) | same | 16800-26400 | MOK |
- A06 | 49161 | BASE | 5 | 2 (both: H0 b1 just complete; H_S5 3? see note) | H0: b1end=49161 exact | 17200-27000 | MOK | critical. H0: 2 full blocks, no trailing. H_S5: 3 blocks (b2 partial). pred primary H0: nblocks=2.
- A07 | 52000 | BASE | 5 | 3 (H0) / 3 (H_S5) | H0: b1end=49161 stable, b2 partial | 18200-28600 | MOK | H0: first 3-block above boundary.
- A08 | 62000 | BASE | 5 | 3 / 3 | b1end stable | 21700-34100 | MOK |
- A09 | 75000 | BASE | 5 | 3 / 3 | b1end stable | 26250-41250 | MOK |
- A10 | 85000 | BASE | 5 | 3 (H0) / 4 (H_S5) | H0: b2 partial (b2 raw~50k, cum~99k); H_S5: b3 partial (cum80034<85000) | 29750-46750 | MOK | upper diverge.
- A11 | 49155 | BASE | 5 | 2 | b1 partial, end=n | 17198-26997 | MOK | fine step1 start.
- A12 | 49156 | BASE | 5 | 2 | b1 partial | 17198-26998 | MOK |
- A13 | 49157 | BASE | 5 | 2 | b1 partial | 17199-26998 | MOK |
- A14 | 49158 | BASE | 5 | 2 | b1 partial | 17200-26999 | MOK |
- A15 | 49159 | BASE | 5 | 2 | b1 partial | 17200-27000 | MOK |
- A16 | 49160 | BASE | 5 | 2 | b1 partial | 17201-27000 | MOK |
- A17 | 49161 | BASE | 5 | 2 | b1end=49161 exact (dup of A06? no: A06 coarse, this fine re-run; expect identical bytes) | ==A06 exact | MOK | byte-identical to A06 (determinism check).
- A18 | 49162 | BASE | 5 | 3 | b1end=49161 stable, b2 raw=1 | enc(A18)-enc(A17) >=30 (new block overhead) | MOK | first-T2 n pred. critical step.
- A19 | 49163 | BASE | 5 | 3 | b1end stable, b2 raw=2 | delta vs A18 <10 | MOK |
- A20 | 49164 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A21 | 49165 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A22 | 49166 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A23 | 49167 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A24 | 49168 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A25 | 49169 | BASE | 5 | 3 | b1end stable | delta <10 | MOK |
- A26 | 49170 | BASE | 5 | 3 | b1end stable | delta <10 | MOK | fine end.

### B. content dependence (17). n=49161 level=5 unless noted.
- B01 | 49161 | PRNG alph2 ('A','B') | 5 | 2 | b1end 49161+-2000 | 8000-15000 (more compressible) | MOK | higher match rate, smaller enc.
- B02 | 49161 | PRNG alph4 | 5 | 2 | b1end 49161+-2000 | 12000-20000 | MOK |
- B03 | 49161 | PRNG alph16 | 5 | 2 | b1end 49161+-2000 | 22000-33000 | MOK | less compressible.
- B04 | 49161 | PRNG alph64 | 5 | 2 or 3? pred 2 | b1end 49161+-3000 | 30000-45000 | MOK | near-incompressible, larger enc.
- B05 | 49161 | PRNG alph256 | 5 | 1 raw fallback (S5.3 step4) | N/A (single raw) | enc=49167 exact (n+6) | MOK | critical: whole-input raw if incompressible. alt: multi raw blocks.
- B06 | 49161 | RUN 'A'*n | 5 | 1 compressed | N/A | 25-60 (cf S3.13 16M->27B) | MOK | no T2. single block.
- B07 | 49161 | PERIOD 'AB'*n | 5 | 1 compressed | N/A | 100-1500 | MOK | no T2.
- B08 | 49161 | PERIOD 64 (0..63 repeat) | 5 | 1 or 2? pred 1 | N/A | 500-5000 | MOK | compressible.
- B09 | 24580 | BASE | 5 | 2 (H0: b0 full, b1 partial) / 2 (H_S5: b1 partial) | b0~9500 | 8600-13500 | MOK | half-size.
- B10 | 73741 | BASE | 5 | 3 / 3 | b1end=49161 (H0) or ~31531 (H_S5) | 25800-40500 | MOK | 1.5x.
- B11 | 98322 | BASE | 5 | 3 (H0: b2 partial) / 4 (H_S5: b3 partial, cum80034) | see | 34400-54000 | MOK | 2x. diverge.
- B12 | 49161 | BASE flip pos0 | 5 | 2 | b1end may shift +-100 (prefix changed from start) | delta vs A06 <20 | MOK | prefix-causality: no shared prefix, boundaries may move.
- B13 | 49161 | BASE flip pos24580 (mid, inside b1) | 5 | 2 | b0 stable ==BASE, b1end may shift +-50 | delta <20 | MOK | b0 prefix shared, b1 may move.
- B14 | 49161 | BASE flip pos49160 (last byte) | 5 | 2 | b0,b1 stable ==BASE exact | delta <10 | MOK | full prefix shared except last byte, leading blocks identical.
- B15 | 49161 | BASE overwrite 100B rand256 at pos0 | 5 | 2 | b1end may shift +-500 | enc grows +50-150 vs A06 | MOK | start perturbation.
- B16 | 49161 | BASE overwrite 100B at pos24580 | 5 | 2 | b0 stable, b1end may shift +-300 | +50-150 | MOK | mid.
- B17 | 49161 | BASE overwrite 100B at pos49061 (end-100) | 5 | 2 | b0,b1 stable (overwrite inside b1 tail? if b1 ends 49161, tail perturbation may still shift b1 end? pred stable +-10) | +50-150 | MOK | end. tests if tail affects boundary.

### C. level parity (10). n=49500 content=BASE. selector=0xE00+level.
- C01 | 49500 | BASE | 0 | 2 or 3? pred 3 (n>b1 stop, multi) | b1end distinct from L5 by >50 (no-match path) | largest of accepted | MOK | L0 accepted. literals-only.
- C02 | 49500 | BASE | 1 | 3 | b1end distinct from L5/L9 by >50 (fast path, no lazy) | 2nd largest | MOK | accepted.
- C03 | 49500 | BASE | 2 | REJ | N/A | enc=0 | SKIP | rejected. pred enc=0.
- C04 | 49500 | BASE | 3 | REJ | N/A | enc=0 | SKIP | rejected.
- C05 | 49500 | BASE | 4 | REJ | N/A | enc=0 | SKIP | rejected.
- C06 | 49500 | BASE | 5 | 3 | b1end=49161 (ref) | 3rd | MOK | accepted. ref.
- C07 | 49500 | BASE | 6 | REJ | N/A | enc=0 | SKIP | rejected.
- C08 | 49500 | BASE | 7 | REJ | N/A | enc=0 | SKIP | rejected.
- C09 | 49500 | BASE | 8 | REJ | N/A | enc=0 | SKIP | rejected.
- C10 | 49500 | BASE | 9 | 3 | b1end distinct from L5 by >20 (larger hashtable 2^20 vs 2^18, full+1 search) but closer than L0/L1 | smallest | MOK | accepted. best ratio.
- C-parity pred (primary): NO parity. b1end: L0 != L1 != L5 != L9 (pairwise >20 apart). enc monotonic: L0>L1>L5>L9 (per KICKOFF monotonicity).
- C-alt (falsifier): full parity (all b1end equal +-0) => split independent of parse effort, budget/cap only.

## 2. what counts as T2 fired
- block walk yields >=2 blocks AND second-block boundary at/near 49161 (H0) with footer counts recorded.
- T2-label vs T1-label per footer caps (token/len==16384 or scratch formula). record label per block. if no cap hit at boundary, T2 = budget trigger (still report, H0 holds but mechanism = budget not cap).
- first-T2 n = smallest n in fine sweep showing 3 blocks (H0) or smallest n showing T2-labelled block (cap sense). report both numbers.

## 3. decode+MOK
- all accepted cells: dec_len==n, memcmp==0. any mismatch = FAIL, stop, report.
- rejected levels: enc==0, no decode, record REJ. not FAIL.

## 4. transcript per cell
- cell_id, n, content_desc, level, selector, enc_len, dec_len, mok, nblocks, per-block (tag, raw/decoded_size, bitoff, footoff if comp, footer flags/modes/counts if comp), enc_head32 hex, enc_jump delta vs prev fine n.
- logs: cells.log (one line per cell) + cell_<id>.hex (headers/footers) + run transcript.

## 5. falsification checklist
- F1: A02-A05 show 3 blocks (not 2) => H0 dead, H_S5 lives. first-T2 n not near 49161 in block-count sense; pivot to cap-label sense.
- F2: A17 != A06 bytes (same n, same content) => nondeterminism, violates S5.1, stop.
- F3: A18 still 2 blocks (no 2->3 step at 49162) => H0 first-T2 n wrong; scan wider, report true step.
- F4: B05 not single raw (still multi compressed) => incompressible fallback threshold higher than thought; record.
- F5: B06/B07 multi-block (not 1) => run/period splits (unexpected); record.
- F6: C03-C05/C07-C09 accepted (enc>0) => S5.7.a wrong on this build; record.
- F7: enc monotonicity violated (e.g., L9>L5) => KICKOFF ordering fails on this content; record.
- F8: any MOK fail => halt, report bytes.

committed: before probes. do not edit after first encode runs. amendments go in T2TRIG.md, not here.

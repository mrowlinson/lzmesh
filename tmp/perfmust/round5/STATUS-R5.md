# STATUS-R5 — PERFMUST-R5 flush log (M35 DUT)

## T1 DONE (build + DUT record)
- DUT: tmp/portrepo M35-close (MERGE-M35 Round-23: enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept)
- Build: `make clean && make all` exit 0, zero warnings (-O2 -std=c11 -Wall -Wextra)
- Lines: enc 5735 / dec 1767 (matches M35 close: 5735/206343B + 1767)
- Bin: port_cli 109720B sha256 d02535f38d8a68c6938c6515a6279ae1034ce944ff936914005b9b9b3ad32fa1 md5 859b22550706c088d2e406e18133f3e9
- Frozen: round5/bin/port_cli.r5 + liblzmesh.r5.a (sha match)
- Unit: `make unit` exit 0, 34 bins, 933 PASS / 0 FAIL (M35 8 stale pins flipped green: m24-u6q-dec 19/0, m26-shaper12b-veto 24/0; xpass 6 e00)
- Log: logs/unit.log
- Baseline: PERFMUST-R4.md (M33 DUT: enc-M32 4649 + dec-u6w 1751, 933/0; R4 abs: 16M runs-e09 389ms/43MB/s, edge/mix 233-276ms/61-72MB/s, W1 67.95ms/247MB/s, T62912 5.96ms / T62913 4.58ms, floor min 4-6ms)
- Owed: u30-growth (held out of M33) + NEW u32; c19 dec leg
- Wall: no round4/bin contact (READ-FORBID), no port src reads, no search; R4 numbers from .md only

## T2 DONE (enc-growth u30+u32 vs R4)
- Matrix: 192 rows (256K s0 + 1M 3seed + 4M 3seed + 16M s0, 6fam x 4lvl, min-of-11)
- Log: logs/enc_abs.tsv (192 + hdr)
- Internal e01+/e00 (shape-work overhead): 1M runs 1.65-1.69x / text-etc 1.17-1.26x / zeros 0.85-0.93x; 4M runs 1.69-1.70x / text-etc 1.06-1.61x / zeros 0.90-1.01x; 16M runs 1.62-1.63x / text-rand 1.22-1.42x / mixed 1.45-1.64x / zeros 0.90-1.00x / edge 0.94-1.06x (e00 drift-slow 355ms)
- R4-abs compare (16M min): runs-e09 R5 295.5ms/57MB/s vs R4 389ms/43MB/s = 0.76x (faster, no growth); edge/mix R5 334-396ms vs R4 233-276ms = 1.2-1.7x (gen+drift confounded, still <2x)
- Bytes: zeros e01+ 27B COMP all lvls; all other fams RAW n+6 all lvls (level-identical, A1 holds)
- Verdict: enc-2x PASS (worst systematic 1.70x, zeros flat, no >=2x blowup; u30+u32 add zero measurable generational growth on pinned runs cell)

## T3 DONE (dec throughput c19/u6w-bearing)
- Matrix: 288 rows (64K/256K/1M/4M x 6fam x 3seed x 4lvl, min-of-11 own-bytes, dec e05)
- Log: logs/dec_abs.tsv (288 + hdr), all decok=True (roundtrip holds)
- Avg min: 64K 4-6ms (floor); 256K zeros 6.0ms / others 8-10ms; 1M zeros 11.8ms / RAW 24-29ms (pipe-size delta, not codec); 4M zeros 33.9ms / RAW 60-80ms
- L0mb: zeros-62880 e00 79B dec 4.2ms ok; 62881 e00 79B 5.8ms ok; 100K/1M e00 RAW (TIER gates), e05 27B COMP 4-9ms ok; no cliff
- Over-long-5B (c19): base 27B 5B-len accept 3.7ms; u8/u16/u254/u0 mutations refuse fast 3-4ms (fail-closed, no cliff); valid over-long ACCEPT forge GAP (needs lane packer + ds/footer recompute, same class as R4 Huffman GAP)
- W4 4000xRAW250 1MB: dec 15.3ms min, 2.6us/blk above 5ms floor (R4: 2.4us/blk) — no setup blowup
- Verdict: dec-no-growth PASS (no cliff, W4 matches, L0mb fast, c19 adds zero measurable cost)

## T4 DONE (MUST re-verdicts + worst-case)
- determinism 96/96 PASS (enc-twice identical, 6fam x 4size x 4lvl)
- roundtrip 96/96 PASS + T3 288 dec rows all ok = 384 PASS
- A1 0/40 inv, 40/40 identical PASS (uniform SHAPE, no level packing)
- A2 skew RAW 1.59 / COMP 1.77 / L0 1.23, outputs identical all lvls PASS (noise-banded; R4 1.16-1.32, rig noisier)
- Logs: logs/musts.tsv, logs/worst.tsv
- Worst: W1-equiv 27B->16M 54.5ms/308MB/s PASS (R4 67.95/247, 0.80x faster); L0cap 62880/81 5.0/5.2ms PASS; W4 4000blk 15.3ms/2.6us (T3) vs 27.1ms/5.5us (T4 rerun, noisy med 105ms) PASS; MAXLEN zeros-16M enc min 163ms (matrix) vs 551ms noisy single-shot, no cliff; ALL-L0 3x79B concat refuse fast 5.3ms (fail-closed, no cliff); DEEP-NEST rep-chain 44K min 7.3ms vs controls 8-9ms PASS (41ms single-shot was noise, max 177ms tails)
- Gaps: T62912/13 exact (needs packer), Huffman maxlen (carried GAP), valid over-long accept (GAP)

## T5 DONE (report + verdict)
- PERFMUST-R5.md written (per-MUST PASS/FAIL + numbers + DUT + gaps)
- Verdict: 8 PASS (determinism, roundtrip, A1, A2, enc-2x, dec-no-growth, ceiling-no-cliff, worst-case) + 2 UNVERIFIED (oracle a/b, wall) + 2 GAP (Huffman, over-long accept) + 1 INFO (A5)
- DUT: M35 enc-u32 5735 + dec-c19 1767, 933/0, sha d02535f3, frozen bin/
- Gaps: Huffman/over-long/T-exact need packer; PM-D1/D10 need in-process; oracle needs battery
- Wall: no forbidden contact (no round4/bin, no port src, no search, no oracle). No commits.

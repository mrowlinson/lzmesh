# SUFFIXLANE — distance-suffix lane probing

Live host codec only (`compression_encode_buffer` 0xE05, macOS 27).
Own C harness + scripts. No LZMESH-doc reads beyond allowlist.
Tags: [MEASURED] [SYMBOL] [INFERRED+chain] [APPLE-DOC].

## 0. Framing + lane-index, re-derived [MEASURED]

- 71 streams: block walk exact 71/71 (0xFF on final byte, 0 trailing).
- decoded-size sum == input len 71/71.
- 58/58 compressed blocks satisfy C1–C12 (S2.4/S2.6 as hypotheses).
- byte_region cursor leftover 0 in 58/58 (RAW/REPEAT accounting).
- 47/47 nonempty bitstreams: `index_bits == floor(log2(max_lane_bytes))+1`
  (S3.3.e encoder choice), and brute-force unique: only stored ib satisfies
  geometry (starts<=payload, lane7>=0) + choice + top-5-bits jointly.
- ib observed {1,2,10}; spare bits = isz*8-7*ib in [6,25], never <5 (48 streams).
- 11 EMPTY bitstreams, all with zero tracked lane bits.
- dec_scratch 65536, enc_scratch 1388428 (match S1.6).

## 1. Suffix i → lane i mod 8 (S3.5.b): CONFIRMED [MEASURED]

- 30+ single-suffix streams: lane0 only, lanes1–7 zero bytes. Always lane 0.
- M1 (dc=2, D=70,100): lane0=09 lane1=0d rest empty. suf1→lane1.
- M1b (dc=2 REPEAT sym 0x1b, D=100,108): lane0=0d lane1=0e. Same symbol,
  distinct suffix values by index. PASS.
- M2 (dc=8, D=100..107): lanes0–7 = 0d 0d 0d 0d 0d 0e 0e 0e, 1B each.
  ib=1 pay=8. suf_i→lane_i 0..7. PASS 8/8.
- M3 (dc=9): suf8→lane0. lane0=0x75 (see §4). PASS.
- M4 (dc=19, all RAW symbols): lens=[2,2,2,1,1,1,1,1].
  lane0 needs suf16 (3+2+4=9→2B; without: 5→1B). suf16→lane0, suf17→lane1,
  suf18→lane2. No discontinuity at 16. Replay byte-exact 602/602.
- M5 (dc=46, HUFFMAN symbols): restart-model accounting exact 8/8 lanes
  (bits 356/158/163/155/150/159/133/146 → bytes 45/20/21/20/19/20/17/19).
  Replay byte-exact 33500/33500.
- Counter-model (global lane continuation): dies Kraft 1280≠1024. Refuted.

## 2. Separate suffix pass after symbols (S3.6.b): CONFIRMED [INFERRED+chain]

Chain:
(a) nosym streams: lanes hold suffixes only, from bit 0 (lengths+values exact,
    §1 cases). No symbol bits precede.
(b) HUFFMAN streams (M5 + 8 corpora): decode succeeds only with layout
    [headers][substream symbols, each run from lane 0][suffixes from lane 0].
(c) Interleaved model (suffix j right after dist symbol j, same lane):
    desync → lane over-read (IndexError). Refuted.
(d) 11/11 replay targets byte-exact (M4 602B, M5 33500B, text20k, alpha4 30000B
    incl dc=2655+1822 blocks, text200k, rand60k, zeros1k/64k, rand1k, mixed).
Suffix bits occupy post-symbol lane regions. Lane totals alone can't show it
(same totals either way); positions + values + replay do.

## 3. Suffix bit order LSB-first, low bits of v>>3: CONFIRMED [MEASURED]

- v=d+7. Lane bytes = (v>>3) little-endian, truncated to flushed bytes:
  d=100→0d; d=1000→7d; d=5000→71 02; d=8185→00 04; d=32761→00 10;
  d=1048569→00 00 02; d=16777209→00 00 20.
- Multi-byte LE order = LSB-first across bytes. Reader consuming sb bits
  LSB-first + formula reproduces d in 100% of reconstructions + all replays.

## 4. Distance formula: reader CONFIRMED, writer quirk found

Reader (S3.11: sym=(sb<<3)|low3, d=(8<<sb)+low3+8*suf−7): CONFIRMED [MEASURED].
- Symbol bytes match (sb,low3) from v=d+7 for all planted d, sb 0..21,
  d 2..16777209 (boundaries 2^k−7 swept k=3..24 + neighbors).
- d=1 → rep (dc=0), never new: consistent recent-init {1,1,1,1}.
- d_recon==d everywhere; replays exact incl dc=2655 (alpha4 blk0).

Writer (S3.11.a "low sb bits", S5.6.b "pad zero" for suffix lanes): REFUTED [MEASURED].
- Observed lane bytes contain FULL (v>>3), i.e. sb+1 bits, truncated to
  ceil(sb/8) flushed bytes. 14/14 single-value cases: bit sb SET, higher zero.
  d=2041 (sb=8): [00] 1B — top bit cut by flush. d=524281 (sb=16): [00 00] — cut.
- M3 lane0=0x75: proves overwrite (mask+assign (sb+1)-bit field at
  cumulative-sb offset, advance sb). OR-model predicts 0x7d, spec 0x35.
- Observable rule: field width sb+1, tracked advance sb, flush ceil(tracked/8).
  Last-in-lane top bit survives iff tracked mod 8 ≠ 0; bits above last written
  bit are zero.
- Reader impact: NONE. Decoder reading sb bits + S3.11 formula is correct
  (all replays PASS). Byte-identity encoder MUST reproduce quirk.
- Mechanism (`store (sb+1) bits, count sb`) is [INFERRED+chain], code shape unseen.

## 5. Batch-of-16 boundary: continuity CONFIRMED, number UNPROVEN

- No assignment/length/value discontinuity at suffix 16/17/18 [MEASURED] (§1 M4).
- Refill-guarantee necessity (≤57 bits/lane/batch): M5 worst suf=16, tok=17,
  len=28, dist=19 — all ≤57. Analytic bound 2 suffixes × max sb 21 = 42 ≤ 57.
- The literal numbers 16/40 leave no static mark (no boundary markers in bytes).
  Consistent, not derivable black-box. See U1.

## 6. Side observations (other lanes; brief)

- S5.5 mode rules match: dc=1 → REPEAT; count≤10 → RAW; skewed → HUFFMAN.
- S5.3.a terminator observed (alpha4 blk1 last tok 0xc0: run 6 + len-2 rep0).
  Its match OVERHANGS block end by 2; decoder clamps emission to block
  decoded_size (counts still fully consumed) [INFERRED+chain: 13319→13317 exact].
  Token-lane note: S4.4.b states caller-capacity clamp; per-block clamp needed too.
- S5.3 step-4 fallback observed: ≥524281 random bytes + 1 match → single raw.
- Token grammar/escapes/MTF/first-byte rule replay exact on all 11 targets
  (using S3.9/S3.10/S3.12/S4.1 as hypotheses — corroboration, not this lane's proof).

## 7. Unresolved

- U1: exact batch sizes 16/40 (no static mark; necessity holds).
- U2: symbol-lane pad bytes unisolated (suffix-lane tails characterized instead).
- U3: ib in {3..9,11..23} unobserved; bound 23 (OF-04) untested.
- U4: sb≥22 (d>16M) untested — window lane territory.
- U5: reserved/mode-3–7 bits untouched.
- U6: writer quirk register-level cause (observable pinned; code shape unseen).
- U7: parser small-D extras (M5 inter-block matches) — parser lane; coding exact.

## 8. Artifacts (this dir only)

suffix_probe.c, parse.py, craft_single.py, sweep_single.py, craft_multi.py,
craft_m4.py, replay_raw.py, craft_gap.py, collect_framing.py, m5_decode.py,
tailtok.py, sd*/md*/gd*/v_*/t0 vectors. No writes outside this dir. No forbidden reads.

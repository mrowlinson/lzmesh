# U34-HUFTABLE-PARSE — HUF table (enc-mirror) + per-lane lastL/C/k/pad, B-j4

Date: 2026-09-17. Table-analyst lane (HUFTABLE-PARSE-RETRY).
Wall: sibling ONLY. Reads: U34-BLANE-DECODE (gap a) + U34-DEFS + Q19-ANSWERS
(in-text) + MAILBOX tail + res_q19_{h,b}.json (bytes only) + inline python
(READ-ONLY). Forbidden: /Users/mrowlinson/Projects/LZMESH/ — zero contact.
No commits.

## 0. Method (enc-mirror — assumption stated, not smuggled)

TRUE table parse (table bits out of lane0[9:]) is NOT in allowed reads —
table/meta-codebook format unknown here. This lane mirrors the encoder
instead: optimal Huffman lengths from filed B-j4 freqs, replayed over the
EXACT BLANE deal (tc=1, 510/lane). What is filed-proven vs assumed:
- PROVEN (filed): freqs 7x160 + 37x80 (§1); Kraft maxlen>=6; deal/lasts exact.
- ASSUMED: oracle uses an OPTIMAL Huffman code (any tie-break). Robustness
  carried by 300-seed tie-break sweep (§1), not by one variant.
- NOT closed: solver identity (optimal? length-capped? tie-break?) + meta
  codebook + true table-bit parse (§5). Verdict is enc-mirror-grade.

## 1. Code lengths (filed freqs -> lengths)

Freqs ex filed in_hex (n=4080, u=44): symbols 01..07 x160 (heavy x7),
08..2C x80 (light x37). Optimal total 22320 bits FORCED (all variants agree).
Lane-data budget 8*2811=22488 -> overhead (table+meta+pads) = 168 bits.

PRIMARY variant P (deterministic, heap by (freq,sym), merge-key min-sym):
len-dist {5:20, 6:24}; heavy ALL len 5; lights 20..2C len 5 (13 syms),
lights 08..1F len 6 (24 syms). Kraft = 1 EXACT. Maxlen = 6.

SWEEP (300 random tie-breaks + 3 deterministic): maxlen = 6 in 300/300;
heavy range {4,5} (never >=6); EVERY light range {5,6} (never >=7, never
<=4). Optimal total 22320 in all 300. Length multiset varies ({5:20,6:24}
vs {4:6,5:2,6:36} shapes) but the lastL-relevant bounds do NOT move.

## 2. Per-lane replay (B-j4, BLANE L + exact deal; lasts verified EXACT)

lastL = len(last symbol) (DEF-1; meta OVERWRITTEN, lanes take 510 main each).
Cmain = main-bits replay (P variant). k' = 8L-Cmain = meta+table(lane0)+k
(true k needs meta codebook, §5). fb = filed lane final byte (pad source).

| lane | L | Cmain(P) | k' | last | lastL(P) | lastL sweep | fb |
| 0 | 356 | 2772 | 76 | 03 | 5 | {4,5} | 11 |
| 1 | 350 | 2787 | 13 | 29 | 5 | {5,6} | 00 |
| 2 | 351 | 2794 | 14 | 1d | 6 | {5,6} | 05 |
| 3 | 351 | 2793 | 15 | 29 | 5 | {5,6} | 00 |
| 4 | 352 | 2805 | 11 | 02 | 5 | {4,5} | 20 |
| 5 | 352 | 2801 | 15 | 19 | 6 | {5,6} | 02 |
| 6 | 349 | 2777 | 15 | 20 | 5 | {5,6} | 03 |
| 7 | 350 | 2791 | 9 | 26 | 5 | {5,6} | b1 |

k' sweep ranges (300): lane0 [45,108], lanes1-7 all straddle [~-38,~58]
(assignment-sensitive, meta-excluded). Physics check: lane0 k'>>0 always
(table lives in lane0, ~45+ bits); lanes1-7 k' ~9-15 (P) ~= ~2 meta
symbols + pad — B-j4 meta ~2/lane (used~16?), NOT H-j2's 6/lane; meta=0
excluded (k' OOR 9..76, need 0..7). Consistent, not proven.

k per lane: UNDECIDED (k = k' - meta_lane - table_0 - needs codebook).
pad per lane: MOOT for DEF-2 (no listed lanes, §3); formula filed for the
closer: pad = fb >> m, m = 8-k (DEF-3 Final byte = data|(P<<m)); fb in
table above.

## 3. DEF-2 verdict: NO ROW SELECTABLE — OPEN carried (REFUTATION-shape)

Trigger needs lastL in {7,9,10} (DEF-3); exclusions: lastL<=6 clean ALL k.
Enc-mirror lastL: ALL 8 lanes <=6 (P: [5,5,6,5,5,6,5,5]; sweep: zero >=7
in 300/300). ZERO listed (lastL,k) hits on B-j4 under ANY optimal Huffman.
- pads==B-TAB vs pads==0 comparison never reached (no listed lane to read).
- Row (a) L00-path / row (b) distc=0: NEITHER selectable here.
- Shape: same as H-j2 (oracle maxlen 6, zero hits, E1 precedent) — B-j4 as
  discriminator input is REFUTED; discriminator itself stays OPEN per DEFS.
- Closer needs a listed-hit input: ib=8 j3 re-file or other lastL>=7
  coverage (per DEFS; budget 0 in Q19).

B-j5 (SECONDARY): same 2-class ratio (320/160) -> identical length
structure -> same maxlen-6/zero-hit conclusion carries analogically; no
per-lane replay (deal provisional, BLANE gap b; unneeded — B-j4 suffices).

## 4. Maxlen statement (updated, still flagged)

- PROVEN (filed): oracle maxlen >= 6 (Kraft, u=44>32). Unchanged.
- ENC-MIRROR: maxlen = 6 (300/300 tie-breaks; H-j2 E1 precedent 6, same
  u/m-class/2:1 skew). Oracle-side upper bound still UNPROVEN.
- Budgets alone CANNOT prove <=6: 168-bit overhead budget fits a light at
  len 7 (+80b) or two (+160b) — a (7,k) listed cell is budget-compatible.
  Proof-grade needs true table-bit parse (gap G-table, §5).

## 5. Gaps owed (beyond this lane)

- G-table: true HUF table-bit parse from filed lane0 bytes (format + meta
  codebook + B-j4 `used`). Only this lifts maxlen<=6 + lastLs to proof-grade
  and resolves per-lane k/pad exactly. Needs encoder-side lane or header spec.
- G-solver: oracle solver identity (optimal Huffman? cap? tie-break?) —
  assumed optimal here; sweep covers tie-breaks, not non-optimal codes.
- G-B-j5-tokens: BLANE gap (b), still secondary/unneeded.
- Carried (no DEF-2 impact): X-constant/e3-lead/lane0-excess mechanisms;
  non-HUF index regime; U2/U3 theory; ib=8 j3 re-file (0 budget).

## Repro

Inline python only (`-c`, nothing written, no runners). Inputs:
tmp/queryprobe/q19/res_q19_{h,b}.json. Checks: freqs 7x160+37x80 EXACT;
deal 510/lane + firsts/lasts 8/8 vs BLANE; Kraft=1; optimal total 22320
(303/303 variants); maxlen 6 (303/303); overhead 168 bits = table+meta+pads.
Zero oracle contact; zero LZMESH/ contact.

# U34-BLANE-DECODE — B-j4/B-j5 per-lane decode from filed Q19 bytes

Date: 2026-09-17. Decode-analyst lane (B-LANE-DECODE).
Wall: sibling ONLY. Reads: U34-DEFS-APPLY.md + U34-DEFS.md + Q19-ANSWERS.md
(in-text) + MAILBOX tail + res_q19_{h,s,l,b,f}.json (bytes/pins only) +
inline python (READ-ONLY, no files written, no runners opened).
Forbidden: /Users/mrowlinson/Projects/LZMESH/ — zero contact. No commits.

## 1. Index rule (NEW, filed-byte-derived, H-j2-validated)

Lane region OUT[bo:fo] (== lane_hex, fo-bo==laneB verified all 14) =
data ++ index, where index = LAST ib bytes = 8 fields of ib bits,
little-endian bit order (field i = bits [ib*i, ib*(i+1)) of the LE value):

- fields 0..6 = lane byte-lens L0..L6 (EXACT),
- field 7 = X = ib*2^(ib-5), a FORMAT CONSTANT (no per-vector info),
- L7 = laneB - ib - sum(L0..L6) (IMPLICIT remainder).

Validation (filed bytes only): H-j2 parses to [96,89,89,89,88,89,88]
+ L7 = 723-7-628 = 88 — 8/8 EXACT vs E1 ground truth (APPLY). X=12 on
all FIVE distinct ib=6 streams (H-y4096/H-h1/H-h4/S-ct3072 + L-h1s);
X = 5/12/28/144/320 for ib = 5/6/7/9/10 (5/5 fit ib*2^(ib-5)).
H-h1 == L-h1e05 == L-h1e09 parse identical (byte-identical OUTs).
Sane L7 remainders on all 11 HUF vectors. Non-HUF regime (m=0000 S-ct1024,
L-y4096e05/e09; partial m=0020 S-ct2048; ib!=idx_size) does NOT follow
this rule (width=idx_size gives negatives) — excluded, not DEF-2 cells.

## 2. B-j4 carve + EXACT deal (tc=1, litc=4080=n, single literal token)

L = [356, 350, 351, 351, 352, 352, 349, 350], sum 2811 + 9 = 2820 v.
Deal is pure continuous i%8 (no match hole, E1 Model-E with zero breaks):
510 literals/lane EXACT. Meta count per lane needs header parse (H-j2:
used=48, 6/lane — NOT assumed here).

| lane | L | n | first | last | last-8 symbols |
| 0 | 356 | 510 | 21 | 03 | 0f09022c03071103 |
| 1 | 350 | 510 | 01 | 29 | 1229061120190929 |
| 2 | 351 | 510 | 07 | 1d | 172120102319171d |
| 3 | 351 | 510 | 18 | 29 | 09212608020f0329 |
| 4 | 352 | 510 | 2a | 02 | 1511072515210a02 |
| 5 | 352 | 510 | 1c | 19 | 0222122704110d19 |
| 6 | 349 | 510 | 20 | 20 | 23122a020c060620 |
| 7 | 350 | 510 | 22 | 26 | 142605220b100526 |

Last-symbol vector (EXACT): [03,29,1d,29,02,19,20,26].
lastL[lane] = codelen(last symbol) — needs table (gap (a)).
Freqs EXACT per recipe (7 x160 + 37 x80, u=44 verified); H = 5.3979 b/sym.
Lane data 2811B = 22488 bits; lane0-excess +5.3B over lanes1-7 mean.

## 3. B-j5 carve + PROVISIONAL deal (tc=3, litc=8156, 4 match bytes)

L = [709, 700, 699, 698, 699, 700, 696, 697], sum 5598 + 10 = 5608 v.
Deal = continuous i%8 MINUS 4 match-hole indices (IN-position-based per
E1 no-reset model). Match positions need token parse (OUT header format,
not in allowed reads) -> per-lane counts 1019/1020 split UNKNOWN;
last symbols PROVISIONAL (exact iff no hole in tail):

| lane | L | n(assumed) | first | prov-last | prov-last-8 |
| 0 | 709 | 1020 | 0e | 23 | 0f01142913201e23 |
| 1 | 700 | 1020 | 08 | 03 | 251e0629030f0203 |
| 2 | 699 | 1020 | 1d | 13 | 0324020418170b13 |
| 3 | 698 | 1020 | 01 | 1e | 16042306180b1e1e |
| 4 | 699 | 1020 | 02 | 16 | 022527061e030316 |
| 5 | 700 | 1020 | 0f | 03 | 0f0d141d1e0b2c03 |
| 6 | 696 | 1020 | 05 | 23 | 160c041821052323 |
| 7 | 697 | 1020 | 16 | 29 | 0803121d03192329 |

Prov-last vector: [23,03,13,1e,16,03,23,29] (gap (b) to confirm).
Freqs 7 x320 + 37 x160; H = 5.3979 b/sym (same dist, scaled).
Lane0-excess +10.6B. B-j5 is SECONDARY for DEF-2 (B-j4 suffices, §6).

## 4. Structural observations (for header-crack lanes, unproven mechanism)

- lane0 head = m-class magic: lit-HUF (m=2100/2110) 7 vectors share
  020005007e000000c2 (9B), DIVERGE at byte 9 (table-varying: H-h1 83,
  H-j1 c3, H-j2 57, B-j4 8b, B-j5 77). m=0222 magic d904..., m=2221 0320...
- lanes1-7 lead byte = e3 on ALL 35 distinct lit-HUF lanes (5 streams x7:
  H-h1/H-j1/H-j2/B-j4/B-j5; +L-h1 dupes = 49/49 filed). Table-independent
  structural signature. H-h4 (m=2221 multi-HUF) leads pair instead
  (1d,1d,81,81,c1,c1,c1). m=0222 leads vary.
- lane0 always longest (header-ish excess +5..+11B over lanes1-7 mean).

## 5. Maxlen statement (flagged per brief)

- PROVEN (filed bytes): oracle maxlen >= 6 on BOTH B inputs — Kraft:
  u=44 verified (inlen==n, uniq==44, sha pins ALL-OK 7/7 h+b) > 32.
- Our-side 6 on both B inputs (APPLY E3) — INHERITED, oracle-side UNPROVEN.
- Precedent (not proof): H-j2 oracle maxlen = 6 (E1), same u=44, same
  m-class, sibling skew. Hypothesis: B oracle maxlen = 6.
- Unprovable in this lane: the table lives in filed lane bytes (lane0[9:])
  but its encoding is not in allowed reads; RECOMPUTING Huffman from filed
  freqs would yield OUR table, not oracle's (solver identity unproven —
  E3's caveat), so it is FORBIDDEN as oracle evidence. Needs encoder-side
  lane with enc mirrors (E1-style) or header spec.

## 6. DEF-2 verdict: HOLD (OPEN carried, precisely narrowed)

No listed (lastL,k) cell is provable on either B input from filed bytes
alone: lastL needs codelen(last symbol) (table gap (a)); k = 8L-C needs
replay C (same gap); pads need k (same gap). ib=9/10 candidacy STILL !=
listed-cell proof (DEFS warning stands). NO DEF-2 row selectable.

EXACT missing pieces for the closer lane:
(a) HUF table parse on filed B-j4 lane bytes (E1-style, enc-mirror side):
    code lengths -> maxlen/lastL/C/k/pad per lane. B-j4 ALONE closes
    DEF-2 (tc=1 exact deal, §2): any listed hit -> pad decides row (a)
    pads==0 L00-path / row (b) pads==B-TAB distc=0; maxlen 6 with zero
    hits -> REFUTATION (same shape as H-j2), discriminator needs new
    cells (e.g. ib=8 j3 re-file per DEFS).
(b) B-j5 match positions (token parse) -> exact attribution. SECONDARY;
    not needed if (a) hits on B-j4.

## 7. Gaps owed (beyond this lane)

- G1-remaining NARROWED to: table parse (a) + B-j5 tokens (b). Index/deal
  half CLOSED here (L exact both; B-j4 symbols exact; B-j5 provisional).
- Oracle-maxlen upper bound rides (a) — flag stands until then.
- X-constant mechanism + e3-lead mechanism + lane0-excess accounting:
  open theory, no DEF-2 impact (carve validated without them).
- Non-HUF index regime (ib!=idx_size): untouched, out of DEF-2 scope.

## Repro

Inline python only (`-c`, no scripts/files written). Inputs:
tmp/queryprobe/q19/res_q19_{h,s,l,b,f}.json. Pins: 7/7 h+b sha256 OK,
inlen==n, uniq==44, fo-bo==laneB, idx-sums exact (2811+9, 5598+10),
H-j2 8/8 vs E1. Zero oracle contact; zero LZMESH/ contact.

# HUF-CENSUS-R1 — oracle-Huffman E1 census from R6 disk cache (u31 follow-up)

Owner: cleanroom-re analyst. No oracle runs, no source reads, no .c. Footer-only
census from bytes on disk. No commits.

## Method (reproducible, read-only)

- E1 set: R6 `findings.jsonl` ENC_DIFF + `p_len == n+6` (port RAW-shaped) =
  16983 cells, matches `plo_census.log` E1 exactly.
- Oracle bytes: `tmp/oraclecache/{e00,e01,e05,e09}.zip` + manifest
  (`oraclecache-v1`, 59752 cells), same join as `census_all.py`.
- Parse: container walk per S2.3/S2.5 (tag + ds/bo/fo, block len fo+10,
  footer 5x u16 at fo: modes/tokc/lenc/litc/distc; modes m1=lit m2=tok
  m3=len m4=dist, HUF=2). Walk errors: 0/16983. Multi-block handled
  (11861x1, 2838x2, 1582x3, 166x4, 274x5, 236x6, 6x7, 11x8, 9x9).
- Cell combo = union of HUF substreams over all its COMP blocks.

## DUT currency (M33 note)

- R6 DUT = M28c build (`bin-port-r6`, M27-green + u24/u26 on R5 M22):
  PREDATES u27/u28/u29/u30 merges. Counts below are M28c-membership.
- Stable anyway for Huffman scope: zero Huffman emissions merged through
  M32 (u31 honest negative), so oracle-HUF cells stay ENC_DIFF at HEAD
  (worst case E1->E2b where post-M28 shapes emit non-HUF COMP on them).
- Exact HEAD membership needs R6 rerun post-M32 (triage R15 item 1, owed).
  M33 = dec-only u6w checkpoint (T3-T6 pending), moves no enc counts.

## (1) Counts — 13325/16983 E1 cells oracle-Huffman-bearing (78.5%)

Per selector: e00 4389/4515 (97.2%), e01 3074/4196 (73.3%),
e05 2925/4128 (70.9%), e09 2937/4144 (70.8%).

By (sel, size band), E1 total / HUF-bearing:

| sel | 24-35 | 36-100 | 101-1000 | 1K-16K | 16K-64K | 64K+ |
| e00 | - | 876/876 | 541/541 | 1360/1360 | 1155/1143 | 583/469 |
| e01 | 101/0 | 782/164 | 491/292 | 1286/1158 | 1089/1032 | 447/428 |
| e05 | 102/0 | 714/42 | 490/281 | 1286/1142 | 1089/1032 | 447/428 |
| e09 | 102/0 | 730/55 | 490/281 | 1286/1141 | 1089/1032 | 447/428 |

By (sel, kind), E1 / HUF: e00 ~all HUF every kind (lowest zeros 563/622,
runs 499/566). e01/e05/e09: text ALL HUF (772/772, 769/769, 770/770);
random ~all HUF; mixed ~617/703; edge ~613/1021; zeros ~304-324/383
(+zeros-v1 0/21); runs/runs-v1 0 HUF (337/337 non-HUF); edge-v1 ~0/215;
mixed-v1 0.

All 13 combos (cells): lit-only 5177; tok+len+dist 3165; all-four 2916;
lit+tok+dist 1065; tok+dist 193; len+tok 183; lit+tok 182; tok-only 181;
len-only 119; lit+len+tok 81; dist-only 31; len+dist 25; lit+len 7.

Non-HUF E1 remainder: 3658 (e00 126, e01 1122, e05 1203, e09 1207).
Oracle modes there: 0x000 all-RAW 2200 blocks, 0x200 dist-REPEAT 601,
0x009 lit+tok REPEAT 542, 0x040 len-REPEAT 379, rest small.

k-shape (distinct symbols): NOT derivable from footers (counts only).
Gap -> verify-lane payload decode (viable: R6 Class D zero rows, port
decodes all oracle COMP exactly).

## R-081 edge data (counts are footer counts per block)

- lit-HUF wins at litc=12 (27 blocks), 13 (19), 14 (24), 15+ populated
  continuously; lit-HUF litc range 12..62448 (2923 distinct values,
  13810 blocks >60). Smallest-litc cells: s01-n000059-random-v1 e05/e09
  n=59 (modes 0x002, tokc10 lenc2 litc12 distc7); s05-n000056-random
  e05/e09 n=56 (modes 0x042, tokc11 lenc1 litc12 distc3);
  s12-n000060-random-v1, s23-n000062-random e05/e09 (same 0x002 shape).
- tok-HUF min tokc=11: s74-n002047-random e01 n=2047 (modes 0x012, tokc11
  lenc15 litc2026 distc0). tokc 12 x5, 13 x2. TENSION with S5.5 "tok-RAW
  10-13, HUF at 14 (13,14]": mode-test variable is evidently not footer
  tok_count -> spec question for verify lane, not a refutation to assert.
- len-HUF min lenc=11 (3 blocks, all modes 0x492 all-HUF big-n, e.g.
  s17-n099999-random e09). dist-HUF min distc=12 (3 blocks).

## (2) Top-3 sub-shapes

1. lit-only 5177. Per-sel e00 4389 / e01 406 / e05 181 / e09 201. Bands:
   36-100: 1137, 101-1000: 1008, 1K-16K: 1418, 16K-64K: 1145, 64K+: 469.
   Smallest: n=43 e00 x6+ (s01-n000043-zeros, s01-n000043-runs-v1,
   s06/s07-n000043-zeros[-v1], s12-n000043-random). More examples:
   s00-n000044-zeros e00 n=44, s00-n000050-zeros e00 n=50.
   litc over 8076 lit-HUF blocks: min 12, max 62448; litc<=50 populated
   (12:26, 13:17, 14:21, 15:21, 16:16, 17:19, 19:16, 22:14, 43:21...).
2. tok+len+dist (lit RAW/REPEAT) 3165. Per-sel e05 1208 / e09 1210 /
   e01 747, zero e00. Bands: n>=1000 only (101-1000: 2, 1K-16K: 965,
   16K-64K: 1536, 64K+: 662). Kinds: edge 1675, mixed 1028, zeros 462.
   Smallest: s03-n001000-mixed e05/e09 n=1000; then s20-n001023-mixed,
   s06-n002047-edge e01. Lit leg: RAW 5156 blocks + REPEAT 1, litc
   1..48621, block-median 8544.
3. all-four 2916. Per-sel e01 1281 / e05 811 / e09 824, zero e00. Bands:
   101-1000: 53, 1K-16K: 1161, 16K-64K: 1189, 64K+: 513. Kinds: text
   1663, random 715, mixed 531, zeros 7. Smallest: s08/s38-n000511-text
   e05/e09 n=511; s55-n000512-text. Examples: s00-n000513-text e05/e09
   n=513, s00-n001000-random e05 n=1000.

Notable minors: lit+tok+dist 1065; smallest HUF-bearing per sel overall:
e01 n=52 s68-n000052-random-v1; e05/e09 n=56 s05-n000056-random (litc-12
cell, doubles as R-081 pin).

## (3) Decoder-provability per top shape

Lane decoder HUF path is merge-established (R14 E-e00 legs exact, u6h,
M13 8/8 skew incl 850-tok/788-dist suffix-continued). Proof bar per u31
Task-3 + M32 T5 lesson: lane-decode exact (ret==n + memcmp) +
framing/C1-C12/Kraft/TIER/footer/bo-identity/walk + determinism + cap
ladder, then merge-battery oracle cross-legs (self + oracle-dec-port +
port-dec-oracle + byte-ident).

- Shape 1 (lit-only): most provable. Single HUF header chain, no suffix
  pass; n=43 single-block cells are minimal proof vectors. Caveat: the
  n=43 mass is e00 = lane-OUT (L0 never takes; no e00 COMP path). The
  attackable subset is e01/e05/e09 lit-only (406/181/201, smallest n=52).
- Shape 2 (t+l+d, big-n multi-block): heavier proof (multi-block walk,
  suffix-continued bitpos, batch-40/16 refill) but inside demonstrated
  decoder ability. Emission needs scheduler/budget machine first.
- Shape 3 (all-four): full-packer proof; smallest vector text-511 keeps
  the first proof small once all four packers exist.

## (4) Veto cross-check (u28/u29/u30, via u31-pinned shapes)

Lane vetoes: u28 n29 litc11->RAW35; u27 lead-12+A30 litc13 (context);
u30 R8-on-3-live-lit litc11; u29 R>=10->litc>=11->RAW. All fire port-RAW
on rep-chain/trailing-short textures (runs/periodic, small-n, e01/e05/e09).

- Shape 1: e00 mass (4389) cannot collide (vetoes never fire on e00; L0
  out). e01/e05/e09 lit-only minors are random/text/mixed/edge parses,
  disjoint texture family from rep-chain vetoes. No collision.
- Shape 2: lit leg is RAW/REPEAT (oracle agrees no lit-HUF) -> veto
  direction ALIGNED, no collision. tokc huge vs u29 trailing-R>=10 key:
  different variables, no overlap.
- Shape 3: lit-HUF at litc>=12 meets the litc>=11 veto threshold
  numerically, but on text/random/mixed match-parses, never on trailing-
  short rep-chains. R14 LITHUF x3 (litc-13) already pins the meeting
  point as fail-safe (port RAW vs oracle COMP, legs exact), never a
  misfire.
- Verdict: NO veto collisions. All vetoes stay correct as fail-safes.
  When lit-HUF emission lands it must shape-gate (parse-family keyed),
  not count-gate, around u29/u30 trailing contexts.

## (5) Verdict + attack order for u32+

- u32: packer-core round per u31 sequence (S3.7 + Q4-header + S3.5-split
  + S3.3-index + S5.6-pads + S5.5-tests/rollback/residue), VERDICT vs
  R-081 vectors at merge battery incl S5.5.b residue. No shape yet.
- u33 first shape: smallest winning e01/e05/e09 lit-only — n=52..64
  random class (s68-n000052-random-v1 e01; s05-n000056-random e05/e09,
  modes 0x042, litc 12). Do NOT lead with e00 n=43 (lane-out).
- u34: all-four text-511 (s08-n000511-text) once tok/len/dist packers exist.
- Later: big-n tok+len+dist (n>=1000 mixed/edge) with scheduler work.
- Verify-lane asks (sequenced, unchanged priority): R-081 bisection
  11..50 (now with concrete winning cells: litc-12 list + tokc-11
  s74-n002047-random e01); R15 tag-11 cross-family probe before encoder
  HUF (u31 B4 confounder stands); tok (13,14] vs tokc-11 tension;
  k-symbol census via payload decode; R6 rerun post-M32.

Gaps: k/distinct-symbols underivable from footers; payload bytes untouched
(footer-only); DUT M28c vs M32 HEAD (membership upper bounds); e00-E1
lane-out (4389/4515 HUF mass unattackable from enc lane); tag-11
confounder still owed ahead of encoder HUF.

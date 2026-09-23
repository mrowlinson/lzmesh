# GAPLOG-pack1 — encoder PACKER-R1: Huffman packer CORE (no emission)

Owner: enc-pack1. Scope: `lzmesh_enc.c` NEW packer region ONLY
(appended pack1 section + this log). NO want_comp arm, NO encode
seam route, NO emission: zero behavior change by construction.
No commits. Priors frozen: u19/u21/u23/u27/u28/u29/u30/u32/u33
(zero-byte) funcs verbatim; terminator region untouched (E2b
CLOSED compverify-grade). No search outside lane. No port src
(no portrepo .c; header + DECISIONS only). No evidence. No oracle
(merge decides ident; lane-decode black-box, zero source reads).
C11 -Wall -Wextra clean. MANDATORY real-decoder proof per claim
(M31 lesson); ## VERDICT or HELD (M34 lesson); clean negative
beats defect (u31/u33 lesson).
Base: M35 TC2 Final (enc 5735 lines / 206343 B, cmp-verbatim).

## Task 1 — reads + packer-core plan (FLUSHED)

- Reads done (allow-list only): SPECFINAL-v2 S2.5/S2.6/S3.1-S3.8/
  S4.1-Q18/S5.3/S5.5/S5.6 + App-A/C/D/E/R-081 + App-G (App-H =
  Q4/Q6 tables, read as Q4-ANSWERS/Q6-ANSWERS) + AMENDLOG Q1-Q37
  (Q3/Q4/Q5/Q6/Q7/Q18 PROVEN packer chain) + lzmesh.h (API only,
  no HUF content) + DECISIONS M28/M29/M30/M31/M32/M33/M34/M35
  (M31 REAL-decoder proof BEFORE flushing; M34 FLUSH ## VERDICT
  or HELD; M35 close 5735/206343B) + GAPLOG-u31 (triple-block
  B1/B2/B3 + tag-11 B4; six-subsystem list) + GAPLOG-u32 head
  (TC2 plan/shape; tail skim owed Task 4) + GAPLOG-u33 FULL
  (B1 no-cell dominates; B2-pack/B3-proof/B4-confounder STAND;
  sequence R19->packer-core->Q6->first-shape) + Q6-ANSWERS FULL
  (R-081 e01/e05/e09 byte-identical; per-u RAW->COMP edges, zero
  HUF<=4000 periodic; text minima T2 76B; k-gates-lit-HUF; 43B
  global / 63B lane goldens win43-e00/win63-e05) + Q4-ANSWERS
  (Q4a onset table; Q4b D2 litc14 flip; Q4c EXACT-gate H1/H2)
  + HUF-CENSUS-R1 FULL (E1-HUF 13325; attack order packer-core
  first, NOT e00-n43) + REFRESH21-NOTES (L0-COMP ticket A/B/C,
  triage NO position) + OPEN-FIXES r21 (packer-core-queue row;
  R19->packer->Q6->first-shape n52..64) + COMPVERIFY-R19 FULL
  (step-1 DONE: TC2 18/18+126 flips PROVEN port-side, B2 LIVE,
  0 refutes, unit 933/0).
- Q6-owed CLEARED (Q6-ANSWERS present, read above); R19-owed
  CLEARED (COMPVERIFY-R19 present, step-1 DONE per u33 order).
  Q6 golden blobs (win63-e05 63B lit-only e05 LCG-u8 s7 n62;
  win43-e00 43B skewed-u2 n42) are calibration data: packer
  self-tests MUST reproduce their shapes (modes/counts/bo/fo/
  lens) at merge battery; byte-ident decided at merge (oracle).
- Spec pins (packer build order): S3.7 package-merge + quantum
  w23=min(34-clz(nSym),maxlen), overflow doubles + rebuild,
  canonical ascending bit-reversed LSB-first, Kraft==0x10000,
  maxlen 10/5, 2^maxlen table-index; S3.8 refill->11x3b meta->
  refill->32b bitmap LSB-first nonzero->meta table Kraft1024->
  used=8*popcount via S3.5 round-robin all-8-lanes->ascending
  scatter->256 table Kraft1024->count symbols; degenerate
  single-value -> two 1-bit codes; h_skew250 dissection lane0
  `09 00 00 00 00 02 00 00 0c` (meta0=1 meta1=1, bitmap 0x100);
  S3.5 batch-40 i%8 round-robin (suffix batch-16); S3.3 no lane
  header, payloads+index-at-END, ib=last>>3 1..23, index_size=
  max(4,(7*ib+12)>>3), 7 LSB-first fields lane0..6 + lane7
  remainder, u32le read idiom; c_code200k dissection ib5 index
  `39 ca 18 5f 2c` -> 25,17,18,17,17,15,17 lane7=18; S5.5 mode
  tests MUST-exact (0->RAW; all-eq->REPEAT; n<=10->RAW;
  speculative HUF + rollback iff bits>=8n; tok-RAW 10-13 HUF@14;
  Test4 11-13 RAW + multi-distinct rollback; residue in pads;
  const73); S5.6 RULE-PAD1 (pad bit0 = suffix-assigned) +
  RULE-PADHI B-TAB, final byte = data|(P<<m), k in 0..7;
  S4.1-Q18 first-block lit0 reject iff literal_count==0;
  S2.6 count0->RAW; S2.5 footer order modes/tokc/lenc/litc/
  distc, m1=lit m2=tok m3=len m4=dist.
- Build plan (THIS round, no emission): P1 tables (S3.7
  lengths + codes + Kraft verify) + header writer (S3.8 +
  S3.5 batch-40 split); P2 S3.3 index build + S5.6 pads;
  P3 S5.5 mode tests + speculative/rollback + residue;
  P4 self-tests: pack->lane-decode round-trip on
  CONSTRUCTIBLE vectors incl R-081 shapes (Q6 goldens'
  shapes, Q4a e00-u2-n42 shape as LANE-INTERNAL vector
  only — never an e00 emission claim, L0-COMP ticket
  coordinator-owned); VERDICT vs byte-vectors at merge
  battery (merge decides ident per S5.2).
- Proof bar (M31/M32-T5): every claimed packer property needs
  lane-decode exact (ret==n + memcmp) + framing/C1-C12/Kraft/
  TIER/footer/bo-identity/walk pins + determinism + cap ladder
  AND merge-battery oracle cross-legs (self + oracle-dec-port
  + port-dec-oracle + byte-ident). Packer-core round claims
  VALIDITY (lane-decodes exact), never byte-identity (S5.2
  oracle-compare at merge).
- L0-COMP ticket: NO e00 emission work this round (triage NO
  position; options A/B/C coordinator-owned). e00-shaped
  vectors used ONLY as lane-internal pack/parse test shapes.

## Task 2 — S3.7 tables R1 (FLUSHED)

- Appended `lzmesh_enc.c` PACK1 S3.7 region (NEW, 137 lines after
  u32 tail; enc now 5872 lines): `lzmesh_pack1_w23` (34-clz/min
  exact), `lzmesh_pack1_kraft_ok` (==0x10000 gate + degenerate
  single->two-1-bit), `lzmesh_pack1_canon` (canonical ascending
  bit-reversed LSB-first, Kraft-gated, maxlen 5/10 enforced),
  `lzmesh_pack1_lengths` (S2.6 count0 decline, degenerate 1-bit
  exact, w23->solve->double->maxlen loop) + `lzmesh_pack1_solve`
  STUB (clean fail). Zero behavior change: nothing calls region.
- HELD (M34): solver internals (package-merge exact steps are
  CR-owned; S3.7 text pins control flow only). Stub fails clean;
  overflow path doubles to maxlen then fails clean. No fake-optimal
  risk (u31/u33 lesson). ## VERDICT owed at merge battery (P4).
- Compile: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include
  -c lzmesh_enc.c -o /dev/null` CLEAN, zero warnings (this
  session; header allow-listed per Task 1, no port .c touched).
- Untouched: u27-u32 regions, terminator. NO header-writer, NO
  smoke, NO tests this round (later attempts per brief).

## Task 3 — S3.8 header writer R1 (FLUSHED)

- Appended `lzmesh_enc.c` PACK1 S3.8 region (NEW, 111 lines after
  S3.7; enc now 5983 lines): `lzmesh_pack1_lanes` (8x32B + nbits),
  `lzmesh_pack1_bitmap` (32-group bitmap, nonzero gate),
  `lzmesh_pack1_gather` (ascending scatter-inverse, used=8*pop),
  `lzmesh_pack1_put` (LSB-first bit writer), `lzmesh_pack1_header`
  (Kraft gate -> bitmap -> gather -> meta freq -> a4 lengths maxlen5
  -> meta-max-7 gate -> a4 canon -> lane0 11x3b meta + 32b bitmap ->
  used values dealt i%8, no re-align). Worst lane 65+32*5=225b<256:
  no overflow by construction. Zero behavior change: no callers.
- HELD: non-degenerate meta (2+ distinct length-values) fails clean
  on a4 solver stub; degenerate-symbol headers need solver too. Meta
  maxlen 5 (S3.7) + transmitted max 7 (S3.8 3b field) both gated.
- Compile: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include
  -c tmp/implenc/lzmesh_enc.c -o /dev/null` CLEAN, zero warnings.
- Smoke (1, in-lane round-trip): all-8s lens (Kraft-exact 256x8) ->
  header -> parse back lane bits (meta 11x3b, bitmap 32b, 256 vals
  i%8) -> re-scatter ascending -> byte-compare vs input. Result:
  `SMOKE OK nbits97/32 used256 byte-ident` (lane0 65+32=97b, lanes
  1-7 32b; meta[8]=1 rest 0; bitmap 0xFFFFFFFF). Driver = throwaway
  heredoc (not committed); binary removed after run.
- Untouched: u27-u32 regions, terminator, S3.7 region. NO residue/
  rollback/tests/proof this round (later attempts per brief).

## Task 4 — S3.5 batch residue R1 (FLUSHED)

- Appended `lzmesh_enc.c` PACK1 S3.5 region (NEW, 53 lines after
  S3.8; enc now 6036 lines): `lzmesh_pack1_lane_of` (i%8 exact),
  `lzmesh_pack1_residue` (n%40), `lzmesh_pack1_suf_residue`
  (n%16), `lzmesh_pack1_lane_counts` / `lzmesh_pack1_suf_counts`
  (full-batch base 5/2 per lane + residue dealt j%8; 40 and 16
  are multiples of 8 so residue restarts at lane 0). Counts
  only, no emission. Zero behavior change: no callers.
- Spec pin used: S3.5 batching ONLY (40/batch i%8, suffix 16/batch
  all-lanes refill, per-symbol refill forbidden). No other spec
  section read or used this round.
- Compile: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include
  -c tmp/implenc/lzmesh_enc.c -o /dev/null` CLEAN, zero warnings.
- Untouched: u27-u32 regions, terminator, S3.7/S3.8 regions. NO
  rollback/tests/proof/smoke this round (later attempts per brief).

## Task 5 — S3.3 lane index R1 + rollback HELD (FLUSHED)

- Appended `lzmesh_enc.c` PACK1 S3.3 region (NEW, 94 lines after
  S3.5; enc now 6130 lines): `lzmesh_pack1_index_bits` (minimal ib
  1..23 for max L0..L6, 0 on ib24+/ib0), `lzmesh_pack1_index_size`
  (max(4,(7*ib+12)>>3) exact), `lzmesh_pack1_index_pack` (7 LSB-first
  fields L0..L6 + ib in top 5 bits of last byte, middle bits zero;
  payload>=1 gate, starts<=payload gate, outcap gate). Layout pinned
  by c_code200k ib5 dissection `39 ca 18 5f 2c` (fields verified
  25,17 + ib5 in last-byte hi5). lane7 = remainder (unstored).
  Zero behavior change: no callers.
- ROLLBACK HELD (M34): S3.3 (spec lines 223-244, the ONLY spec read
  this round) contains NO rollback rule — lane framing + index only.
  Rollback pins live in S5.5 (speculative HUF + rollback iff
  bits>=8n) and S3.12 (encoder restores recents on RAW fallback) per
  Task-1 pins; both outside this round's read allow-list, so NO
  rollback code written (brief's "S3.3 rollback" label mismatches
  spec text; needs coordinator re-scope to S5.5/S3.12 read grant).
- Spec pin used: S3.3 framing/index ONLY (ib range, size formula,
  field layout, region>index, starts gate, u32le idiom). No other
  spec section read or used this round. Locating reads (S1 head +
  S2.6-S3.13 window scan to find S3.3) discarded, not relied on.
- Compile: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include
  -c tmp/implenc/lzmesh_enc.c -o /dev/null` CLEAN, zero warnings.
- Untouched: u27-u32 regions, terminator, S3.7/S3.8/S3.5 regions. NO
  tests/proof/smoke this round (next attempt per brief).

## Task 6 — S5.6+S5.5 self-test oracles R1 (FLUSHED)

- Appended `lzmesh_enc.c` PACK1 S5.6+S5.5 region (NEW, 226 lines
  after S3.3; enc now 6356 lines): oracles `lzmesh_pack1_mode`
  (0->RAW, alleq->REPEAT, n<=10->RAW, else spec-HUF),
  `lzmesh_pack1_tokmode` (RAW<=13, HUF@14+),
  `lzmesh_pack1_rollback` (bits>=8n), `lzmesh_pack1_pad0`
  (RULE-PAD1), `lzmesh_pack1_btab` (8 B-TAB cells),
  `lzmesh_pack1_padhi` (L00-gated), `lzmesh_pack1_padk`
  (k in 0..7), `lzmesh_pack1_final` (data|(P<<m)) + fail-count
  checks `lzmesh_pack1_selftest_s55/s56/pack1` (0=pass). Zero
  behavior change: no callers.
- HELD: Test4 T5 vector (n=51 u=44 multi-distinct rollback) needs
  solver+emission (not oracles); alleq-vs-n<=10 order unasserted
  (spec lists both, precedence ambiguous); no runner this round
  (ATOM per brief). ## VERDICT owed at merge battery (P4).
- Spec pins used: S5.5 (569-581) + S5.6 (583-598) ONLY. Locating
  reads (S1 head 1-60, App-B probe 900-979, S5.7 probe 600-659,
  S5 head probe 480-539, S5.4-tail probe 555-568) discarded, not
  relied on. No other spec section read or used this round.
- Compile: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include
  -c tmp/implenc/lzmesh_enc.c -o /dev/null` CLEAN, zero warnings.
- Untouched: u27-u32 regions, terminator, S3.7/S3.8/S3.5/S3.3
  regions. NO run/proof/verdict/smoke this round (next attempt
  per brief).

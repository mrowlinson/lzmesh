# P1-ANSWERS — u6t SPEC-QUERY answers (ORACLE-ONLY probes, STAGE-6 VERIFY)

Owner: cleanroom-re (this session). Wall: STAGE-6 VERIFY/QUERY — oracle-harness
probes ONLY (`oq.py`: own ctypes dlopen of /usr/lib/libcompression.dylib).
NO port-source reads, NO port binaries, NO portrepo/impldec/implenc contact.
Reads: GAPLOG-u6t.md, tmp/queryprobe/* (prior), tmp/fuzzdec/round8/*,
SPECFINAL-v2.md (gap area only: S2.6/S3.2/S3.3/modes/footer). No commits.

Queries: SQ-u6t-1 (e00 REV-8 4th gate, R8R1-family) + SQ-u6t-2 (ZA-415 bulk).
Prior attempt storm-killed; this session RESUMED from checkpoint (all prior
res_* reused, 0 probes redone) and ran 19 more probe scripts (~15k decodes).

## TL;DR

- **Q1 ANSWERED.** 4th gate = lane-head **active-tag exactly-N rule** (+ L0
  structural fields). N=1 for the 51B family (6/8 REV rows incl R8R1);
  N=2 observed for 59B/75B shapes. General N-rule OPEN (p100: N=7!).
  All 8 REV rows individually explained (table below).
- **Q2 ANSWERED (bulk).** Bulk = **decode-through + port-overstrict**:
  (a) UNIFIED LENGTH rule `ds-4 <= L <= ALIGN32(ds)-4` (10/10 + 8/8
  predictions HIT) — port presumably requires exact; (b) rep-pre/payload
  DATA bytes are ranges/all-accept in Apple, presumably exact in port.
  **S3.3.d-skip as BULK mechanism FALSIFIED** (bulk decodes through;
  only 2 SAME-index rows, both USED-region dc=1 degenerate-payload).
  Narrow skip-iff-unused question UNTESTED (no natural shape) + LOW-VALUE.
- **UB/nondet: NONE.** Every probe deterministic; 0 crashes/timeouts.

## Q1 — SQ-u6t-1: the e00 REV-8 gate (R8R1-family)

Family: COMP, modes 0x4A (m1=2 lit-HUFFMAN, m2=1, m3=1, m4=0),
tc=1 lc=1 litc=ds dc=0, ib=4. 51B shape (6 rows): bo=11 fo=40,
L0=[11,21) 10B, L1..L7 2B each, index 5B. (59B: L0=11, lanes 3B;
75B: L0=13, lanes 5B.)

### Rule A1 — lane-head active-tag exactly-N (THE 4th gate)

Each lane-head byte Hk = first byte of Lk (k=1..7) carries a 2-bit tag
(Hk & 3). Apple ACCEPTS iff: **no head has tag 11**, and **exactly N
heads have tag in {01,10}** (rest tag 00), with N=1 for 51B shapes
(proven), N=2 for the observed 59B + 75B instances. Tag is HEAD-ONLY:
tails are pure data (L5[1]/L4[1] fixed to 5/3 values x full head sweep:
accept set INVARIANT, res_q1_joint).

Evidence (51B, s01-base unless noted):
- (L4,L5) low2 map (16 cells, res_q1_active): OK iff exactly one of
  the pair in {1,2} and other 0. Full 4x4 table in res file.
- no-active -> refused; two-active (4 combos) -> refused; swap-active
  (L4<->L5) -> ok; move-active to L1/L2/L3/L6/L7 -> ok (all DIFF out:
  tag position is DATA, not redundant check).
- second-active in ANY other lane (L1/L2/L3/L6/L7, 5 tests) -> refused.
- L0[4]-popcount rescue attempts (two-act+06, no-act+00, three-act+07)
  ALL refused -> count is INHERENT, not count-matched (res_q1_track).
- Per-base b27 sweeps (res_q1_ctx): L4[0] set = {00}-class when L5
  active, {01,10}-class when L5=00 (context = co-pair tag, proven by
  single-byte transplant +byte29=00 flipping 27=02 refused->ok).
- 59B s07p: actives {L1,L6} (L1[0]: 00 ref/01 ok/03 ref; L6[0] full
  sweep {01,10}; L2/L3/L4/L5/L7 full sweeps {00}) -> N=2.
- 75B s11: actives {L4,L7} (full sweeps all 7 heads) -> N=2.
- ~40 head-sweeps total: tag-11 NEVER accepted anywhere (hist[3]=0).

### Rule A2 — L0[4] (offset 15, 51B): bit2-triggered one-hot collapse

Let T = (any INACTIVE lane-head byte has bit 0x04 set; active head
exempt; HEAD bytes only, tails excluded). Then L0[4] MUST be:
- T=1: one-hot over bits 1..7 exactly ({02,04,08,10,20,40,80}, n=7).
- T=0: any even nonzero byte (n=127). Odd (bit0) ALWAYS refused;
  0x00 ALWAYS refused.
Evidence: Matrix2 (L2[0] x L0[4], 24 cells, res_q1_m2); L5-value
replication (res_q1_matrix); bit2-not-value-04 (0x44 ref / 0x40 ok,
res_final); any-head proof (L1-carrier, res_q1_matrix L5-section);
head-only proof (tail-bit2 -> LOOSE, res_trig2b); NATURAL-base confirm
(s02 L2[0]=00 -> all-even n=127, res_s02ctx).

### Rule A3 — L0[8] (offset 19, 51B): same T, lo-nibble sets

High nibble FREE. Low nibble MUST be in:
- T=1 (strict): {1,2,4,a,c} (n=80, full list res_q1_m2).
- T=0 (loose): {2,3,4,5,9,a,c} (n=112, full list res_s02ctx).
Nibbles {0,6,7,8,b,d,e,f} refused in BOTH. 0x00 refused always.
Evidence: s01 full sweep (n=80); s02 full sweep (n=112); key
discriminator (L2-transplant flips set, L0[6]-transplant does not,
res_L08key); any-head proof (L1-carrier STRICT, res_trig2);
head-only proof (res_trig2b).

### Rules A4/A5/A6 — remaining 51B L0 bytes (s01-context)

- A4: L0[0]@11 in {0x09, 0x91}, output-IDENTICAL pair (n=2).
- A5: L0[6]@17 one-hot-8 ({01,02,04,08,10,20,40,80}; bit0 ALLOWED
  here, unlike L0[4]); no tracking found (same set active@L5/L2).
- A6: L0[1,2,3,5,7]@12,13,14,16,18 EXACT 0x00 (n=1 each);
  L0[9]@20 FREE (n=256). (res_q1_L0.)

### Per-REV-row disposition (8/8 explained)

| row | shape | mutant effect | Apple gate that refuses |
|---|---|---|---|
| s01 swap@28 (R8R1) | 51B | L5[0] 02->00: 0 actives | A1 (N=1) |
| s02 swap@19 | 51B | L0[8] 02->00 (lo-nib 0) | A3 (both T-sets) |
| s04 swap@27 | 51B | L4 0200->0002: 0 actives | A1 |
| s09 swap@26 | 51B | L4-head 02->L3-tail: 0 actives | A1 |
| s15 bit233 | 51B | L5[0] 02->00: 0 actives (bits 279,314 proven benign singles) | A1 |
| s07-sp byte1@25 | 51B | L3[0]->0xd8 (tag 00) | A1 INFERRED: base active@L3 killed (s01-analog: active@L3 + d8 -> refused, res_final; L3=d8 with active elsewhere ACCEPTS per L3 sweep, forcing base-active@L3) |
| s07p swap@36 | 59B | L6[0] fd->00: 2->1 actives | A1 (N=2) |
| s11 bit433 | 75B | L7[0] a2->a0 (10->00): 2->1 actives (bits 238,500 benign) | A1 (N=2) |

### Q1 OPEN + fail-closed guidance for impl lane

- OPEN-1 (N-rule): N=1 (51B) / 2 (59B,75B) / **7 (p100 dense-period,
  ds=100 lanes 5/6B, 01-led 14B L0 — res_N2)**. N is NOT ds-gated
  (p100 ds=100 -> 7) NOR lane-len-gated (5B lanes -> 2 AND 7).
  p100's L0 regime differs (01-led, L0[4] EXACT 00 — res_N3), so
  N-rule research stays INSIDE the 09-led family; content/L0 key TBD.
- SAFE (no-valid-breakage) port rules closing 8/8: (i) tag-11 refuse
  (all heads); (ii) **shape-gated** N-check: (L0len==10,lanes 2B,
  dc==0)->N=1; (L0len==11,lanes 3B,dc==0)->N=2;
  (L0len==13,lanes 5B,dc==0)->N=2; SKIP other shapes (p100!);
  (iii) A2+A3 with T as defined (51B-shape-gated); (iv) A4-A6
  (51B-gated). Battery-gate on valids; A4-A6 mapped s01-context only
  (A2/A3 proven multi-context; A3's T proven, sets proven in 2 ctx).
- Closes-count check: (i) closes 0 alone (no mutant has 11-tag —
  still a TRUE Apple MUST); (ii) closes 7/8 (all but s02);
  (iii) closes s02. **8/8 with (ii)+(iii).**

## Q2 — SQ-u6t-2: ZA-415 bulk leniency

Census (parse-only, res_za_census; NOTE single-block labels for
"trailer" corrected below): 410/415 fo>bo (bo==fo only 5!);
m1=2: 391; sites = payload bulk + rep-pre + index (~30) +
footer[1] x1 + hdr[3] x1 (singletons: FLAG for impl).
"Trailer" sites = MULTI-BLOCK later blocks (8/8 checked multi-block,
res_za_probe) — same in-block mechanisms, not trailing-slack.

### Rule B1 — UNIFIED LENGTH (bo==fo REPEAT): ds-4 <= L <= ALIGN32(ds)-4

Length field L = u8 @11 when != 0xFF, else LE-u16 @12..13 (marker
@11==0xFF EXACT in extended form). Apple ACCEPTS iff
**ds-4 <= L <= ALIGN32(ds)-4**; output = first ds bytes (overshoot
CLAMPED, SAME-output). No undershoot, ever.
Evidence: 6/6 ds predictions HIT incl n=1 edge (ds=64: [60,60]) +
R8R2 (L=30 in [29,60]); extended closer 8/8 incl L=540 ok / 541 ref
(res_unified); n=258 last 1-byte form (L=0xFE max), n=259 shape
change (0xFF = extension marker, STRUCTURAL: repbytes[2]=FF);
n=520 discriminator (byte12 [04,1C], res_s33d). Token byte10:
(b10&0xE0)==0xC0 AND (b10&7)!=7 (28 vals, low bits else IGNORED
same-output; gate INDEPENDENT of L-range — joint res_q2_cap).
Run-byte independent (41/42/00/FF same ranges). ds-vs-litc
CONFOUNDED (litc 33->34 refused outright; recommend ds).
**Port direction: WIDEN to this range (closes R8R2 + overshoot kin).**

### Rule B2 — rep-pre/payload DATA are ranges, not points (bulk!)

Base-vs-mutant output compare (16 invertible single-site rows,
res_za_probe): **14 DIFF / 2 SAME** — bulk DECODES THROUGH
(port over-validates values Apple treats as data). Samples
(Apple accept set at site, res_za_sets):
- e09 rep-pre pos15: [03..09] contig (base AT floor).
- e01 rep-pre pos23: [00..27] contig (base INSIDE).
- e05 rep-pre pos15: {23,24,25,65} sparse-4.
- e01 bo==fo byte23: [05..1D] contig, ALL same-output (ignored!).
- e00 payload pos23 (L0 data): n=256 ALL-accept (port refuses >=1!).
- n=513 ext-run: @9 ALL; @10 28-set; @11 {FF}; @12 {FD,FE,FF}
  SAME-out; @13/14/15 EXACT (B1 mechanics).
**Port direction: DROP data-value exactness, keep STRUCTURAL checks
(tags/counts/sums).** Per-field (floor,cap) mapping is impl-lane
followup (sweep each ZA site-byte on its reconstructed base —
recipe in probe_za_sets.py).

### Rule B3 — index: validated (sum/pad/ib), NOT skipped

- ib=1 rows (dc=1 USED region): idx byte0 = 7 field bits + bit7 PAD:
  02 SAME / 7F REF (sum 7 > payload 1) / 80 SAME; mid-bytes of
  over-allocated idxs: 00/01/FF ALL SAME (pad); ib byte: 0->ref,
  FF->ref, low3 ignored (SAME). -> fields validated by
  **sum <= payload**, pads ignored, ib-range enforced (res_micro).
- s01 (dc=0, m1=2-Huffman): garbage index -> REFUSED; idx bit -> REF.
- 8 index-site ZA rows: 6 DIFF (layout applied!) + 2 SAME (BOTH
  ib=1 USED-region degenerate-1B-payload layout-independence,
  NONTRIVIAL swaps 01 00->00 01 — res_final/res_micro).
**S3.3.d verdict: as BULK mechanism FALSIFIED. Narrow
skip-iff-(dist==0 AND no-Huffman): UNTESTED — zero natural blobs
(scan 18 inputs x 4 algs, res_s33d) + forge needs Huffman->RAW
substream conversion (modes-grep done: S3.2/S2.6). LOW VALUE
(no valid input shapes it; mutant-only corner). Recipe left for
impl: mint dist0+noHuff+fo>bo, corrupt index, oracle verdict.**

### Q2 followups (impl-lane, oracle-allowed)

1. Per-field (floor,cap) sweep campaign (B2) — biggest ZA mass.
2. footer[1] x1 + hdr[3] x1 singletons — inspect individually.
3. S3.3.d forge (low value).
4. ds-vs-litc for B1 bound (confounded; recommend ds).

## UB / nondet

NONE. All oracle verdicts deterministic across re-runs (same bytes ->
same (ret,out)); 0 crashes, 0 timeouts, 0 ORACLE_BAD in ~15k new +
prior decodes. No fail-closed UB handling needed. Fail-closed notes
above are SHAPE-GATING (unknown-shape) recommendations, not UB.

## Files (tmp/queryprobe/, this session marked *)

- oq.py (prior bench, reused); R8R1-base.bin/R8R2-base.bin (prior).
- Prior res (reused, not redone): res_q1_lanes, res_q1_swapmap,
  res_q2_bytesweep (+probes), probe_rev8census/probe_q2_dssweep
  (RUN this session -> res_rev8census.txt, res_q2_dssweep.txt *).
- New probes+results (*): probe_rev_bases/res_rev_bases (6-base table),
  probe_q1_ctx/res_q1_ctx (per-base b27 + transplant + isolations),
  probe_q1_L0/res_q1_L0 (L0 sweeps + s11@15),
  probe_q1_active/res_q1_active (exactly-one matrix),
  probe_q2_cap/res_q2_cap (ALIGN32 6/6 + joints),
  probe_q1_track/res_q1_track (count-vs-inherent, s07p/s11 actives),
  probe_q1_joint/res_q1_joint (head-only joints, s11/s07p heads),
  probe_za_census/res_za_census (415 parse census),
  probe_q1_matrix/res_q1_matrix (L0[4] x active + couplings),
  probe_za_probe/res_za_probe (multiblock + SAME/DIFF + litc + n258+),
  probe_q1_m2/res_q1_m2 (Matrix2 + L0[8] full + s07p),
  probe_za_sets/res_za_sets (site sweeps + S3.3.d rows),
  probe_final/res_final (skip forges + ext-run + bit2),
  probe_micro/res_micro (ib=1 roles + byte13),
  probe_s33d/res_s33d (shape scan + ext-ALIGN),
  probe_unified/res_unified (8/8 closer),
  probe_N/res_N + probe_N2/res_N2 + probe_N3/res_N3 (N-rule),
  probe_s02ctx/res_s02ctx (ctx stability),
  probe_L08key/res_L08key (L0[8] key),
  probe_trig2/res_trig2 + probe_trig3/res_trig2b (trigger scope).

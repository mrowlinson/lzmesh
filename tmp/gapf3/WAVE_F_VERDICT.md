# WAVE F verdicts (43 cells)

L9-scan-T4 CLOSED: E09≡E05 byte-identical on L32-near24 (d=16=16);
  E09-L5 d=53 vs E05 d=37 (+16: +1 full-search helps SHORT only).
  L9-dynamic: no diff on L32-near (search adds nothing here).
lazy-internals CLOSED-data: encode-output write sites x20: E05≡E09
  (+0xd42c x1 first-sample + +0x34f8 x19 dominant). +0x34f8 SHARED with
  decode (B3: 6-7/60) — same helper region.
U4-otherP CLOSED: src-READ sites x8: E05: 2 (+0xb620 x4 + +0xb7b0 x4 even
  split); E00: 1 (+0x3500 x8, disjoint set). Read-watch OK 8/8.
D00 CLOSED: exact S2.7 bytes: 1B → `00 01 00 00 00 41 ff` (7B); empty → `ff`.
octet-backfill CLOSED: 8/8 mod-8 alignments take (Δd=8, Δ=99). No alignment
  effect on 6B/8B-hash findability.
Q-grids CLOSED-data: Q1a-L7-dense: 259/399=65% (Δd; NON-monotone L7>L9:
  block1 82%<97% monotone, block2 68%>51% late-INVERSION → F1
  lazy-preemption). Q1b-plus2rep: takes (Δ30, d+0, t+1 ✓✓✓ exact).
  Q2-L10-single: takes (d=11). COLD: byte-≡ x3 (c4/f1/cold).
take-trigger CLOSED: L9-single+fillers: E00 R-miss (literals-only);
  E01/E05/E09 C-take (d=11), ALL THREE byte-identical.
LOCALIZER CLOSED-behavioral: vector [1,1,1,1,1,0,0,1] (Δ_i =
  +23/+28/+29/+28/+27/0/0/+27; d 6→5 on kills of takers); killing-missed =
  clean-NOOP (byte-shape identical); per-query INDEPENDENT (Δ additive).
  reseed (new body): SAME vector (5,6 miss) → not context-bytes. swap
  (needles 0↔5): miss STAYS @pos5 → not needle-hash. shift (+512):
  misses follow INDEX (i=5,6 @9728/10752), ko5 clean-NOOP → RHYTHM
  TTTTTMMT (relative to q0), not absolute-zone (ko6 @10752 NO-OP kills
  zone). Suppression: ko4 (taker) → d6→7 +6B (enables another).
  Mechanism OPEN: skip-counter-after-5-takes? lazy-state? Next: 16q
  vector (period?) + spacing-varied (takes-vs-bytes rhythm?).
Running total: 219+43 = 262... recount: 84+19+42+33+45+43 = 266 cells.

# WAVE E verdicts (45 cells)

E01-parse CLOSED: find-parity L32-near (E01 d=16=16, block1 bytes-identical
  to E05; block2 ±11B no-lazy diff; totals 28355 vs 28343). E01 scratch
  +0x30/+0xC0 = 0/0 (lldb-confirmed hitret=1). E00 = input-derived magic
  (near24: 0x2def1f983f5a8 x2; qrun: 0x9090009000900/0x808080808080800);
  CRC32-excluded (0xb5ca0bde/0xc916ba33); INFERRED-weak: hash-table state.
  Regs x5=0xe01/x4≠0/x3=len ✓. Lesson: lldb step-over runs callee.
L5-take/decoy CLOSED-data: 1gap-L20x2: 0 takes (Δ=0); 3gap-L20x4: +1/d+1
  (Δ17). Density-enables; skip-over-head model (longer head → more inserts).
mod-pattern CLOSED-data: per8: 36B (t1/d1/L8); per64: 97B (t1/d1/L64);
  single-match shape. Q-run-asymmetry (t1/d0 literals): →F1.
eviction-fit CLOSED: s(gap) FLAT 100%: L32-NEW 40/40 @2K/8K/32K/128K
  (Δ≈1200, Δd=40); L64-REP 40/40 @100K/1M (Δ≈2440). Capacity-eviction
  REJECTED. L5: ~50% in-block1 (53/99, 37/73, 55/127+zone) + terminal-zone
  miss; 0% in-situ-late (4B-path LOAD SHUTOFF); fresh-takeable (inversion
  Δ=+171: hurt-takes flip fallback). R-HIDES-TAKES x5 (A3,E4,E4f2,E4f2b,
  E4f2c-take): kill-compare REQUIRES C; inverted-Δ = hurt signature.
HUF-matrix CLOSED-data: E01 all-HUF 0x492 (t500/d433, enc1295); E05 0x412
  (t804/d771, enc1437); E09 0x412 (t760/d736, enc1419). Modes NOT level-
  independent (E01 len-HUF vs RAW); takes E01<E09<E05 (E05 over-takes/hurt).
tie-full CLOSED-data: exact sb5-tie (D300+D400): Δ118, t+2/d+2 (query +
  head-head, both NEW). Break-direction OPEN-by-construction (identical
  needles ⟹ head-head confound; proof sketch logged).
Running total: 174+45 = 219 cells.

# Q18-REQUEST — corrected-shape probes for 3 held lifts (B-TAB / META-DEGENERATE / L1-only)

Wall: sibling ONLY (U34-Q17-APPLY + Q17-ANSWERS + U34-VERIFY-R1 + MAILBOX tail).
No LZMESH/ contact. No commits. All lanes inside tmp/queryprobe/q18/.
Rig: oq.py (dlopen Apple libcompression, black-box) — encode + parse_comp +
verdict + rerun-ident per vector. Runner: run_q18.py (this dir).
Budget: 30 encodes; plan 10 vecs x2 (initial + rerun-ident) = 20 + 4 rig-smoke
(oq.py self-test at introspect, e00/e01/e05/e09 one shot each) = 24. Headroom 6.

## WHY (ex U34-Q17-APPLY: 0 landed, all 3 lifts NO-GO)

- B-TAB: Q17 leg x gave ZERO-HUF shapes (m=0111/0101, bo==fo, empty lane
  region); leg y gave HUF (m=0222) but large-only (4096+, 162-795B outs) with
  NO lane bytes / ib / index / pad / meta-header filed; leg z gave 5B lane
  regions but no HUF-content decode. Needed: small-HUF oracle bytes incl. a
  B-TAB-listed lane (L in {7,9,10}) + L00-path discriminator + lastL def.
- META-DEGENERATE: Q17 had NO nz=1 vectors. Needed: degenerate-meta oracle
  bytes pinning dummy pick + two-1-bit-code shape.
- L1-only: Q17 ran alg 0xE01 on ALL legs -> zero L5/L9 bytes BY CONSTRUCTION.
  Needed: L5/L9 oracle bytes (h1-class + e5-class at L5/L9, dense-VIS case).

## Corrected shapes Q18 files (per vector)

FULL in_hex + out_hex in res_q18_{a,b,c}.json (no head/tail truncation; all
outs expected small) + parse_comp dict (modes/m1-m4/tc/lc/litc/dc/bo/fo +
ib/idx_size when lane region nonempty) + lane_hex = OUT[bo:fo] + verdict +
rt_ok + rerun_ident + sha256. Listed-lane / L00 / lastL / dummy-pick /
1-bit-code / h1-e5-class decodes ride parent-side from filed bytes; Q18's
correction is PRODUCING the shapes + filing the lane bytes Q17 omitted.

## Input recipes (exact; full hex filed per vector)

- Cext(n): Q17-C reconstructed EXACT in-lane with ZERO encodes
  (verdict-decode of in-wall filed z1 OUT hex): C[0:77] = 01..07 x11,
  C[77:114] = 08..2c, C[i>=114] = ((i-114)%44)+1. n<=509 bytes are EXACT
  Q17-C (parent-verifiable vs x/z legs); n>509 continues the same T44 phase
  (flagged extension; tail-check C[505:509]=28/29/2a/2b + C[509]=2c===phase).
- VIS(n) = bytes (i%95)+0x20 (dense visible 0x20..0x7e tiling; GUESS for the
  dense-VIS case — SPEC/pack9 walled — labeled, not asserted).
- Runs: b1 = 0x2a x64 (u=1), b2 = 0x00 x128 (u=1 zero-run), b3 = AB x64
  (128B, u=2 near-degenerate control).

## Legs (10 vectors)

- (a) B-TAB small-HUF hunt, alg E01: a1=Cext(256), a2=Cext(510) plain
  (vs Q17 z1/z2 tail/head flips), a3=Cext(1024), a4=Cext(2048). Hunts the
  smallest HUF-shape (m=0222-class or any fo>bo lane region) between the
  x-scale (<=50, no HUF) and y-scale (4096+, HUF).
- (b) META-DEGENERATE, alg E01: b1, b2, b3 (above). nz=1 hunt + u=2 control.
- (c) L5/L9 alg sweep, dense inputs: c1=Cext(1024) E05, c2=Cext(1024) E09,
  c3=VIS(1024) E05. Cross-alg control = a3 (same bytes, E01). e05->L5 /
  e09->L9 mapping is the working hypothesis (names only); bytes decide.

## Follow-up leg (d) (adaptive, within budget)

- d1 = Cext(3072) E01: leg-a shapes saturated (256..2048 all m=0100/5B-lane,
  parse-frozen from 510 up); d1 hunts the m=0222 threshold below y4096.
- d2 = Cext(4096) E05: c1/c2 byte-identical to E01 at 1024-scale; d2 tests
  alg-divergence at y-scale (vs Q17 y4096 E01) for L5/L9 candidacy.
- Cost +4 (2 vecs x2) -> 28/30 incl. smoke. Headroom 2.

## Follow-up leg (e) (adaptive, spends remaining budget)

- e1 = Cext(128) x32 (4096B) E01: d2 (Cext4096, 80B/0100) vs y4096 (CT4096,
  162B/0222) proves shape is PATTERN-driven (same n/u, different bytes).
  y-leg tc ~= n/128 (32/32/38/510/514) predicts CT tiles a 128B unit ->
  e1 predicts y4096-BYTE-IDENT (sha 673f193f...). HIT = CT recipe recovered
  + first FULL 0222 filing (lane_hex + ib + idx_size, the filing Q17
  omitted); MISS kills the tile128 theory cleanly.
- Cost +2 (1 vec x2) -> 30/30 incl. smoke. Headroom 0.

## Gaps NOT probed (owed, out-of-wall defs)

- VIS-triple floor pin 3-vs-4 (needs token-level ml decode; soundness debt on
  landed CERT-COMP stays open; landed code untouched).
- Above-cap n>65536; odd-n parity; F3/F4; tc14; gap-i proper; u34-bar-gate /
  H3 / BODY / L106 (parent-owed definitions).

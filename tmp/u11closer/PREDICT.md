# U11CLOSER predictions deck — COMMITTED BEFORE PROBES (2026-09-17 ~00:26 UTC)

U11 = Q1F5E hash-const cross-build byte-identity. Verdict carriers: VALUES (static
const bytes Pal==Msh) + MECHANISM (host dynamic replay + hb-step boundaries)
+ HOLDS-ALL-LEGS (byte-identity × 3 legs + MOK). B270 absent → 3 legs:
L0 host27-26A428, L1 sim27-24A434, L2 Pal26.5-23F77.

## P-STATIC (Pal file + host TEXT)

P-S1 Pal dylib: size 961088B, sha 5b66dd28…f7d54e, `nm -a`=621, t≈431, s≈101,
  __text 371132, __const 485569, __cstring 311. (priors: 03-appx + Q1FINDER5.md)
P-S2 Pal TEXT pal_encode_buffer hash site: 64-bit mul immediates reconstruct to
  C1=0x995d97cb4c1db100, C2=0x97cb4c1db1000000; 32-bit site → C3=0x3779b100.
  Same values in host Msh TEXT (lldb dis at encode+1072 region).
P-S3 Pal rep_distance triple: 16B each, prefixes 00 11 12… / 00 05 06… / 00 09 0a…
  Host live bytes exact-equal (replay q5-repbytes).

## P-HOST-DYNAMIC (lldb, own harness, relocate per boot via __TEXT base)

P-H1 24 fresh words (inputs/h1cal.bin N=2000 L5 hb=15, pos1..24, seed31
  e9aff00645f312820695c347f91cda27b9a93cc5b025a05f0d57465df99ece):
  x28=pos, x13=h1, x14=h2, ALL 24 EXACT, 0 mismatch:
  p=1 w=8212f34506f0afe9 h1=25643 h2=29190
  p=2 w=068212f34506f0af h1=5145 h2=5086
  p=3 w=95068212f34506f0 h1=14376 h2=7089
  p=4 w=c395068212f34506 h1=18644 h2=18804
  p=5 w=47c395068212f345 h1=31996 h2=15234
  p=6 w=f947c395068212f3 h1=465 h2=24518
  p=7 w=1cf947c395068212 h1=18615 h2=26196
  p=8 w=da1cf947c3950682 h1=20580 h2=28048
  p=9 w=27da1cf947c39506 h1=2783 h2=8418
  p=10 w=b927da1cf947c395 h1=31678 h2=18137
  p=11 w=a9b927da1cf947c3 h1=29786 h2=538
  p=12 w=3ca9b927da1cf947 h1=6283 h2=13490
  p=13 w=c53ca9b927da1cf9 h1=24020 h2=4264
  p=14 w=b0c53ca9b927da1c h1=30407 h2=20414
  p=15 w=25b0c53ca9b927da h1=4499 h2=10626
  p=16 w=a025b0c53ca9b927 h1=13892 h2=14855
  p=17 w=5fa025b0c53ca9b9 h1=28935 h2=9130
  p=18 w=0d5fa025b0c53ca9 h1=6 h2=13898
  p=19 w=570d5fa025b0c53c h1=9440 h2=8731
  p=20 w=46570d5fa025b0c5 h1=8875 h2=26840
  p=21 w=5d46570d5fa025b0 h1=20768 h2=10497
  p=22 w=f95d46570d5fa025 h1=19736 h2=29691
  p=23 w=9ef95d46570d5fa0 h1=4663 h2=21883
  p=24 w=ce9ef95d46570d5f h1=20132 h2=30821
P-H2 stride (unique-filler 3KB cal cell, 8B-uniqueness audited pre-probe):
  visits 1..255 consecutive; first gap ∈ {255→257 (skip 256), 256→258 (skip 257)}.
P-H3 hash-site disassembly (host, text+45952=encode entry, +1072=hash site):
  mul-const immediates = C1/C2 bytes; site shape matches Pal modulo regs/addrs.

## P-XBLD (black-box, every B-cell)

P-X0 smoke/info identical all legs: empty→`ff`; A→`00 01 00 00 00 41 ff`;
  AB→`00 02 00 00 00 41 42 ff`; scratch E00 323468 / E01 1372044 / E05 1388428 /
  E09 8728460, dec 65536; selectors E00/E01/E05/E09 accept, rest ret0.
P-X1 EVERY B-cell: sha256(L0)==sha256(L1)==sha256(L2); S2.8 walk ok (sum==N,
  FF-final, trailing 0); decode MOK 3×3 (each enc × each leg → memcmp input).
P-X2 determinism: 1M textlike L5 3×/leg → 1 distinct sha per leg + cross-leg equal.

## P-HBSTEP (hb=min(cap,floor(log2(N+1))+5); caps L5=18 L9=21)

hb table (model): L5: N≥8191→18 saturated. L9: 8190→17,8191→18,16382→18,
16383→19,32766→19,32767→20,65534→20,65535→21,65536→21.
P-HB1 L5-NEGATIVE (strong): NO first-split flip at (16382,16383),(32766,32767),
  (65534,65535) on ANY leg; dense scan 8191..69631 step2048 prefix-shared
  carrier → first-split CONSTANT all legs.
P-HB2 L9: flips ALLOWED at (8190,8191),(16382,16383),(32766,32767),(65534,65535);
  verdict carrier = flip-SET identical across legs (same pairs flip L0/L1/L2).
  Expect (32766,32767) flips (XBLD3 replay, analogous carrier). Small pairs may
  be single-block → OBSERVABILITY-RESIDUAL, not mechanism failure.

## P-BLIND (TAKE/SKIP/RAW; detector = Δsize vs no-island control + blk count)

Thresholds: TAKE Δ≤-40B; SKIP |Δ|≤8B; RAW = single raw block.
P-B1 S(d64,L64) P∈{1K,5K,10K,21K}: zeros 4/4 TAKE, period4 4/4 TAKE (all legs).
P-B2 rand single-island 4 cells: ≥3/4 RAW-or-no-take (RAWFB regularity).
P-B3 stride gap cells (gap G from P-H2, confirmed host-first): island@G → SKIP
  (|Δ|≤8B); island@G±visited-neighbor → TAKE (Δ≤-40B); all legs. Byte-identity
  blind regardless of behavior outcome.
P-B4 ext near/far pairs ×3: monotone TAKE-near/SKIP-far; boundary gap-value
  IDENTICAL all legs. Exact-reach rule = PREDICT-RESIDUAL if MD-insufficient.

## P-RESIDUALS (declared in advance, non-verdict)

R-EXT-RULE exact j-reach arithmetic; R-SUB16K small-boundary observability;
R-C3-SITE if 32-bit hash site not isolable in session budget.

## Stop rules

Forbidden contact (any read outside READ-ALLOW) → STOP + report, no writes.
Devices: dedicated u11-270/u11-265 only, deleted at end. No commits.

# Q19-REQUEST — HUF-byte production probes for B-TAB + u35-gate (L1-only)

Wall: sibling ONLY (U34-Q18-APPLY + Q18-ANSWERS + Q17/Q16/Q15/Q11-ANSWERS +
run_q11.py/run_q17.py recipes + MAILBOX tail). No LZMESH/ contact. No commits.
Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. KEY RULE (kept): every leg files INPUT bytes
alongside OUTPUT (full hex in res_q19_{h,s,l,b}.json; recipe-notation
in-text for 510B+ inputs, full out_hex in-text for ALL vecs).

## APPLY-miss needs (ex U34-Q18-APPLY, 0 landed WHY)

- B-TAB: small-HUF oracle bytes incl. B-TAB-listed lane (L in {7,9,10}) +
  L00-path discriminator + lastL def. Q18 filed ZERO HUF bytes (13/13
  HUF-free: m=0100/1110/0111/0101/0000, no '2' digit anywhere).
- L1-only (u35 gate): h1-class + e5-class oracle bytes at L5/L9.
  Q18: E05/E09 byte-identical to E01 on dense-smooth inputs (falsified
  name-hypothesis there); zero h1-class-at-L5/L9 bytes.
- META-DEGENERATE: CONFIRMED-DECLINE, no probe needed.

## HUF-forcing shapes (prior goldens, in-wall recipes)

- CT(n) = C tiled (run_q17.py: C=[01..07]x10 ++ [01..2C]x10, n=510 u=44;
  CT(n)=(C*ceil)[:n]). Q17 y4096 CT E01: m=0222 tok/len/dist-HUF, 162B.
  Q18 smooth-Cext froze at m=0100 (no seams); CT seams every 510B force HUF.
- h1 = SHUF(C,seed=7) (run_q11.py xorshift32+Fisher-Yates). Q15 leg-q E01:
  m=2100 lit-HUF, 402B, n=510 u=44, ib=6. SMALL HUF.
- h4 = stride(C,37) (run_q11.py). Q11: m=2221 multi-HUF, n=510, ib=6.
  SMALL multi-HUF.
- j-runs (run_q11.py runs()+shuf7): j1 n=255 m=2110 ib=5; j2 n=1020
  m=2100 ib=7; j3 n=2040 m=2100 ib=8. ib tracks litc~=n (255->5,
  ~500->6, 1018->7, 2040->8). Extrapolate: j4 n=4080 -> ib=9?,
  j5 n=8160 -> ib=10? = B-TAB-listed lanes {7,9,10} hunt (j2 covers 7).

## Legs (13 vecs x2 = 26 encodes + 2 smoke = 28/30, headroom 2)

- Leg h (E01 HUF re-file + small, 5): H-y4096 CT(4096); H-h1 SHUF(C,7);
  H-h4 stride(C,37); H-j1 runs255-shuf7; H-j2 runs1020-shuf7.
  Re-files y4096/h1 WITH lane_hex+ib+idx (Q17 omitted lane_hex; Q15
  filed ib but no lane_hex). j2 = ib=7 listed-lane candidate.
- Leg s (small-0222 scale hunt E01, 2): S-ct1024 CT(1024); S-ct2048
  CT(2048). Finds 0222 onset scale (2 vs 4 vs 8 C-copies).
- Leg l (L5/L9 HUF, 4): L-h1e05 SHUF(C,7)@E05; L-h1e09 @E09;
  L-y4096e05 CT(4096)@E05; L-y4096e09 @E09. h1-class + 0222-class
  at L5/L9 (L1-only lift bytes).
- Leg b (ib sweep E01, 2): B-j4 runs4080-shuf7 (ib=9?); B-j5
  runs8160-shuf7 (ib=10?). B-TAB-listed lanes {9,10} hunt.
- Headroom 2 = 1 vec x2 follow-up (e.g. S-ct1536 threshold split,
  or B-j6 if ib misses).

## Per-vector filing (every HUF vec)

out_hex full in-text + JSON; lane_hex = out[bo:fo] + ib + idx_size
from parse_comp; verdict rt-ok; rerun-ident; sha256. L00/lastL +
listed-lane decode ride parent-side from filed lane bytes.

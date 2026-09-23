# WAVE C predictions (committed pre-run)

C1 T4-rare (4 cells): 100 distinct L5 far-field; take-all/kill-all/half1/half2.
  P-C1: total takes ≈ 9 (9% rate); halves ≈ 4/5 ±3 (no half-bias).
C2 B-trigger (4 cells): B2m-carrier prefix, n ∈ {16726,16825,16827,16926}
  (ds1=16826 boundary). P-C2: nblocks 1,1,2,2; block1 (bo/fo/counts)
  identical across all 4 (causal prefix); flip between 16825 and 16827.
C3 index-deriv (3 cells): ACGT-4K (HUFFMAN-heavy) / Q-run-4K (empty-bs) /
  mixed half-half. Parse index from own .lz: ib=last>>3, isize formula,
  lane fields. P-C3: ib∈[1,23] + formula holds on (1),(3); region=0 on (2);
  ib = floor(log2(maxlane))+1 on (1),(3).
C4 D-A (3 cells): (1) bb A2m-near clone d=16; (2) lldb scratch+0 re-arm x8
  on A2m-near input → ≥1 __text site; (3) lldb same on Q-carrier (d=0) →
  0 hits (control PASS).
C5 L8 (2 scan-cells): 0xE00..0xE0F scan ×2 inputs. P-C5: only E00/E01/E05/
  E09 nonzero (02-S5.7.a); E08 = 0 (no anomaly).
C6 d64-gap1 (2 cells): L32+1gap+L31 @D64 + 10 filler L64; take+kill.
  P-C6: Δ∈[40,60]; halves same-D → rep (t+2, d+1).
All bb cells MOK=1 term=1.

# web-m1priors1 (public sources only; cleanroom-safe)

- L1D 128KB 3-cycle, L2 12MB, 3.2GHz P-core: AnandTech M1 Max review
  ("still a 3.2GHz peak core with 128KB of L1D at 3 cycles load-load
  latencies, and a 12MB L2 cache").
- L2 ~15-18 cycles, DRAM ~96ns class, mispredict ~13-14 cycles: community
  M1 reference card citing 7-cpu.com measured tables (secondary).
- L2-miss covered by ROB (~80c window); L2 ~15c, system cache ~90c (~28ns
  @3.2GHz): AArch64-Explore M1 Explainer (Maynard Handley).
- L1 lines 64B, L2 lines 128B: Augury paper (FPSG UIUC, measured).
- hw.cachelinesize 128 (coherency granule), page 16KB: M1 sysctl reports.
- SLC 8MB M1 (exclusive to CPU L1/L2): EXAM arXiv 2504.13385 summary.
usage: footprint-tiers.tsv level costs + BP cost 15c x 0.31ns corroboration.

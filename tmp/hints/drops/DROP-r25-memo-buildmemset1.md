# DROP-r25-memo-buildmemset1 (build-remainder: tab-zero loop survives -S both arms; memset FRESH ticket, P8-T2-class)

lane: r25-memo | base 7b4e78291. rig: dec -S base+PGO + llvm-cov hot lines (NVME waves/r25-memo/{asm,cov}/). proactive (tL5d build-2 seed).

## remainder split (u6h_build cov lines, L9 train)

- tab-zero loop L1235-1236: 110K/109K (~45% of build line-mass). scatter fill L1302-1304: 119K/109K (~50%). passes (B1's fuse zone): 27.9K each (~5%).
- B1 (banked) fuses the 5%. remainder part 2 = tab-zero + scatter.

## ticket: tab-zero memset (FRESH)

- -S: NO memset call either arm (0 bl memset); loop survives (b.ne/b.lo present). compiler does NOT memset-ize it (tab_n runtime-variable 32/1024).
- change: `for (i=0; i<tab_n; i++) tab[i]=0` -> `memset(tab, 0, tab_n * sizeof *tab)`. bytes trivially identical (zero-fill). 2KB (maxlen 10) + 64B (maxlen 5) sizes.
- precedent: P8-T2 (table-init fills -> memset-class, SHIPPED, +8.3% attributed enc-e01). decode-side analog never tried here.
- DISTINGUISHED from YF-MEMSET kill (R16, 0.0% no-op asm-KILLED): that memset was asm-proven-redundant (compiler already did it); THIS loop is asm-proven-PRESENT. different instance, live.
- price: tab-zero ~45% of build mass x build ~13% cell (R24 profile) ~= 5-6% mass; memset 2-4x loop on 2KB -> PLAUSIBLY >=0.3% (needs Air; mass != time).
- gates: bytes IDENT (zero-fill trivially) + stack (code+PGO) with isolation (B1P2 pattern) + 0-slower incl decode L0 cells.

## remainder-hard: scatter fill (119K)

- strided rev/step writes, pattern-dependent, memory-bound. no memset analog. micro only (rev cost? step stride?). unpriced; hunter's call after memset.

## consumes

- dec-base/pgo.s + cov u6h_build lines + LANE-R24-TL5D (B1 banked, profile build 13%) + P8 T2 precedent + R16 YF-MEMSET kill (distinguished).

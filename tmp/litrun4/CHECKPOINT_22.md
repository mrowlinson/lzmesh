# CHECKPOINT 22 — cells 21-22 (container 65517/65518)
cells 22 total. ACCEPT 7. REJECT 13. FORGE-FAIL 3.
- R65517 ds65536 ret0 REJECT sha-bin 239868418d84e7ebb2a8bc40919b2e2187421c54e05811a23b07f6c93b5d8f09 (match) walk hdr0100000100ffffffff ftr000002000500eeff0100 (fo65535 max) walkOK.
- R65518 FORGE-FAIL bo65536>65535 (litc65519 holds, fo+bo overflow). no bin. exit2. matches L3.
container ceiling confirmed: max FORGE R65517 (REJECT true decoder) / first FORGE-FAIL R65518. grid 65535/65536 beyond container (litc+fo overflow).
all cells done. next: LITRUN4.md.

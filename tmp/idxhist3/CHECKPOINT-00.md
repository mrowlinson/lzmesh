idxhist3 init 2026-09-16T22:09:59Z
CP1 harness matches IDXHIST2 addrs/scratch dec_scratch=65536 enc_scratch=1388428 enc=0x1963549d8 dec=0x1963095a4
CP2 triple PCs confirmed tiny2 A_T3=13 A_T2=10(excl 8,10,13) B_c15=1(16,blocked)
rebuild ok
CP3 sweep 1..17 per-file done: B_T3 live 1..15, T2 live 1..7, 16/17 blocked; A zero on sweep
CP4 rebuild ok addrs stable; sel walks 32/32 clean
CP5 selC 16runs: E00 all-zero; E01/05/09 B_c15=4(64:4) B_T3=0; A_T3=0(all>15)
CP6 done: sweep+Bzero+symmetry complete, IDXHIST3 final
CP7 stray full-10 loop killed pre-write; 8 B-only files verified intact (only=B, all-zero, logs match)

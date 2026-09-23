# XBLD3 ROW1 checkpoint — Q1F5E hash consts (CR-948-U11 replay)

Cells: 30 run_cell + R1C4 determinism + R1C5 scratch + prefix analysis. ALL legs agree everywhere.

## Byte-identity (GAP-03 core ask)
- R1C1: totals {16382,16383,16384,32766,32767,32768,65534,65535,65536} textlike-seed7 × L5+L9 = 18 cells. Every cell SAME_L0_L1 + SAME_L0_L2, MOK 7/7, walks exact.
- R1C2: totals {2047,2048,4095,4096,8191,8192} prefix_tail-forcer × L9 (6) + {4095,4096} × L5 (2) = 8 cells. All SAME/MOK7. NOTE: forcer yielded single COMP block (enc 1176B) at all totals → sub-16K hb steps unobservable w/ this carrier (enc « 16K budget). Byte-identity still holds.
- R1C3: 2M (44 blks) + 4M (86 blks) alpha32-seed11 L9 = 2 cells. SAME/MOK7. Leading splits identical (13534,26063,50057,...); 1365639/1375543 leading bytes common → flat across 2M→4M (clamp-21 consistent).
- R1C4: 1M textlike: L0 10× identical (ret 193844, distinct_sha 1); L1/L2 3× identical; cross-leg sha 5b99f2bb... all 5 sampled files.
- R1C5: 256K: null==explicit per leg (ret 49077); all 6 files sha 471f2b4b...
- Selector sweep (smoke 1024B): E00=584 E01=366 E05=340 E09=339 accepted; E02/E0F ret0/scratch0 — identical incl scratch sizes (E00 323468, E01 1372044, E05 1388428, E09 8728460; dec 65536) on all 3 legs.

## Step-shape analysis (bonus; TERMINAL-OPEN stays open)
- L5: block1 byte-identical across 32766/7 + 65534/5 (5596B) → no hb effect at L5 (E05 no-dependence consistent).
- L9: 32766→32767 block1 DIFFERS (ds 29121→29128, 5596→5595B) → step visible. 65534→65535 block1 identical (5595B) → no step on this carrier (table growth w/o missed matches = unobservable). Single-block 16382/3 pair confounded by whole-block Huffman table (body diff@8 both levels — not hb evidence).
- Verdict for CR-948-U11: holds-host/sim/Pal on every replayed byte-identity cell. Hash-const VALUES + step-shape mechanism remain TERMINAL-OPEN (owner lane; needs lldb table-size capture, not black-box).

## Transcripts
logs/R1C1-*.log (18) logs/R1C2-*.log (8) logs/R1C3-*.log (2) logs/R1C4-determinism.log logs/R1C5-scratch.log logs/R1C1-prefix-analysis.log logs/PILOT-smoke.log

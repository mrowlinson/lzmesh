# XBLD3 ROW2 checkpoint — T1SRCE/C9SBE (CR-990/982 replay)

Cells: 7 run_cell. All SAME_L0_L1 + SAME_L0_L2, MOK 7/7, walks exact.

## Cells
- R2C1-a16 (alpha16 1M L5): 29 blks; splits 9888,19137,36945,37612,37963,...→~39K steady. All-HUFFMAN footers (flags 0x0492); max tok 9158 len 1027 dist 9083 lit 8354.
- R2C1-a256 (alpha256 1M L5): 1 blk tags=raw ds=1048576 (step-4 whole-input fallback). SAME all legs.
- R2C2-lit (textlike 100K): 3 blks 29316,60112,12972.
- R2C2-match (period64 100K): 1 blk comp ds=102400.
- R2C2-mix (51.2K lit + 51.2K per): 2 blks 29316,73084. First split 29316 == lit-only → prefix-causal.
- R2C3-2M-L5/L9 (alpha128 2M): 35 blks; splits 16385,32768,62448×N — textbook budget double+cap. L5/L9 splits IDENTICAL. Literals-only blocks (tok≤3 len≤15 dist≤2, modes [2,1,0,0]).

## Rule verdicts (labels per GAPTABLE; CR text unread)
- TEST2/INIT budget progression: holds-host/sim/Pal (splits byte-identical all legs, all carriers).
- +9 spend / INIT-RECOMP stop: holds-host/sim/Pal (split positions identical). Cap-fail side (tok/len ≥0x4000) NOT observed: max tok 9158, max len 1027 → fail-side hunt remains P2 (GAP-07 B1) residual.
- CUTHEAD per-block COMP-vs-RAW: holds (tag seqs identical; only RAW observed = whole-input step-4 fallback on a256).
- end-gate (walk exact + MOK): holds all cells (sum==input, FF final, trailing 0).

## Transcripts
logs/R2C1-*.log logs/R2C2-*.log logs/R2C3-*.log + foot.py dumps above.

# AMORTCOST checkpoint 3 — (b) 4 cells done
- S0 d4095 TAKE c7/21/4f dist1 4095 lanes6B enc42v37 gain-5; S0 d4096 SKIP c7 REP dist0 EMPTY enc37=37 gain0 (replicates A N0)
- S16 d4095 TAKE tok50v49 len24v25 lit45v48 dist18v17 modes litRAW tokHUF lenRAW distRAW region42v39 ib4 enc149=149 gain0. dist probe ends 4e, ctrl ends 12. cost fully amortized 5->0 yet still TAKE.
- S16 d4096 SKIP tok49=49 len25=25 lit48=48 dist17=17 region39=39 enc149=149 gain0. dist identical, lit holds 2nd P. no flip despite 17 suffixes sharing + zero marginal cost.
- tokens HUFFMAN in S16 (counts+dist+size prove verdict). single COMP block all.
- next: (c) 50x identical

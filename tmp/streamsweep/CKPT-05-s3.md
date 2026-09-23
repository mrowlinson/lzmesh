# CKPT-05 s3 partial (57 cells, crash at end)
- LZMESH init 8/8 -1 NULL (E00/E01/E05/E09 x enc/dec). destroy after-fail -1.
- 9 dispatcher ids init 9/9 ret0, destroy 9/9 ret0. gss: 0100 295228, 0205 136, 0306 0, 0801 2257368, 0802 1637848, 0891 2157368, 0900 0, 0901 0, 0B02 0. valid 1 except 0B02 0.
- dec init 0100/0801/0900 all 0.
- rej 5/5 -1 (E02,D05,000,FFFF,E05).
- ges/gds E00-E09 0/0 all. controls: 0100 295228/295228, 0205 0/459080, 0801 2257368/1620288, 0900 1048832/524544, 0306 0/0, 0B02 0/0. note ges=0 not decisive (0205-enc,0306,0B02 init ok).
- reinit fresh E05 -1, 0801 0. live 0801->E05 -1, state unchanged.
- initbuf E05 -1, 0801 need2257368 ret0.
- crash: destroy on initbuf-provided state (0x104320000 static) -> missing tail. fix s4: skip destroy for initbuf.

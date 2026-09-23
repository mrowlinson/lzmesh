# CHECKPOINT q1finder5 — hash section CLOSED
- consts C1=0x995d97cb4c1db100 C2=0x97cb4c1db1000000 C3=0x3779b100, hb=min(cap,floor(log2(N+1))+5), h1/h2>>=(64-hb), h3>>=20
- hash-exact: 3044/3044 fresh words (cal) + T02/S00/D01/P02/S04 probes all exact; lldb x13=120850 x14=34378 recomputed exact from word 0x244932249
- stride 1+((p-1)>>8): EXACT 1034/1034 (T02,S00), prefix-exact to island match (D01 692, cal 523, P02 481)
- insert-at-visited single-head confirmed; ext1..7 max7 confirmed (D01 ext7 from 2007 head1943 ml57; P02 ext7-capped 811->804 SKIP)
- site: host msh_encode_buffer 0x19630eb40 (__text+45952), hash site +1072 = 0x19630ef70, 24B exact
- blind take/skip round5: 13/13 observable of 20 fresh (TAKE 10/10 incl T09 S(d64,L64); SKIP 3/3; 7 RAW all pred-SKIP, S04 probed MISS-empty)
- r3 post-hoc strict: 15/15
- logs: q5-predict*.log q5-verify*.log q5-cal.log q5-d01/d03/h01/s00/t02/p02/s04.log + addr logs
- next: U5 (N-effect, split sweep, spend-site), U8 (huffman verify, LUT, steady-state), U11 (rep bytes host + terminal)

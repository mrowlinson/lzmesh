# CKPT-00 — idxhist4 start
- role: trigger-formalizer, A-vs-B + 16/17-block + T2 table + port rule
- reads done: KICKOFF, 03 full (1-1200), 10 one-window (133-298), 02 (1-1001), IDXHIST3 full
- forbids honored: no search on LZMESH docs, no second 10 window, no sibling src, no commits
- writes: tmp/idxhist4 only
- take from IDXHIST3: B 1..15 live T3/T1, T2 1..7, 16/17 blocked, A zero on pure-periodic, B period-locked 1/file, PCs file+rt, slide 0x4bbc000, base rt 0x196303000 file 0x191747000, enc 0x1963549d8 dec 0x1963095a4, scratch 65536/1388428, msh_decode 0x19630dbe0/0x191751be0 sz 0xe48
- plan: build own dlopen harness + own lldb hist driver, corpora own, cells (a)-(d), 1 disasm session max, bound loops, kill strays
- next: write harness src

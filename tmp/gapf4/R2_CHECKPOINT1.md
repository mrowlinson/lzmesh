# R2 CK1 — harness+parser+smoke+pilot (gapf4-RELAUNCH)
- Deck PREDICTIONS.md sha87a207de committed 02:48:44Z BEFORE probes. Pred-before-meas holds.
- Own gapf4_probe.c (dlopen, no -lcompression link) built ok. Scratch E05 1388428/65536, E09 8728460/65536 match.
- Own gapf4_gen.py (zeros-sea Ln7 + short, Q[6]=0 bridge iff gap>=7, G[0]!=Q[0], tail 0x58 + 4 zeros, p-1 0x59 backext break) smoke ok.
- Own gapf4_parse.py (walk/footer/byte_region/suffix lanes/tokens/dists, RAW/REPEAT only, Huffman=>INVALID) smoke ok.
- Own guess_cost.py (H0/H1/H3/H4/H5/H6/H7) smoke ok.
- Pilot B11 (N1000 F8184 Lf10 L5): SKIP dist8184 len9, MOK1, H0 HIT (8>7 T). Kills H5 (8>8 F) if holds. Extra (7184,6) near-far short, ignored (dist not target). Single block, modes [0,0,0,1], dc2, ib2.
- Pilot B09 (cur7@5000 next5@10 L5): TAKE dist5000 len7, MOK1, H0 HIT (-8>-4 F STAY). Extra (4990,5) near-far, ignored. Single block, modes RAWx4, dc2.
- Fix: dist_suffixes KeyError lanes (wrong key) fixed. Finder takes LAST matching new (intended last, extras earlier).
- Next: full 72+ cells (A L9 1-2MB + B L5 small). No prior tmp/gapf4 files read (CHECKPOINT1/2, sbtable.py untouched, not mine).

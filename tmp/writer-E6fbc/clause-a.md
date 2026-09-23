
### Gap07B9 evidence (G07B9E)
CR-1219 gap07b9 design: predictor H1-H8 + freeze chain + 76 cells. [MEASURED]
- model FINDER-SCRATCH-1 H1-H8 in predictor.py (own disposable code, NOT Stage-6 port). Apple cross-check via own dlopen harness (harness.c, no -lcompression).
- H1 three last-wins tables 6B/4B/3B FNV-hash & mask (hash placeholder). H2 hash_bits=min(18,floor(log2(n+1))+5) @E05 (S5.7d). H3 insert-at-visited. H4 SP1 odd-take skips end-pos insert.
- H5 new-dist iff L>=9; rep iff L>=2 rep-first. H6 lazy (rep/backext<=7/len>39 immediate; p+1 margin 4, p+2 margin 8). H7 budget 0x4000 doubling cap 0xf3f0; spend lit+lenbytes+1(+5 new); per-literal spend (WRONG F3). H8 COMP iff matchbytes/raw>0.15 and raw>=22.
- freeze main PREDICTIONS.md deck-sha 3cfee656017fe090b2347b739745702ae5fb1feccc1fdcf96d8a8057deb5bb47 frozen 2026-09-17T04:17:52Z; first Apple contact logs/validate_0418.log 04:17:58Z (after freeze).
- freeze addendum PREDICTIONS-ADDENDUM.md sha cc021ce83fb5dba211f30a87579bfe177213c64d6449c4fc479b74afbd70011d frozen 04:21:29Z; validation logs/validate_0422.log 04:21:43Z (after freeze). scoring logs/score_0425.log (compare.py).
- 76 cells: P16 periodic + V16 ctrl/disc + S16 even/odd + C16 block/split + K08 finder + M04 rep-ladder (cells.py). MOK 76/76, walk-exact 76/76 validity gates.
- files tmp/gap07b9/: cells.py predictor.py gen_preds.py gen_addendum.py PREDICTIONS.md predictions.json PREDICTIONS-ADDENDUM.md predictions_addendum.json harness.c harness compare.py score.json logs/validate_0418.log logs/validate_0422.log logs/score_0425.log *.bin (76) meas/*.json (76) GAP07B9.md.
- reads mine: sole-writer-verified (subagent_status not_found) + KICKOFF-1win + docs03-full-1win + docs02-1-1001-1win + docs10-one-window-133/166-once + ls-gap07b9 + GAP07B9.md-1win + FINDINGS-tail-60. zero LZMESH-doc search. zero forbidden contact. no-commits.
- Part A verdict: OPEN method ground, no Part A counterpart (predictor scaffold, not spec text).

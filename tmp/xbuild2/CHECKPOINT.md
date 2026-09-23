# CHECKPOINT xbuild2 DONE
- 18:05 setup; 18:06 harness host+sim built, smoke ok, DYLD roots proven
- 18:08 inputs 20 (own seeds) + battery 108 runs (36 cells x host/b265/b270)
- 18:10 verdict: 36/36 SAME cross-build, 0 DIFF. (a) 11/11 differ-AGREE (9 DIFFER + 2 IDENT).
  (b) 6/6 SAME. (c) 5/5 SAME shapes, ns noted no verdict. (d) 6/6 SINGLE (base1 max2).
- smoke + text100 anchors match XBUILD bytes exactly. rt/det/walk 108/108.
- wrote XBUILD2.md + RESULTS.csv + log-{host,b265,b270}.txt + out/108.
- wall: read ONLY allowed (KICKOFF, 03 full, 02 1-1001, 10 133-298 once, ENCPERF, XBUILD).
  No LZMESH-doc search. No sibling dylib/staged reads. Writes xbuild2/ only. No commits.

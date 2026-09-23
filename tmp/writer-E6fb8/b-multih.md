CR-1192 gap07b8 multi-H decode verdict (PROVEN 12/12 replay). [MEASURED]
||- 38/38 H-blocks OK W1 (0 FAIL 3 NONE); n==footer-count every OK; 4-H-block e.g. W1H4 tc2411 lc152 litc1493 dc2318 all-OK; W1M3b2 tc4843 all-H OK.
||- replay.py 12/12 byte-exact E00/E01/E05/E09 x text/rand/per/matchdist/tailmerge/RAW incl multi-blk E00-1M-19blk E05-1M-3blk. hdr-(11x3b+32b)+round-robin+suffix-pass exact. item1 UPGRADED PROVEN.
||- OVER-clamp +2: noise/E00/tail blocks emit ds+2 (term-2 past end); decoder clamps copies to ds (replay-proof). bounds -> GAP-06.
||- bitstream-without-H legal 3+ instances (rs=5 ib=1, modes sans H e.g. per16/64, T5): S3.2.c converse NOT required.
||- determinism 5x esha-identical (W1H1x3 2d4b0562, W3L1/L2 e599fb7f/b2fd8ee2, W5B2/B4).

# CKPT2 all planned groups complete
- utc: 2026-09-17T01:16Z
- cells: A16 + A2-6 + ABI17 + ABI2-14 + B16 + C8 + E2 + D20 = 99 cells, all walk=1, all mok=1 (except 12 reject-cells enc=0 as predicted)
- HEADLINE: H1 split@16394 falsified for R64 (actual split 15994, cut 15984, tail-threshold 9/10). H2 ordering falsified (A16 splits earliest @9857, non-monotone in alphabet). H3 partial: L2-4/6-8 reject OK; L5=L9 byte-identical OK; L1 cut +393 vs L5 (fail +-few). H4 falsified pre-cut (match moves cut +358/+45), holds post-cut (first block byte-identical). H5 holds (compressed pre/post, walk exact). H7 holds (all mok=1).
- mechanism emerging: cut C where budget spent (token/match burn, content+level dependent) + tail-absorb iff n-C<=9 (MINMATCH9 lookahead). split iff n-C>=10.
- next: footer dump (token counts per block), threshold verify L0/L1/A16, A128/A200 upward bisect, T1TRIG.md.

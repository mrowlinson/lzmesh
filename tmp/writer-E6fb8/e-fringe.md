CR-1195 gap07b8 SM66E-fringe/window/tot/term/tail verdicts. [MEASURED]
||- rem<=39 item12 OPEN (E00-leg-negative): R=30/36/39/42/45 all nblk=4 b3-RAW ds=R; no merge/cap (likely S5.8.3-lazy scope not remainder-rule).
||- final!=full item13 CLOSED: full=budget-ended spend=budget+[0..6] (62448..62454); final=input-ended spend<<budget (5497/37451); modes same [1,2,2,2].
||- HUFFMAN-contents item14 CLOSED-as-census: tok-u2..14 maxl1..6; dist-u41..70; len-u text-5..8 vs noise-79; lit-H noise-only (text lit always RAW/REPEAT).
||- step4-site item15 PARTIAL (path-proven site-OPEN): lldb msh_encode_buffer+45952 hits caller-compression_encode_buffer+588 x5=level(0xE01->1) entry-lsr#31/cbz/ret-2GiB-guard. S5.8.4 inner-loop site OPEN.
||- N1-lane-pad item16 CLOSED-as-contradicted: E01/E05/E09 pads NONZERO-deterministic 13-bad-bits (0x99-bit7 0x55-bit6; exact-fit-lanes prove accounting); E00 4/4 zero. S5.6.b FALSE E01+. mechanism -> GAP-05-P2.
||- window-END item17 OPEN: E01-tailmerge tails-64/70/106/112/158 smooth single-COMP (litc-tail~=282-284 const; +1B/B; tc-344->342 drift). multi-block-tail leg untested.
||- tot65186 item18 OPEN: E01-text-s2 65180/92 identical-counts elen-1618/1616 (H-variance). no-anomaly this-leg.
||- term-2 item19 CLOSED-as-refined: c0-shape (newd=0 rep=0 len3=0) IFF uncovered-trailing-literals (noise/E00-always); match-tiled endings (text/matchdist) end real-last-match (0x3f/0x2a/0x47) no-terminator. 17/17 classified.
||- non-final item20 CLOSED: per-block rule (non-final noise-b0 ends c0); final-only theory REJECTED.
||- tail-COMPRAW item21 CLOSED-<=600: nblk=2 const b0-bytes-identical finals-COMP slope-1.0 litc-tail=4 const. threshold >600-or-none.
||- tail-merge item22 CLOSED: single-COMP x4; litc-tail const/seed (341-s2 ~338-s7); seed-insensitive <0.3%.
||- raw-split item23 CLOSED: fallback = per-block COMP-vs-RAW economics (E1-single-COMP E2-RAW-tail-ds3852 E3-all-COMP); splits budget-driven seg-blind (no-5000k-ds); prefix-stable b0/b1.

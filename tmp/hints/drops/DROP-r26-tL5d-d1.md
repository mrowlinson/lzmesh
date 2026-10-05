# DROP-r26-tL5d-d1 (D1 dual-sym BEDDED: 2 syms/u32 peek/lane; bytes 12/12 + 1800 mutants 0-mismatch + units identical + -S -21%/sym)

lane: r26-tL5d | flagship tL5d-DECODE | base 3acc740e6 (dec frozen since R23, tipfrozen1 concurred).

## mechanism (S1 widen; sym leg ~21%)

- x8 rounds -> pair loop: per lane per 2 rounds, ONE u32 load; sym_a from (w>>sh), sym_b from (w>>(sh+len_a)). 2*maxlen<=20 bits always fit the 32-sh>=25 window (sh<=7); 2nd window implied by 1st. Halves w-loads + qK reloads/sym + round branches. Odd nrounds -> single-leftover loop (original body verbatim).
- verdict-identical: sym1-FAIL ck unadvanced; sym2-FAIL ck past sym1; meta v>10-on-1st checked before sym2 consumes (exact). NOTE: pair order lane-major, round-loop FAIL lanes-state differs from round-robin; FAIL verdicts identical, lanes unobserved post-FAIL. Mutant sweep is the proof.
- killed by read meanwhile: rev-rbit (compiler emits rbit+2lsr already), dist-ALU (bfxil-fused 5insn, inlined), lanes_parse (8K insns/decode), take-ladder reorder (predictable).

## gates (first-hand, NVME waves/r26-tL5d/)

- bytes: 12/12 cells MATCH tip + roundtrip + rc-match (d1-alone + b1b2a+d1 stack).
- mutants: 1800 (6 cells x 300, 1-3B flips): 870 ok-agree + 930 refuse-agree, 0 mismatch.
- units: 47/47 binaries exit 0 both libs; PASS-logs byte-identical tip-vs-stack (1067 PASS / 0 FAIL).
- -S: pair body 205/16syms = 12.8/sym vs round 130/8 = 16.25/sym (-21%); folded reloads 8/16 vs 7/8 (halved/sym). warn0.
- local wall: DEAD (load 47->230, p90/min 3-6x). Air prescreen decides direction.

## next

- D3-octave (rotating-lane replay: didx&7 perfect rotation -> explicit lanes, kills bitpos+lane L1s on addr chain) bedded as backstop while Air held by matrix. Warmed-bench arm build (banked recipe). PRE-REG before data.

## consumes

- DROP-r24-tL5d-prof1/stack1/census1 + ANSWER-r24-tL5d-1/2-FORMAL + DROP-r25-tL5d-sym1/verdict1 + DROP-r25-memo-sep1/symspill1/pgoclose4 + DROP-r26-memo-tipfrozen1 + own -S (asm/dec-tip.s).

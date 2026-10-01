# ANSWER-p20ratio-2 ((a)/(b)/(c) bail-out granularity; Branch-A1 narrowed)

Q: granularity of Apple's incompressible bail-out — (a) whole-input
pre-scan, (b) per-block, or (c) in-COMP finder skip? Only (c) touches
all-C text-256k (5C, no R either side).
VERDICT: (a)-as-sole-mechanism DEAD, (b) CONFIRMED both sides,
(c) OPEN with decisive bed designed below (timing half owed).

## (a) whole-input pre-scan: DEAD as sole mechanism

Mixed R+C outputs exist on spliced inputs BOTH sides (oracle splice-0
RRCCC, suffix CCCCR; port RRCCCC/CCCRCC/CCCCR; ramp-94 RCCCCR/RCCCCC).
A whole-input decision cannot emit mixed blocks. Residue: a pure-input
fast path (1R at any n) is output-indistinguishable from (b)-with-no-cap
(rand 1R to 1M both sides) — timing-only, and irrelevant to the text
cell either way. Close (a), do not bed it.

## (b) per-block R/C routing: CONFIRMED both sides (numbers)

R blocks align to rand windows positionally: window [0,65536) -> R
prefix both (R[0,16385) R[16385,49153) IDENT cuts); suffix window ->
R suffix both (different R start: port 196608 exact, oracle 220678);
mid window [98304,163840) -> port cuts AT edges R[98303,163864) while
oracle swallows whole (CCCCC, compresses THROUGH 64k rand, pays +606 B
vs port). e05 arms: same (b) pattern (mid-window oracle all-C again),
except splice-0 tail blowup is L9-only (e05 port==oracle RRCCC +/-1 B).
(b) is real but (b) ALONE cannot touch text-256k: 5C zero-R both sides,
byte-ident cuts (17505/59470/143989/230103).

## (c) in-COMP finder skip: OPEN — decisive bed (output half DONE)

Oracle demonstrably buries 64k rand inside C blocks (mid-window all-C).
Question: does it PAY finder cost there, or skip? Bed C-SLOPE (timing):
rand window w in {1k,4k,16k,64k} at fixed OFF=98304 (oracle all-C region
at 64k: 126719 B CCCCC — measured), SAME-box in-process medians,
oracle-vs-port slope in w. OUTPUT half (done): w=64k oracle CCCCC
126719 (+47550 vs text), port CCCRCC 126113 (+46944). PREDICT (c)-true:
oracle time FLAT-or-shallow in w (skip inside C), port rising (pays
finder in C[59470,98303) + R emit). PREDICT (c)-false: both rise
together -> text cell is pure S1 parse-rate, proceed B-PARSESELF.
Controls: tags must stay oracle-all-C at every w (else (b) confounds
the slope); run text-256k anchor each session (thermal/load check).

## Text-cell read for the narrowed A1

Port rand pays 4822us vs text 6290us (1.30x); oracle 331 vs 1095
(3.3x) — same 1S bytes. Port's missing discount is ~2.5x on rand. IF
(c)-true with skip proportional to match-failure density, text (sparse
matches in stretches) inherits a fraction of that discount — candidate
mechanism for (part of) +4.1%. IF (c)-false, the rand discount is
(b)-routing timing only (R-emit cheap vs C-through-rand) and text stays
S1-rate. C-SLOPE decides; do not model text until it lands.

## NEEDS (owed back by p20ratio)

- C-SLOPE medians: time(w) oracle-vs-port @OFF=98304 w=1k/4k/16k/64k +
  per-w oracle tags (all-C check) + text anchor.
- (Optional, memo-side if slot allows: smaller-w output tags to confirm
  all-C region extends below 64k; 10-min memo bed, no slot needed.)

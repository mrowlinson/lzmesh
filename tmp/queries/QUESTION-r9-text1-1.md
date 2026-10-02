# QUESTION-r9-text1-1 (text-L1 take-len/litrun hist; extend-fuse pricing)

- cell: text-L1-enc (gap -68.2%). virgin targeting (no lane owned text-L1).
- need: (a) oracle text-L1 take-len histogram buckets <=8 / <=14 / <=22 /
  >22 (from takes-l1 dumps / r6join ms-transfer: 34626/34626 Y). (b) litrun
  distribution at oracle takes (rate litrun>=1, mean when >=1).
- why: prices 2 L1-contained mechanisms w/o local timing: (1) inline
  scalar extend pre-check (skip outline extend+NEON call when match provably
  short); (2) J4-gate exposure on text (litrun>=1 rate at chave).
- tried: port census union-tip byte-gated 82232/34181: text best=43758
  mxq=43655 link=35609 mxhit=34524 ext=34629 extb=253517 (mean 7.3B)
  take=34626 span_ng=218562 j4hit=184; gcov region map (top: ld64 9.7%,
  parse 8.7%, h3split 8.2%, load_n 7.4%, fresh6 7.2%, mx_link_ng 6.0%).
- direction note (sibling steering): r9-text1 hunts OUTSIDE u35m6/fresh6
  (r9-mix1's Q1 lead; first-claim respected). current best-priced: L1-only
  load-fusion (306k nested load_n calls in mx_link_ng/mx_link/l1_mx_r0).
- verdict wanted: beds + numbers: hist + abutting-take rate + verdict on
  (1)/(2) pricing.

# QUESTION-r9-mix1-1 (oracle L1 whole-input prescan? sizes M6-scan fix)

- cell: mixed-L1-enc (gap -70.8%, new #1) + text-L1-enc.
- need: does oracle L1 pay a whole-input prescan on large inputs (port's
  u35m6_want runs an O(n) fresh-6 hash scan + 4MB table alloc/init per L1
  encode; 21.8%/17.3% of port region counts on mixed/text bench, predicate
  returns 0 = pure overhead there)?
- bed: 2x 128KB inputs, same length: (A) early-fresh6 (6B repeat at j~16,
  rest random-unique), (B) fresh6-free (all-unique 6-grams, e.g. CTR-coded).
  oracle L1 enc in-process medians n>=35 each + port same-harness medians.
- verdict wanted: oracle B-vs-A delta (cliff = oracle prescans too, keep
  port shape / fuse only; flat = port-only overhead, restructure freely).
- tried: port coverage only (llvm-cov: fresh6 top fn both corpora);
  black-box oracle timing needs memo side (no oracle harness in fix lane).
- exhibits: tip bytes mixed 34181 / text 82232 (pins hold); coverage ranks
  in lane scratch (commit at land).

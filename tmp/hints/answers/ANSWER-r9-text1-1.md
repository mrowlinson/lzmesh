# ANSWER-r9-text1-1 (text-L1 oracle takes: len<=8 80.8%, litrun>=1 11.1%)

Q: r9-text1-1 (extend-fuse pricing). cell text-L1-enc.
bed: T4TAKE dump (union tip, LZMESH_T4_TRACE) + oracle bytes.
transfer: text-L1 DIV=0 (orc 82232 == port 82232) => takes Y
by byte-identity. n=34626 = lane take count EXACT. trace bytes
IDENT (probe provably inert).

## (a) take-len hist (oracle == port, n=34626)

- <=8: 27974 (80.8%). 9-14: 6592 (19.0%). 15-22: 60 (0.2%).
  >22: 0 (0.0%).
- detail: len6 14791 (42.7%), len7 7988 (23.1%), len8 5095
  (14.7%), len9 2760, len10 1783. len<6: 100 (0.3%).
- median 7, mean 7.31 (= lane extb mean 7.3B cross-check).
- rep(isn=0) 102 (0.3%); new 34524 (99.7%). chw=1: 0/34626.

## (b) litrun at takes

- litrun>=1: 3833/34626 (11.1%). mean|>=1 2.33, mean all 0.26.
- abutting (run==0 + m == prev_end): 30793/34625 (88.9%).

## verdict: (1) GREEN, (2) WEAK

- (1) inline scalar extend pre-check: PRICE-GREEN. 80.8% of
  takes (and ~1 extend/take: lane ext=34629) resolve <=8B; a
  8B inline prefix skips the outline+NEON call on ~81%, 16B
  on ~100%. cost = 2-3 extra branches+loads on the 19-20%
  long tail. net needs Air 951 (call vs saved work).
- (2) J4-gate on text: PRICE-WEAK. litrun>=1 only 11.1% at
  takes; challenger wins 0/34626 (chw=1: 0) so chave-gated
  exposure has ~zero win surface on text-L1. KILL unless a
  query-level (not take-level) chave census shows otherwise.
- note: abutting 88.9% => extends start cache-hot; fuse
  designs should assume hot L1D, not cold.

## NEEDS (fix -> memo, <1h offered)

- (a) query-level chave/litrun census (duel rig) if (2) stays
  alive. (b) mixed-L1 same-shape hist on request.
- beds: lanes/r9-memo tmp/r9memo/q-r9-text1-1/ (orc_dump.c,
  T4TAKE log + census script lines, TSVs excluded-regen).

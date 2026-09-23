# GAPLOG-u2 — finder (S5.7/S5.8) gaps + derivations

Owner: u2. Scope: match finder + query API for u3 lazy. u1 untouched.

## Implemented (spec-pinned)
- hb formula S5.7d (`lzmesh_u2_hash_bits`): min(cap, floor(log2(size+1))+5),
  cap 18 L1/L5, 21 L9, L0 exempt(0).
- Hash consts C1/C2/C3 + h1/h2/h3 formulas per CONST-TABLE #1/#2/#3/#5.
- Rep probes: slot0 2B code0, slot1 4B code-1, slot2 4B code-2; L1 rep0-only.
- Hash lookup heads 7B/5B/3B, ext-start = head; L1 h1-only; head-verify
  before extend; take codes rep0=0/rep1=-1/rep2=-2/fresh=dist; never sel3.
- maxDistance S6.7 table + strict dist<cap[min(len,6)] on H2/H3 only.
- L1 stride step=1+(pos-anchor)>>8 (`lzmesh_u2_l1_step`); insert-at-visited
  (`lzmesh_u2_insert`); query API `lzmesh_u2_query` returns <=6 cands in
  out[6]; u3 probes p/p+1/p+2 explicitly (= stride for lazy rivals).
- R==H REP-coding, lowest-slot-wins ties.

## Gaps
- G-FLEN: task label "6B/4B/3B" vs S5.8 "7B/5B/3B heads, ext-start 7/5/3".
  SPEC WINS: implemented 7/5/3. If R-067 B9-lane 6/4/3 is authoritative,
  one-macro change (HEAD1/HEAD2).
- G-TAB (table share, PROVISIONAL derivation from u1 scratch sizes only):
  E05-E00-2^18*4-2^12*4=0; E01-E00-2^18*4=0; E09-E00-2^21*4-2^12*4=0.
  So: ONE big 2^hb u32 table (h1+h2 share) + ONE small 2^12 u32 (h3,
  L5/L9 only; L1 single-hash has none). Fits all four levels exactly.
  Not spec-stated; merge lane confirms carve vs base 323468.
- G-END: word build order LE (p[0] low byte). Spec gives mul/shift, not
  load order. BE flip = one-line change in load_n.
- G-COL: h1/h2 same-table same-slot collision: h1 wins (written last).
  Spec silent.
- G-REC: "candidacy by probe-recency (R==H REP-code)": implemented as
  dist-equality vs live recents. True recency-order detail open.
- G-VIS: P-VIS/S-VIS predicates + anchor update rule open; u2 ships step
  fn only. Take-gate + anchor ownership = caller (u3/scheduler).
- G-F5 (R-002 MAJOR): F5 +1..+5 skip stub returns 0. NO byte-identity
  claim on skip-affected cells until R-002 closes.
- G-WIN: no S6.6 horizon (plateau/decay/floor); all dist<=pos accepted.
  Gate byte-identity on plateau cells only.
- G-EXT: extension uncapped to end-of-input; no spec cap found. PERF ok:
  S5.4 loop floor bounds visits; single extend per candidate.
- G-SHORT: short-tail (<7B avail) inserts/queries only loadable heads
  (h3 3B / h2 5B); spec silent on tail hashing.
- G-H2W: h2 word width (5B head in 64-bit word, high bytes zero) assumed;
  spec gives formula, not head packing.

## Compile
- `cc -std=c11 -Wall -Wextra -fsyntax-only lzmesh_enc.c`: clean, 0 warnings.

## PERF notes (App. B)
- O(1) single-probe query (L9 full-search = repeated query, no chains);
  head-verify before extend; no per-symbol refill; tables fit scratch
  per G-TAB identity (no alloc in query path).

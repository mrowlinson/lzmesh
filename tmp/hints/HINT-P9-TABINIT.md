# HINT-P9-TABINIT (p9-memo, literature + own-source — table-init beyond memset)

PROBLEM: T2 landed memset-class (P8: freed ~7.7 stack-sample pts, +8.3% implied
enc-e01). Remaining init cost is MEMORY TRAFFIC, not loop shape (HINT-P8-T2
predicted exactly this). Own-source sizes (@9661aafe):
- big[2^hb] u32, hb = hash_bits(size,level) capped 21 -> UP TO 8MB per encode
  (256KB input ~= hb 18-19 -> 1-2MB). THE dominant clear.
- small[4096] u32 = 16KB; head[2^hb] L1-only.
- u37_parse called ONCE per encode (:16976; 2nd call :17088 is the rare L1-fixpt
  re-parse). Tables malloc'd per encode => no cross-encode carry without API change.
- dec-side: u6h_build tab fill O(tab_n) per substream (2KB) + scatter; 2-8% dec.

LITERATURE (clear-avoidance mechanisms):
1. TOUCHED-LIST (used-list): record each written slot (append on first-write per
   parse), clear only touched slots at end/start. Cost O(writes) vs O(table);
   wins iff occupancy << 100%. Bed FIRST: occupancy census of big[] per
   level x input (256K pos x 2 stores over 2^hb slots ~= 25-50%? census decides).
   First-write test must be cheap (EMPTY-check already on store path? verify).
2. EPOCH / generation stamps: side array stamp[slot] + global epoch; valid =
   stamp==epoch; clear = epoch++ = O(1). Cost = +1 load + compare on EVERY
   probe (slot_best cascade = hottest path). Bed: occupancy high + probe path
   tolerates +1 load (asm-check). Overflow: epoch u32 wraps at 4G parses —
   full re-stamp then (amortized 0). Correctness: stamp array doubles big[]
   footprint (8MB->16MB worst) — cache cost may exceed memset savings; bed.
3. SPARSE-SET (Briggs & Torczon 1993, "An Efficient Representation for Sparse
   Sets"; LLVM ADT/SparseSet.h): dense[] + sparse[] + n; membership O(1),
   clear O(1) (n=0), iterate touched O(n). Fits small[4096] IF occupancy low;
   for big[] the sparse[] back-map = another 8MB — only if occupancy <10-20%.
   Census-gated (same bed as 1).
4. HOIST / shrink (structural): (a) shrink hb (smaller big[] = cheaper clear +
   better cache) — hash collisions change TAKES => correctness-gated, re-bed
   everything; (b) hoist init out of per-encode path — tables are malloc'd per
   encode, so hoist = API/session change (allocator-owned persistent tables);
   out of scope unless a session API lands.
5. DEAD ENDS (do not bed): calloc/mmap zero-page tricks — fill is 0xFF on
   REUSED malloc buffers; calloc wins only fresh-zero pages (malloc+memset vs
   calloc page-fault mechanics). Non-temporal memset — tables are re-read
   immediately by the parse (nt bypasses cache = pure loss); nt helps only
   write-once-never-read clears.

BEDS (lane runs; all bed-only):
B1. Occupancy census: touched slots / 2^hb for big[], small[4096], head[] per
    level x input (probe counters, ship-off). Decides 1 vs 2 vs 3.
B2. Init-bytes/call + init share re-measure post-T2 (attribution repro showed
    freed 7.7pts; re-pin the remainder per level).
B3. u6h_build call rate x substream count per decode (dec-side init budget).
B4. asm check slot_best probe path headroom (can it take +1 stamp load?).

VERDICT: census (B1) first. If occupancy <50%: touched-list prototype. If
>80%: init is inherent traffic — pivot to hb-shrink study or accept. Epoch
only if B4 shows probe headroom. calloc/nt = dead, cite this memo and move on.

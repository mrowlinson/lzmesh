# GAPLOG-u6k — dec EXP-CAP + REV-LENIENT (R3 expansion-5 + reverse-16)

Owner: u6k. Sources: SPECFINAL-v2 + AMENDLOG + appendices, lzmesh.h,
DECISIONS.md (M1-M15), lzmesh_dec.c, GAPLOG-u6b/u6h/u6i/u6j, AUDIT.md,
OPEN-FIXES.md + REFRESH2-NOTES.md, FUZZDEC-R3.md. No other reads.
No commits. C11 -Wall -Wextra clean. No u6k redo prior (died pre-flush).

## Targets (OPEN-FIXES rank-2 P0 + rank-5 P1)
- EXP-CAP: R3 expansion-5 byte-identical R2->R3 incl giant 49B mutant
  (s07-n512-period e05 byte4 m40) -> port 1,526,727,168B rc=0 vs oracle
  1536B (=DECODE_SIZE=raw+1024). 4 siblings (67MB/33MB/263KB/24KB).
  Triage: missing S4.5 short-dst cap clamp + S4.4 MATCH truncate.
- REV-LENIENT: 16 rows port-accepts-oracle-refuses, set-identical R2->R3,
  zero valid-row, same-length single-point ops, e00 8 / e01 3 / e05 3 /
  e09 2. Triage: gate-strictness class (S2/S4.3 C-gates). R3R5: e00
  swap2 m13 51B.

## Flush 1 (reads + analysis, no code yet)
- Read: R3 + triage + AUDIT + v2 (S1-S7 + App C/E) + AMENDLOG (37 +
  AMEND2 + ADJUDICATION) + lzmesh.h + DECISIONS M1-M15 + full dec.c +
  u6b/u6h/u6i/u6j gaplogs. No u6k file existed (confirmed).
- EXP-CAP root cause (decoder-side audit): lane replay ALREADY clamps
  every write at room (lit/match partial-cap paths -> cap_hit -> return
  dst_capacity; RAW min(ds,avail); cap-stop-first loop order S4.5). With
  dst_capacity=DECODE_SIZE this code CANNOT return plen>cap (written +=
  got<=room, invariant wblk<=room inductive). Giant ds=0x5B000200 is a
  ds-MSB flip (orig ds 0x200=512); sizer walk returns huge CORRECTLY per
  S1.8 (framing-only; payload-invalid is decoder-only). Frozen R3 port
  == lane bytes (M15 cmp proof) + cap logic present since M9 => the R3
  plen>cap implies the CALLER passed cap>=ds (port_cli walk-sized cap
  per header "size with lzmesh_decoded_size() first" vs oracle_probe
  fixed DECODE_SIZE). Decoder-side refusal of giants is SPEC-FORBIDDEN
  (S6.5 NO total cap; S6.2 J27b 2G ACCEPT). => In-lane EXP work: harden
  cap-region underflows (no behavior change on valid) + forge giant-ds
  vector proving cap-prefix at small cap + flag caller-side fix
  (port_cli cap = min(walk,DECODE_SIZE), merge/port_cli lane owns it).
- REV mechanism (spec-cited): S4.3 "tokens-remain-after-fill -> C21".
  Port replay is for-all-tokens: after wblk==ds mid-stream it keeps
  consuming (empty legs) and ACCEPTS if streams align. E1 model stops
  at fill (matrix entry non-vacuous => stop-at-fill loop; S2.8
  terminator-clamp "never reject" = last-token fill OK). Mutants that
  fill early with tokens remaining => port ACCEPTS, oracle C21-refuses
  => REV class. Fix: loop-top `wblk==ds -> FAIL` in lz_u3_replay
  (reject-only; cap-hit returns pre-check so S4.5 precedence kept).
  Valid-safe: tiling parse fills only on terminator (last token);
  verified by hand on u6i V1 (ds41, 6 toks, fill on last) + V2 (ds43).
- Held (reviewed, no oracle-refuses evidence => would risk ZA): lenbytes
  escape+u32 / mc+2 u32 wrap reject; G-u6h-DUP dummy-pattern; R-011
  corners (Q19 interim says ACCEPT); u6l fo==bo region (sibling owns).
- Next: (2) EXP harden + (3) C21 fix + (4) stdin probe + (5) compile.

## Flush 2 (EXP-CAP harden LANDED)
- 3 replay-region edits, cap/underflow guards only, zero valid-path
  behavior change (all trigger in already-unreachable states):
  (a) lit leg: `wblk>ds -> FAIL` before `ds-wblk` (underflow guard);
  (b) lit leg: `wblk>=room -> cap_hit/room OK` before `room-wblk`
  (S4.5 cap-stop prefix); (c) match leg: same cap-stop before clamp +
  `wblk+take>room` reordered to overflow-safe `take>room-wblk`
  (identical when wblk<=room).
- Decoder-side verdict stands: replay was already cap-clean (inductive
  wblk<=room); R3 plen>cap needs caller cap>=ds. Caller-side fix
  (port_cli cap sizing) flagged for merge/coordinator (outside allow).

## Flush 3 (REV C21 stop-at-fill LANDED)
- 1 replay-loop edit: loop-top `wblk==ds -> FAIL` (S4.3
  tokens-remain-after-fill -> C21). Reject-only; terminator-last fill
  still exits to end checks; cap-hit pre-empts (S4.5 precedence).
- u6b/u6h/u6i/u6j fetch/Huffman/suffix/MTF/scratch code untouched.
- Next: stdin probe (giant-ds cap-prefix + C21 reject + V1/V2 + clamp
  accepts) + -Wall -Wextra compile.

## Flush 4 (verify + compile, FINAL u6k)
- Compile: `cc -std=c11 -Wall -Wextra -c` OK zero warnings (after all
  4 edits; no source change since).
- Probe 7/7 (stdin `cc -x c`, transient binary in repo tmp/, rm after,
  zero files kept; all vectors forged here from v2 + u6i gaplog):
  P1 giant ds=1526727168 (R3R1 ds analogue) at cap=1536 -> rc=1536 all
  'A' (oracle short-dst behavior MATCHED) + sizer walk huge CORRECT per
  S1.8; P2 ds=14 fill-on-t0 + t1 remains -> rc=0 (C21 REJECT, was
  accept-class); P3 u6i-V1 41B byte-exact incl byte39=C (MTF/fetch/
  suffix/replay no-regress); P4 terminator overhang ml18->14 clamp
  ACCEPT 15 (S2.8 preserved); P5 run2+ml12 exact fill on last ACCEPT 15
  (end-check path preserved); P6 V1-stream at cap=10 -> 10B prefix
  (S4.5 preserved).
- Discriminator proof: P2 vector vs C21-neutralized transient copy
  (sed 1-site `if(0)`, grep-count 1, rm after) -> ACCEPTS 14x'A';
  vs fixed code -> rc=0. C21 check is exactly the flip. (First P2/P4/
  P5 drafts tripped C6 fo<ds and were reforged C6-clean; P2's first
  "pass" was C6 not C21 -- discarded, rerun clean.)
- No fetch/Huffman/MTF/suffix/scratch regression: those regions zero
  bytes touched; P3 exercises fetch+lanes+sb0-suffix+MTF end-to-end.
- Files: lzmesh_dec.c +4 hunks (3 EXP guards + C21, replay region
  only); GAPLOG-u6k this file. No commits. Wall kept.

## Gaps + handoff
- EXP-CAP caller-side: R3 plen>cap needs passed-cap>=ds (this decoder
  provably returns <=cap: written+=got<=room + cap-hit->cap). port_cli
  sizes cap by decoded_size walk (huge on ds-flip mutants) while
  oracle_probe uses fixed DECODE_SIZE. FIX NEEDED in port_cli.c (cap =
  min(walk,DECODE_SIZE)) or harness (equal caps) -- outside u6k allow
  (merge/port_cli lane). R4 rerun decides; expect expansion-5 GONE iff
  caps equalized, else PERSISTS regardless of decoder.
- REV-16 coverage: C21 stop-at-fill is ONE spec-cited S4.3 mechanism;
  whether it closes all 16 rows needs R4 (rows + .bins unreadable from
  this lane). Held candidates if REV remains: lenbytes/mc+2 u32 wrap
  reject (no oracle evidence; ZA risk), G-u6h-DUP dummy pattern (needs
  dummy index), R-011 corners (Q19 interim says accept -- spec change
  needed first).
- Oracle-byte proof for C21 (dual-fault cell vs Apple per Q13/R-116)
  still owed at battery; local forges only here.

# GAPLOG-u6n — C21-regression disposition: NO dec edit, with proof

Owner: u6n. Sources: SPECFINAL-v2 (S4.3/S4.4) + AMENDLOG (Q13/Q14/Q15)
+ lzmesh.h + DECISIONS.md (M17/M18/M19) + lzmesh_dec.c (u6k region) +
GAPLOG-u6k + FUZZDEC-R4 + AUDIT.md. No other reads. No commits.
C11 -Wall -Wextra clean (verified this flush).

## Verdict (read first)

Zero dec bytes changed — deliberate, not skipped. The u6k C21
loop-top FAIL closed exactly the 8 proven non-e00 REV rows with 0
false positives in 109,760 R4 pairs. The 1,968 + 2,698 regressions
are port_cli cap-path artifacts (M17 min()+0->1024 fallback, outside
this lane's write-allow). The requested end state (8 closed, 1,968
accepting) is EXACTLY the current state. Any C21-region narrowing
reopens true positives and fixes 0 rows.

## Flush 1 (reads)

- R4: REV 16->1,976 = 8 closed non-e00 (both-refused) + 8 carried e00
  + 1,968 new ex-both-refused port-accepts (1,736 plen-1024 / 231
  full-raw / 1 raw-1). ZA 1,475->417, added 0. DIFF 5->2,698
  TRUNC-1024 (70/70 exact oracle prefixes). Valid 2,240/2,240 agree.
  Provenance: 1,968/1,976 REV rows were R3-port-refused.
- u6k hunks (dec.c replay region): 3 EXP guards (wblk>ds FAIL, 2x
  cap-stop, overflow-safe reorder) + C21 loop-top `wblk==ds -> FAIL`.
  P2 discriminator proof (neutralized copy ACCEPTS, fixed REJECTS).
  Valid-safe: terminator-last fill exits to end checks.
- S4.3/S4.4 + Q14 scope: tokens-remain-after-fill -> C21 MUST reject;
  match-over -> truncate to ds; terminator clamp never rejects. Gate
  enforces the WHOLE C21 class; SPEC states no exception.
- M17/M18/M19 chain: dec == u6k FINAL bytes since 06:28:41, untouched
  through M19 (enc-only). R4 froze and tested THESE bytes (95aeac3f).
- AUDIT: pre-u6k baseline; fetch gaps (D-B1/B2/B3) landed via u6b/u6h
  after it; no C21 finding (gate postdates audit).

## Flush 2 (root cause — not C21)

1. Direction: gate is FAIL-only. The 1,968 are ex-refused ->
   port-ACCEPT transitions. A FAIL-only hunk cannot emit accepts.
   QED the gate caused none of them.
2. True mechanism (both classes, one root): M17 port_cli
   cap=min(walk,env) + 0->1024 fallback. Framing-broken mutants
   (append/dup_concat/trunc1-heavy) get walk 0/short -> small cap ->
   S4.5 cap-stop returns rc=0 prefix BEFORE replay reaches its reject
   (u6k: "cap-hit pre-empts"). Oracle replays full DECODE_SIZE and
   refuses (REV-1024) or emits full output (TRUNC-1024). The 231
   "full-accept" rows match cap==raw when raw<=1024 (R4R3: raw 1024).
3. Gate precision: attributable R4 delta = +8 both-refused, +0 ZA
   (added 0, all 417 carried from R3), +0 valid findings. Zero false
   positives / 109,760 pairs.
4. Carried e00 8: gate never fired (plen==raw full accepts, separate
   mechanism, R4R5 lineage; "REV-C21 did not touch this subclass").

## Flush 3 (scope decision — no narrowing exists)

- Gate already rejects ONLY proven C21 rows (8/8 true, 0 false).
- Candidates examined and rejected: (a) remove gate -> reopens 8,
  fixes 0; (b) fire only if trailing tokens consume stream bytes ->
  no-op trailing tokens (lit_f=0/rep/fit-mc: consume tok only, emit
  0, end checks pass) would ACCEPT oracle-refused early-fill ->
  creates REV, fixes 0; (c) selector-correlated narrowing ->
  decoder is selector-blind (S1.4), no signal exists.
- Fetch/Huffman/MTF/suffix/scratch: zero bytes in scope, untouched
  => no regression possible there. Valid 2,240/2,240 + unit 318 PASS
  (M17 gates) stand on these exact bytes.

## Flush 4 (compile)

`cc -std=c11 -O2 -Wall -Wextra -c tmp/impldec/lzmesh_dec.c
-Itmp/portrepo/include -o /dev/null` -> exit 0, zero warnings.

## Gaps + handoff

- P0 (port_cli lane, out of allow): cap sizing on walk-0/short
  mutants; 0->1024 fallback fires where oracle uses full DECODE_SIZE
  -> TRUNC-1024 (2,698) + REV-1024 (1,736) + likely the 231. Fix must
  restore agreement WITHOUT reopening expansion-5 (M17 P0 proof:
  equal caps give byte-identical 1536B short-dst behavior).
- P1: carried e00 REV-8 (full-accept plen==raw) needs a non-C21
  mechanism hunt (u6k held candidates: lenbytes/mc+2 u32 wrap,
  G-u6h-DUP dummy pattern; ZA risk flagged there).
- P1: ZA-417 remainder (strict R3 subset, added 0).
- Battery-owed: oracle-byte dual-fault cell for C21 (Q13/R-116).

## Files

GAPLOG-u6n.md (this file) ONLY. lzmesh_dec.c ZERO bytes changed.
Wall kept.

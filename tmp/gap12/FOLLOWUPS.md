# GAP-12 FOLLOW-UPS F1..F8 — POST-DECK predictions (committed BEFORE F-runs)
Why: main battery (92 cells) measured; 4 confounds found on audit (hand forges violate C6
fo<ds: A2-04/A2-05/A2-06/A1-53 unattributed) + 3 open bytes questions (A1-51 dst-correctness,
residue content, overlap-UB raw/encode, TEXT split point). F-cells close them. Post-deck =
designed after seeing main results; predictions below precede F-runs.
- F1 TEXT32K explicit control: dec E05(TEXT32K) cap32768 explicit scratch. pred: ret=32768,
  DSTFNv == A1-51 undersize DSTFNv (6b4cf871) == inputfnv (correct bytes despite OOB).
  Closes: dst-correctness under scratch overflow.
- F2 real-stream flag flips (PAT4K valid 32B, fo parsed): sub2 control ret=4096 correct;
  sub0 flags|=0xF000 → pred ret=0 untouched (STRICT hi-bits, unconfounded); sub1 lit-mode=3
  → pred ret=0 untouched (reserved-mode reject, unconfounded). Closes OF-03 + S2.5.b behaviorally.
- F3 C6-valid C7 edge (ds=32 bo=12 fo=12, 22B no END, src guard): sub0 pred ret=0 no crash
  guard-safe untouched (C7 fires pre-lookahead, unconfounded). sub1 same + END (23B):
  pred ret=0 with 3B partial "HHH" (C17 after streaming replay). Closes C7 isolation + C17 streaming.
- F4 raw4101 overlap dec (cap5000): sub3 control (doff=8192) ret=4101 dretfnv=C;
  sub0 doff=1 (full overlap) pred ret=4101 dretfnv!=C (forward-copy corruption, memcpy-UB);
  sub1 doff=2048 pred ret=4101 corrupt tail-half; sub2 doff=4100 pred ret=4101 first-4094 ok.
  No crash any. Closes R5 raw overlap-UB shape.
- F5 PRNG16K enc in-place (sub0 dst==src) vs far (sub1): pred ret equal 16390 AND
  dretfnv equal AND head equal (single-block parse-before-write; src destroyed but output
  correct). Closes encode in-place rule for raw-fallback case.
- F6 TEXT split bisect 57344..61440 step 512 (9 sizes, TEXT arm, direct encodes – sizes
  proven safe in A2-57): pred nb=1 up to some T, nb=2 above; T measured (no point prediction;
  record-only bisection). First-ds0 ~57.9K at split. Closes tiny-threshold location.
- F7 C6-valid C14 (ds=32, token 0x20 newdist, distcnt=0, +END): pred ret=0, 1B partial 'H'
  (first-byte streams, C14 fires at token). Closes C14 isolation + replay-reached proof.
- F8 residue tails (TAILDIFF new line): sub0 F_ONE enc: pred tail `0a 00 41` (fo=10 + 'A',
  fallback-residue theory); sub1 PRNG16K enc: pred 9B tail = compressed-attempt residue
  (content recorded, expect header-ish bytes, deterministic); sub2 4101B enc: pred 9B tail
  same shape as sub1. All deterministic across repeats. Closes residue-content question.
Harness delta for F-run: +TAILDIFF line (dst[ret..ret+16) when beyond_clob>0),
+overlap dretfnv field. No changes to measured paths (additive prints only).

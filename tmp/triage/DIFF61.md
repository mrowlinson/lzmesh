# DIFF61 — R2 61 now-DIFF valid rows, MTF triage

Verdict: **61/61 MTF-explained, 0 non-MTF by shape.** Grade PROBABLE-strong
(same as R-E-B8). Post-MTF-merge prediction: 61/61 -> both-ok-equal.
Docket: FUZZDEC-R2 class-1 only (DEC_DIFF/DEC_VALID). Mut-diff (620),
expansion-5, reverse-16, asym remainders: out of docket, prediction-only §4.

## FLUSH-1 — sources + shape census (T1)

Sources: FUZZDEC-R2.md + shard00-07/findings.jsonl (DEC_VALID+DEC_DIFF
lines, 61 rows) + GAPLOG-u6i.md + SPECFINAL-v2.md + OPEN-FIXES.md.
No .c, no port-source, no evidence lanes. No commits.

Census (exact, from diff rows):
- count: 10+8+7+8+6+12+6+4 = 61. All oracle ok + port ok.
- lengths: 61/61 olen == plen == raw_len. Same length, wrong bytes.
- oracle: 61/61 o_sha == raw input (FUZZDEC-R2 pool raw_sha attribution).
- selectors: e05 31 / e09 30. Zero e00, zero e01.
- raw sizes: 1024 x1, 1025 x2, 4095 x12, 4096 x4, 4097 x10, 9999 x10,
  16384 x10, 65536 x12. Zero raw < 1024.
- textures: sparse 32 / alphabet 21 / textlike 8. Zero period/run.
- pairing: 30 e05/e09 pairs + 1 singleton (s05-n1024-alphabet e05 only;
  its e09 = non-diff). 9 pairs share identical stream bytes (same
  stream_sha); each such pair corrupts identically (same p_sha) —
  deterministic, parse-driven, not noise.

## FLUSH-2 — u6i MTF fix scope (T2)

Bug (OPEN-FIXES rank-1, live on R2 DUT): dec `lz_u3_recents_push` = plain
shift on EVERY token incl rep. Wrong recents after any rep k>0 or rep0
(dup-front), so later rep reads wrong d -> wrong output bytes, same
length, no refusal. Worse than fail-closed.
Fix (landed, unmerged at R2 freeze): new `lz_u3_recents_rep(r,k)` —
k==0 no-op; else move recent[k] to front, shift r[0..k-1] down one,
r[k+1..3] UNCHANGED (dedup). Call site: sel<=3 ? rep : push(new-dist
insert-shift-drop, unchanged limb). MTF region only; fetch/Huffman/
suffix/replay-order/gates untouched.
Proof: V1 rep1->rep2 byte39=C (shift predicts E), V2 rep0->rep3
byte41=E (shift predicts D); compile clean; no fetch-chain regress.
Gaps (u6i own): battery/oracle proof pending; new-dist-dup-slot minor
unpinned (insert-shift-drop kept, gate byte-identity).

## FLUSH-3 — per-row classification (T3)

Shared mechanism (all 61): rep-after-rep chain misresolves d under
plain-shift (S3.12+R-E-B8 DEDUP, OPEN-FIXES rank-1). Wrong d still a
live recent = in-window, so C13 post-literal strict passes (S4.3),
match-copy same length (S4.4 bytewise-forward/memmove), counts
untouched so C8..C12 + C17..C21 pass -> silent same-length corruption.
Clauses: S3.12 recents (as corrected by R-E-B8; v2 text still states
old 16B-shift — erratum, code fix follows F-ADJUD), S3.9 rep grammar
(sel 0..3), S3.11 rep path (recents, no suffix lanes), S4.3 C13/C16
order, S4.4 copy/clamp, P-D6. Symptom class S4.6 (wrong bytes, no
signal; here port-side misdecode, not input-bit flips).
Selector/texture fit: e00 immune — L0 no match finding, tc1 dc0, zero
rep tokens (S5.7c L0 row). e01 absent — L1 restricted reps + 49 e01
still-refused; single-dist period/run immune in output (only slot0
read; dup-front keeps slot0). e05/e09 L5/L9 full 3rep + large raw =
rep chains with k>0 -> 61/61 exactly there.
Exclusions (why not other classes): length codec (S3.10) wrong-ml
breaks length/C17/C21, not silent-same-length; CLOSED u6b 64/64.
Suffix (S3.11/S6.1) would hit e01+small too; CLOSED M13 8/8 oracle.
Huffman (S3.7/S3.8) fails Kraft/counts -> refusal, not silent; M13
green. Copy loop (S4.4/D-B10) output-identical by construction.
Residual watches (not separate classes): new-dist-dup-slot minor
(u6i gap); R-011 sb0-HUFFMAN/unaligned-sb3 (S3.11 OPEN) — both gated
by round3 byte-identity.

| # | shard | input | sel | raw | slen | class |
|---|---|---|---|---|---|---|
| 1 | s00 | s00-n4095-sparse | e05 | 4095 | 256 | MTF |
| 2 | s00 | s00-n4095-sparse | e09 | 4095 | 256 | MTF |
| 3 | s00 | s00-n9999-alphabet | e05 | 9999 | 1803 | MTF |
| 4 | s00 | s00-n9999-alphabet | e09 | 9999 | 1800 | MTF |
| 5 | s00 | s00-n65536-textlike | e05 | 65536 | 11644 | MTF |
| 6 | s00 | s00-n65536-textlike | e09 | 65536 | 11643 | MTF |
| 7 | s00 | s01-n4097-alphabet | e05 | 4097 | 805 | MTF |
| 8 | s00 | s01-n4097-alphabet | e09 | 4097 | 799 | MTF |
| 9 | s00 | s01-n65536-sparse | e05 | 65536 | 3325 | MTF |
| 10 | s00 | s01-n65536-sparse | e09 | 65536 | 3338 | MTF |
| 11 | s01 | s02-n16384-sparse | e05 | 16384 | 869 | MTF |
| 12 | s01 | s02-n16384-sparse | e09 | 16384 | 869 | MTF |
| 13 | s01 | s03-n4095-alphabet | e05 | 4095 | 797 | MTF |
| 14 | s01 | s03-n4095-alphabet | e09 | 4095 | 801 | MTF |
| 15 | s01 | s03-n4097-textlike | e05 | 4097 | 879 | MTF |
| 16 | s01 | s03-n4097-textlike | e09 | 4097 | 876 | MTF |
| 17 | s01 | s03-n9999-sparse | e05 | 9999 | 593 | MTF |
| 18 | s01 | s03-n9999-sparse | e09 | 9999 | 594 | MTF |
| 19 | s02 | s04-n4097-sparse | e05 | 4097 | 251 | MTF |
| 20 | s02 | s04-n4097-sparse | e09 | 4097 | 251 | MTF |
| 21 | s02 | s05-n1024-alphabet | e05 | 1024 | 262 | MTF (singleton; e09 non-diff) |
| 22 | s02 | s05-n4096-sparse | e05 | 4096 | 239 | MTF |
| 23 | s02 | s05-n4096-sparse | e09 | 4096 | 249 | MTF |
| 24 | s02 | s05-n16384-alphabet | e05 | 16384 | 5300 | MTF |
| 25 | s02 | s05-n16384-alphabet | e09 | 16384 | 5244 | MTF |
| 26 | s03 | s06-n4095-sparse | e05 | 4095 | 244 | MTF |
| 27 | s03 | s06-n4095-sparse | e09 | 4095 | 244 | MTF |
| 28 | s03 | s06-n65536-textlike | e05 | 65536 | 11695 | MTF |
| 29 | s03 | s06-n65536-textlike | e09 | 65536 | 11695 | MTF |
| 30 | s03 | s07-n4097-alphabet | e05 | 4097 | 800 | MTF |
| 31 | s03 | s07-n4097-alphabet | e09 | 4097 | 798 | MTF |
| 32 | s03 | s07-n65536-sparse | e05 | 65536 | 3353 | MTF |
| 33 | s03 | s07-n65536-sparse | e09 | 65536 | 3355 | MTF |
| 34 | s04 | s08-n16384-sparse | e05 | 16384 | 869 | MTF |
| 35 | s04 | s08-n16384-sparse | e09 | 16384 | 869 | MTF |
| 36 | s04 | s09-n4095-alphabet | e05 | 4095 | 800 | MTF |
| 37 | s04 | s09-n4095-alphabet | e09 | 4095 | 797 | MTF |
| 38 | s04 | s09-n9999-sparse | e05 | 9999 | 574 | MTF |
| 39 | s04 | s09-n9999-sparse | e09 | 9999 | 574 | MTF |
| 40 | s05 | s10-n1025-alphabet | e05 | 1025 | 270 | MTF |
| 41 | s05 | s10-n1025-alphabet | e09 | 1025 | 271 | MTF |
| 42 | s05 | s10-n4097-sparse | e05 | 4097 | 254 | MTF |
| 43 | s05 | s10-n4097-sparse | e09 | 4097 | 254 | MTF |
| 44 | s05 | s10-n65536-alphabet | e05 | 65536 | 19966 | MTF |
| 45 | s05 | s10-n65536-alphabet | e09 | 65536 | 19865 | MTF |
| 46 | s05 | s11-n4095-textlike | e05 | 4095 | 873 | MTF |
| 47 | s05 | s11-n4095-textlike | e09 | 4095 | 874 | MTF |
| 48 | s05 | s11-n4096-sparse | e05 | 4096 | 248 | MTF |
| 49 | s05 | s11-n4096-sparse | e09 | 4096 | 245 | MTF |
| 50 | s05 | s11-n16384-alphabet | e05 | 16384 | 5255 | MTF |
| 51 | s05 | s11-n16384-alphabet | e09 | 16384 | 5231 | MTF |
| 52 | s06 | s12-n4095-sparse | e05 | 4095 | 243 | MTF |
| 53 | s06 | s12-n4095-sparse | e09 | 4095 | 243 | MTF |
| 54 | s06 | s12-n9999-alphabet | e05 | 9999 | 1814 | MTF |
| 55 | s06 | s12-n9999-alphabet | e09 | 9999 | 1812 | MTF |
| 56 | s06 | s13-n65536-sparse | e05 | 65536 | 3305 | MTF |
| 57 | s06 | s13-n65536-sparse | e09 | 65536 | 3311 | MTF |
| 58 | s07 | s14-n16384-sparse | e05 | 16384 | 863 | MTF |
| 59 | s07 | s14-n16384-sparse | e09 | 16384 | 871 | MTF |
| 60 | s07 | s15-n9999-sparse | e05 | 9999 | 569 | MTF |
| 61 | s07 | s15-n9999-sparse | e09 | 9999 | 569 | MTF |

Count: MTF 61, non-MTF 0.

## FLUSH-4 — round3 predictions per class (T4)

Setup: same pools + decfuzz_r2.py + freeze procedure, post-MTF-merge
DUT (stable seeds => mutant bytes reproducible).
- Valid-61 (MTF): 61/61 -> both-ok-equal. Corruption gate lifts.
- Mut-620 (mostly MTF-carried: append_garbage/dup_concat preserve
  prefix => same wrong-d): large drop, NOT zero. Residual =
  genuinely corrupt-cell diffs (S4.6 both-sides-silent, bytes must
  still match oracle) => remaining port bugs surface here.
- Expansion-5 (NON-MTF, own class): PERSIST. Port plen > DECODE_SIZE
  rc=0 incl 49B->1.5GB = missing cap clamp (S4.5 short-dst MUST
  return cap + prefix; S4.4 MATCH overhang truncate to ds). Oracle
  clamps at DECODE_SIZE. Needs own fix (P0 with R2R1).
- Reverse-16 (NON-MTF): PERSIST. Port-lenient corrupt cells,
  e00-heavy = gate-strictness class (S2/S4.3 C-gates). MTF untouched.
- Asym 131+1475: ~UNCHANGED. Refusals = fetch/gate strictness;
  MTF fix alters accepted-stream bytes only (wrong-d values always
  in-window, C13 rarely tripped either model).
- Singleton #21 e05 -> equal; its e09 stays non-diff.
Falsifier: any valid-DIFF surviving R3 with same-length shape =>
non-MTF silent class exists; escalate (suspects: R-011, dup-slot).

## FLUSH-5 — deliverable (T5)

This file = DIFF61.md (sole write). Gate: R3 rerun byte-identity
decides; PROBABLE-strong becomes PROVEN at 61/61 equal. No commits.
Wall kept: 5 allowed reads + in-lane diff-row extraction only.

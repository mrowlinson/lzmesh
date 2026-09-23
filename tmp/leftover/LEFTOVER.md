# LEFTOVER — end-of-block exactness (C17–C21)

Role: leftover exactness, live host codec, own C harness. Scratch: this dir only.
Inputs (exhaustive, allowed only): KICKOFF-CLEANROOM.md; 03-clean-room-re.md (full);
02-format-spec.md lines 1–1001; 10-provenance-and-licensing.md lines 133–298; files herein.
No binary, no decompiler, no web. Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.

Host: macOS 27.0 arm64, Xcode clang 21.0.0. Selector 0xE05 unless noted.
dec_scratch=65536, enc_scratch=1388428. [MEASURED, walk.log:1; matches 03 Appx]

## 0. Own framing walk first [MEASURED]

Own S2.8 walk: 00→5+u32le, 01→u16le(+7)+10, FF→end, else reject.
15 cases, all walk_ok=1, sum==n, END on final byte, 0 trailing. (walk.log)

- 0B→1B `ff`. 1B→7B raw. 2B→8B raw. 21B raw, 22B comp. Threshold 21/22. [MEASURED]
- A100→23B comp ds=100. A1000/A10k/A100k→27B comp. AB1000→29B, ABC1000→30B.
- period16-10k: bitstream 5B with 0 HUFFMAN (distance suffix 1b). [MEASURED]
- rand8-10k: 2 comps ds 9547+453=10000. rand256-10k: raw (incompressible).
- A16M→27B: `01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff`.
  Byte-identical to 02 S3.13 worked example. [MEASURED, survey.log]
- Roundtrip all: dec==n, memcmp==0.

## 1. C18 literals — 1 leftover → reject [MEASURED] VERDICT: HOLDS

Base A100 E05: e=23, ds=100 bso=12 fo=12 fl=0x0049 [R,R,R,RAW] tc=1 lc=1 litc=1 dc=0.
Bytes: `01 64 00 00 00 0c 00 0c 00 41 07 5a 49 00 01 00 01 00 01 00 00 00 ff`.
Replay: first A (1), tok 0x07 lit0 rep0 esc→90→len99. 1+99=100 exact. (c18.log)

- exact litc=1 cap100→100 match, cap1000→100 match. Accept. [MEASURED]
- litc 1→2 (REPEAT [41,41], consume 1, leave 1) cap100→0, cap1000→0. Reject. [MEASURED]
- litc 1→0 cap100→0, cap1000→0. Reject (S4.1.b/C15 over-consumption, not C18). [MEASURED]
- litc+2→0, litc+10→0. Any leftover rejects, not just +1. [MEASURED, bound.log]
- litc+1 cap50 (trunc, 50<100)→50 prefix=1. Skips C18 when truncated. [MEASURED, truncskip.log]
- RAW insertion: A50B50 lit2→3 (insert 43) cap1000→0, cap50→50 prefix. C18 mode-independent.
  [MEASURED, close.log]
- Upfront clean: C11 2<=100 passes, so reject is leftover (C18), not footer constraint. [INFERRED:
  C11 passes + reject when not trunc + accept when trunc → post-replay exactness check]

Frame: footer "records block encoding parameters" [APPLE-DOC via 02 S2.5.a]. Exactness itself [MEASURED].

## 2. C19 distances — 1 leftover → reject [MEASURED] VERDICT: HOLDS (with C12 caveat)

Clean base ABAB+CDCD (C12-safe): e=29 ds=200 bso=18 fo=18 fl=0x0200 [RAW,RAW,RAW,REPEAT]
tc=2 lc=2 litc=4 dc=1. br: `41 42 43 44 7f 87 41 59 01`. dist 0x01→d2 suffix0, no lanes.
Replay: A + (B+98@d2) + (CD+98@rep2) = 1+99+100=200 exact. (c19clean.log)

- exact dc=1 cap1000→200 match. Accept. [MEASURED]
- dc 1→2 (REPEAT [01,01], C12 2<=2 passes, leave 1) cap1000→0. Reject. [MEASURED]
- dc 1→2 cap100→100 pre, cap199→199 pre. Skips C19 when truncated. [MEASURED]
- dc 1→3 (C12 3<=2 FAILS) cap100 (trunc)→0. Upfront C12 rejects even when truncated.
  Distinguishes C12 (always) vs C19 (skipped when trunc). [MEASURED]
- AB10k base (tc=1): dc 1→2 violates C12 (2>1) →0 at cap5000/9999/20000, even trunc.
  Reject confounded (C12+C19 both fail). Superseded by clean base above. [MEASURED, c19.log/c19trunc.log]
- dc 1→0 cap20000→0. Reject (C14, new_dist exhausted). [MEASURED]
- Upfront clean (clean base): C12 2<=2 passes → reject is C19 leftover. [INFERRED, same chain as C18]

## 3. C20 lengths — 1 leftover → reject [MEASURED] VERDICT: HOLDS

Base A100 (same as §1): lc=1 REPEAT [5a], consume 1 (tok esc), leave 0 exact. (c20.log)

- exact lc=1 cap1000→100 match. Accept. [MEASURED]
- lc 1→2 (REPEAT [5a,5a], leave 1) cap100→0, cap1000→0. Reject. [MEASURED]
- lc 1→0 cap1000→0. Reject (C16, length cursor exhausted). [MEASURED]
- lc+2→0. Any leftover rejects. [MEASURED, bound.log]
- lc+1 cap50→50 prefix. Skips when truncated. [MEASURED]
- Second base A50B50 lc2→3 (REPEAT, leave 1) cap1000→0. Generalizes multi-token. [MEASURED, bound.log]
- Upfront clean: C10 2<=100 passes → C20 leftover. [INFERRED]

## 4. C21 tokens remain after exact fill → reject [MEASURED] VERDICT: HOLDS, dedicated

### 4a. Naive tc+1 is over-consumption shape, not C21 [MEASURED]

A100 tc 1→2 (REPEAT 0x07, esc, lc=1): cap100→0, cap1000→0. (c21.log)
Second 0x07 needs length byte, cursor at end → C16 fires first. Cannot attribute to C21.
tc2 lc2 (provide 2nd length, no C16; would be 1+99+99=199 vs ds=100): cap1000→0, cap100→0.
Buffer: d[99]=41, d[100]=cc, d[101]=cc, d[198]=cc. 99 extra bytes NOT written.
Stop-early, not process-then-C17. [MEASURED, close.log]

### 4b. Dedicated C21: terminator-shaped 0x00 insertion, needs zero data [MEASURED]

Base A50B50: e=25 ds=100 fl=0x0040 [RAW,RAW,REPEAT,RAW] tc=2 lc=2 litc=2 dc=0.
br `41 42 07 47 28`. Replay: A +49 + (B+49) = 100 exact after tok2. (c21insert.log)
Forge: insert 0x00 (lit0 rep0 len0→len2, terminator with 0 lits per S5.3.a/S3.9;
needs 0 lits, 0 dists, 0 lens) after tok2. tc2→3, bso/fo 14→15, ne=26.
`01 64 00 00 00 0f 00 0f 00 41 42 07 47 00 28 40 00 03 00 02 00 02 00 00 00 ff`.

- cap1000→0, dec[0..99]=A50B50 correct, dec[100]=cc dec[101]=cc dec[102]=cc.
  Extra 2B NOT written. [MEASURED]
- cap100 (exact, not trunc)→0, same buffer (no extra). [MEASURED]
- cap50 (trunc)→50 prefix=1. Skips C21 when truncated. [MEASURED]
- Chain: needs-zero-data (no C14/C15/C16 possible) + reject + zero extra bytes written
  → decoder stopped after tok2 (filled) and rejected on tokens-remaining, did not process tok3.
  Not over-consumption (no data needed), not C17-overfill-processed (would write BB at 100–101
  or clamp-accept at 100). Dedicated C21 stop-and-reject. [INFERRED: premises MEASURED, step valid]
- C21 vs C17: within-token overfill clamps (§5 E00, ds-1); cross-token overfill rejects without writing.
  C21 is the cross-token rule; C17 is final equality after within-token clamp. Distinct. [INFERRED]

## 5. C17 bytes_written == start+ds exact [MEASURED] VERDICT: HOLDS (== after within-token clamp)

### 5a. ds+1 (underfill) → reject; ds-1 (overfill) → clamp-accept. Asymmetric. [MEASURED]

A100 ds=100 base cap1000→100 match. (c17.log, bound.log)
- ds 100→101 cap1000→0, cap101→0. 100≠101 → reject. [MEASURED]
- ds 100→102 cap1000→0. Same. [MEASURED]
- ds 100→99 cap1000→99 prefix, cap99→99. Clamp to 99, accept. [MEASURED]
- ds 100→98 cap1000→98. Same. [MEASURED]
- AB10k ds10000→10001 cap20000→0; →9999 cap20000→9999 prefix, d[9999]=cc (10kth not written).
  Same asymmetric on second base. [MEASURED, c19trunc.log]
- Upfront clean: C3/C6/C9–C11 all pass for ±1/±2 (e.g., fo12<99/101, 1<=99/101) → verdict is C17/clamp,
  not footer constraint. [INFERRED]
- ds101 cap100 (100<101, trunc)→100 prefix; cap50→50 prefix. Skips C17 when truncated by capacity.
  ds101 cap1000 (not trunc)→0. "When not truncated" holds for C17. [MEASURED, truncskip.log]

### 5b. Within-token overfill clamps to ds (E00 proof) [MEASURED]

A10k-E00 (level 0): e=27 ds=10000 fl=0x0009 tc=1 lc=5 litc=10000 dc=0.
tok 0xc0 lit-esc→9999 + len2. 1+9999+2=10002 nominal, 2 over ds. (e00.log)
- cap10000→10000 match, cap20000→10000 match, cap10002→10000 match. Never 10002, never 0.
  Match clamped 2→0 at block end, accept. [MEASURED]
- So: single-token 2-over → clamp-accept. Multi-token 2-over after fill ( §4b 0x00) → reject, no write.
  Within-token clamp vs cross-token C21-reject. Boundary exact. [INFERRED]

### 5c. Off-by-one input truncations at block end → reject (END rule, not C17) [MEASURED]

A100 e=23 (blk 0–21, END 22). cap1000 and cap100. (trunc.log)
- trunc 22 (drop END only, block intact, would be 100==ds)→0 both caps.
- trunc 21/20/12/11→0 both caps.
- Truncation rejects even when block bytes_written would equal ds → missing-END/C7/S4.8, not C17.
  C17 tested via ds forge (§5a), not via truncation. [INFERRED]
- Note: trunc-drop-END cap100 (written would be 100==cap) →0. S4.8.a "returns written only if
  written==capacity" predicts 100 here; observed 0. S4.8.a/b inaccurate for single-block drop-END.
  See Unresolved. [MEASURED vs 02 S4.8.a]

## 6. Boundaries table (all MEASURED unless noted)

| Check | exact → | +1 → | +2/+10 → | −1 → | trunc-cap → |
|---|---|---|---|---|---|
| C18 lit (R) | 100→100 acc | 1→2 rej 0 | +2/+10 rej 0 | 1→0 rej 0 (C15) | 50→50 pre (skip) |
| C18 lit (RAW ins) | 100 acc | 2→3 rej 0 | — | — | 50 pre (skip) |
| C19 dist (R, C12-ok) | 200 acc | 1→2 rej 0 | — | 1→0 rej 0 (C14) | 100/199 pre (skip) |
| C19 dist (C12-fail) | — | 1→2 rej 0 even trunc (C12 upfront) | 1→3 rej 0 trunc (C12) | — | — |
| C20 len (R) | 100 acc | 1→2 rej 0; 2→3 rej 0 | +2 rej 0 | 1→0 rej 0 (C16) | 50 pre (skip) |
| C21 tok (esc R) | 100 acc | 1→2 rej 0 (C16 shape) | 2→? rej 0 | — | 50 pre (skip) |
| C21 tok (0x00 ins, zero-data) | — | 2→3 rej 0, 0 extra bytes (dedicated) | — | — | 50 pre (skip) |
| C17 ds | 100 acc | 101 rej 0 | 102 rej 0 | 99→99 clamp-acc | ds101 cap100→100 pre (skip) |
| trunc drop-END | — | — | — | — | 22B cap100→0 (no skip; END required) |

## 7. Unresolved / limits

1. S4.8.a/b vs drop-END: trunc-to-22 cap100 →0, spec predicts written==cap→100. Single-block only tested.
   Multi-block trunc-after-first-block with cap==first-ds untested; may be the S4.8.b case. OPEN.
2. HUFFMAN-mode leftover (lc/litc/tc/dc +1 on HUFF substreams): untested (re-encode required).
   INFERRED same post-replay check (C18 holds for RAW and REPEAT; check is after decode, mode-agnostic),
   but no direct MEASURED forge. OPEN for HUFF proof.
3. Distance suffix-bit interaction for C19 with suffix_bits>0 (e.g., period16 d16, 1 suffix bit):
   tested only suffix0 (d2). REPEAT dc+1 with suffix>0 would need extra lane bits; leftover shape may
   confound with S3.4.b lane-exhaustion. Untested. OPEN.
4. No SYMBOL evidence in this role (black-box only). No binary contact. N/A by design.
5. Web: none.

## 8. Evidence index (this dir)

walk.log (framing 15 cases), survey.log (modes, A16M 27B), search.log (RAW candidates),
c18.log/c20.log/c19.log/c21.log/c17.log/trunc.log/e00.log (forges),
c21insert.log (0x00 dedicated), truncskip.log (skip-when-trunc), c19trunc.log/c19clean.log (C12 vs C19),
bound.log (+2/±2, 2nd base), close.log (tc2lc2 buffer, RAW lit).
Sources: probe.c, forge.c, forge2.c, search.c, c19clean.c, bound.c, close.c. Binaries + .dSYM co-located.

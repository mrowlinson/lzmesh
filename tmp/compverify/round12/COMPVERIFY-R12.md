# COMPVERIFY-R12 — REFUSE-EQUALITY battery run (B2-P1 close)

Role: compverify runner R12. DUT pair: tree-A = M36 frozen
`round20/bin-freeze/port_cli.frozen` + tree-B = fresh `make -B` in
`round21/scratch-tree` + lane decoder `impldec/lzmesh_dec.c` (own
harness) + live oracle via q8 `oq8` reuse. R21 record ABSENT
(scratch-tree only) → PAIR-PROV leg ran. No commits. No `make clean`.
No LZMESH/, no evidence, no other-lane content EXCEPT the explicitly
allowed R11-lineage record (FUZZDEC-R11.md, read-only, no vectors/
scripts/pools touched).

## Block 1. PAIR-PROV (first-hand)

- cmp A vs B(pre): SILENT identical; sha256 BOTH
  `8fcc95b88803169cf2af0c53ffccbba7c8541672eb0f0fc6eb6e1f3ca0ce7589`
  == FUZZDEC-R11 DUT pin EXACT (M36, 109720 B).
- Fresh `make -B port_cli` (tree-B): rc 0, ZERO warnings, output
  byte-identical to pre-build (REBUILD-IDENTICAL, sha unchanged).
  Deterministic build confirmed.
- Source pins: dec 1879 lines / 68842 B == M36 pin; enc 5735 /
  206343 B == M36 pin (enc M35-untouched).
- Provenance delta: scratch dec vs lane dec differ 43 bytes, ONE
  comment line (L1317): scratch "both callers reject (lit C18,
  match C16-class)" vs lane "callers split: lit rejects (C18),
  match clamps". Same size/lines → code-identical, comment reword.
  Behavior-neutral (proven by census legs below, both trees + lane).
- Smoke pins, BOTH trees: "test" e05 → 10B `000400000074657374ff`
  (R11-record + R20 pins EXACT); run22 e05 → 23B COMP (R20 pin);
  run22 SELF dec(enc)==raw EXACT, rc 0.
- 469+8+10+3 re-redrive: INPUT-GAP, wall-blocked (vectors live in
  forbidden fuzzdec shards/pools/R10; only the lineage record is
  allowed; no contact made). Standing CARRIED from record: 884→415
  (+0 new, −469 = 47 VALID + 422 MUT set-exact), REV-8 8/8 held,
  10/10 smallest ZA-confirmed, R10R1/R10R2/R10R3 both-ok EQUAL
  (31B/64B/63B). R12 re-proves instead: pair identity (above) +
  Q8-census on both trees + lane (§2) + u=18 spot (§3) + fresh
  lineage smoke (§4).

Block 1 verdict: PAIR-PROVEN (A==B byte-identical, deterministic
rebuild, pins exact). 469+8+10+3 bytes owed (gap, not divergence).

## Block 2. Q8-CENSUS (first-hand, 3-way + pair)

Rig: own `r12ref/census.py` (vectors from Q8 jsons read-only; spot
forges own transcription, self-checked 4/4 byte-exact vs recorded
Q8 bytes) + own `r12_redrive.c` built clean (-Wall -Wextra zero
warnings) twice: vs lane dec (`r12_lane`) + vs tree-B dec
(`r12_treeB`). Legs/vector (11): O=oq8 live (cap raw+1024,
Q8-matching) + CLI-A e01/e05/e09 + CLI-B e01/e05/e09 (DECODE_SIZE
big) + API-L @big/@rawlen + API-b @big/@rawlen. CLI contract noted:
rc 0 + short output = cap truncation (cap10→10B rc0); `dec`
ignores sel (e02 SELF-EXACT, one-decoder) but rejects bare sel
(rc10); encode validates (enc e02 rc10).

- Census REF 30/30: oracle-live 30/30 REF (rc10) == Q8 record
  30/30 (first-hand re-proof); port-A 30/30 REF x3 sels; port-B
  30/30 REF x3 sels; lane-API 30/30 ret0 @big AND @rawlen;
  treeB-API 30/30 ret0 @big AND @rawlen. port==oracle REFUSE on
  EVERY leg (6 rep + 12 ol + 10 spot + lit + n44). Zero exceptions.
- Controls 7/7 ACC byte-exact on ALL 11 legs each (FLIP/u19 x3 +
  n44; L/b ret 31/24/44 exact at both caps).
- ACC-twin char 9/9: u2/u3 x3 ACC on every leg with outputs
  byte-identical to oracle-recorded inexact bytes (port inexact ==
  oracle inexact, both caps, both trees + lane); u4 x3 ACC exact.
- tw18 x3 (spot, §3): O=10, CLI-A/B=10 x3 sels @big, API ret 0
  @big / ret 31 @rl — CLI-big already agrees with oracle.
- Oracle decodes this block: 49. 0 crash, 0 nondet (single pass;
  redrive in §3). MISS 0/49.

Block 2 verdict: P1 HOLDS first-hand three-way (oracle-live ==
port-A == port-B == lane on all 30 census + 7 controls + 9 char).

## Block 3. u=18 SPOT (first-hand, both trees + lane + oracle)

tw18 (31B, sha 37278abf…): CLI-A/B x3 sels @31 → rc 0 + 31B
INEXACT (artifact, all 6 legs); @70000 → rc 10 + empty (all 6).
API-L/b @31 → ret 31; @70000 → ret 0. Oracle-live: REF (rc10,
empty) @1055 x2 + @70000 + @31. Nondet redrive CLI-B: [0,0] @31,
[10,10] @70000. @31 outputs byte-identical A==B==L==b:
A28 X2 B (`41`*28 + `585842` — inexact vs FLIP A14 X2 B14 Y;
+14-overhang-shaped, Q8 §e bounds hold). u6z CONFIRMED on both
trees + lane: cap31 ACC = prefix artifact, full-decode REFUSE ==
oracle. Extra: oracle fails closed even @31 (rc10, no prefix)
while port/lane emit trunc-prefix rc0 — small-cap semantics
diverge (port-looser, P0-opposite direction; minimal-form shape,
not over-long; CLI-cap question lane-owned, carried INFO).

Block 3 verdict: SPOT-CONFIRMED (full-cap 4-way REFUSE agree;
cap31 artifact reproduced + byte-pinned on both trees + lane).

## Block 4. R11-LINEAGE (fresh pins + carried standing)

Record: FUZZDEC-R11.md (read-only; no pools/scripts/vectors/bins
touched — all forbidden). Fresh first-hand legs:
- Lineage smoke: oq8-live enc e05 "test" → 10B
  `000400000074657374ff` == port-A/B pin (Block 1) == record
  smoke pin — both sides byte-identical, re-proven live.
- run22 e05: oracle-live 23B cmp-IDENTICAL to port enc bytes.
- DUT pin: pair sha256 8fcc95b8… == record DUT hash EXACT
  (Block 1). Pinned-oracle hash 5bd4fef5 carried via record
  (fuzzdec bin/ forbidden); oq8 behavior corroborates stability
  (49/49 census verdicts == Q8 record, §2).
- 0-new gate: campaign rerun wall-blocked (R1 pools + decfuzz
  harness + pinned oracle all forbidden) → standing CARRIED:
  gate PASSES, added 0, 884→415 (−469 = 47 VALID + 422 MUT
  set-exact). R12 adds: census+spot show 0 P0-shaped rows on
  over-long shapes (no oracle-accept/port-refuse pair anywhere;
  all 30 census REF both sides).
- REV-8: bytes/regeneration pools forbidden → 8/8 HELD carried
  (third leg R9-open→R10-closed→R11-held). Standing regression
  leg `rev8_r11.py` noted, not re-executed (wall).
- R10R1/R10R2/R10R3 (31B/64B/63B both-ok EQUAL): bytes not in
  record → carried. Unit gate 933/0 carried second-hand (R20 §1;
  scratch-tree has no tests/; port repo out of wall).

Block 4 verdict: LINEAGE-HELD (fresh smoke+enc pins exact, DUT
hash exact; campaign/REV-8/unit standing carried, 0 contradictions).

## Block 5. VERDICT: B2-P1-CLOSE

All green, zero divergences:
- 30/30 census REFUSE-agree (oracle-live == A == B == lane, x3
  sels + 2 API caps) + 7/7 controls ACC-exact + 9/9 inexact-twin
  byte-agree + tw18 full-cap 4-way REF (cap31 artifact pinned).
- Pair A==B byte-identical + deterministic rebuild + smoke/DUT
  pins exact. R11 gate + REV-8 standing carried contradiction-free.
- P0 set EMPTY on every redriven shape (no oracle-ACC/port-REF
  pair in 49 census + 24 spot legs + pins). B2-OVERLONG-REFUSE
  (R20) CONFIRMED as forge-drift artifact per u6z/Q8 (R19-CC
  accepts reproduce on M36 per u6z; frozen-count refuses are
  oracle-agreeing); M37 stays VACATED. S3.10 MUST-accept stands
  oracle-refuted for frozen-count over-long (Q8 §c, re-proven
  live here 30/30).

Gaps owed (not divergences): (i) 469+8+10+3 byte re-redrive
(fuzzdec vectors forbidden); (ii) CC-vs-oracle leg untested
(u6z gap i, predict oracle-refuse); (iii) small-cap port-looser
prefix semantics (lane-owned INFO); (iv) unit-rerun needs port
repo; (v) M35-T5 exact re-measure impossible (bases rm'd).

Ledger: oracle decodes 49 (§2) + 4 (§3) = 53 live; CLI execs 322;
API execs 200; 0 crash, 0 nondet. Rig kept: r12ref/{census.py,
spot.py, r12_redrive.c, r12_lane, r12_treeB, census.json,
portB_prebuild, raw_*.bin, run22.*}. No commits.

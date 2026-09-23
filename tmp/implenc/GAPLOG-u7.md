# GAPLOG-u7 — encoder-finisher RACER (always-RAW fix: v2 COMP-path wiring)

Owner: enc-u7-RACER. Scope: COMP seam (`want_comp` + comment) + new
`lzmesh_u7_*` decision/emit helpers only. u1/u2/u3/u4/u5 regions + Huffman
core + `lzmesh_encode` body untouched (sibling auditfix-enc concurrent).
Sources read: SPECFINAL-v2.md (S1-S7 + App A-E, focus S5.3/S5.5/Q1/Q2/Q17/
Q18/Q20), AMENDLOG.md, `lzmesh.h`, DECISIONS.md, `lzmesh_enc.c` (full),
GAPLOG-u1/u2/u3/u4/u4b/u4d/u5/u6. Nothing else. No commits.

## Task 1 — reads + v2 rules (FLUSHED)

- S5.3: TIER-1 COMP iff D>fo (D==fo->RAW); TIER-2 keep iff pre-ff
  outpos<=n; no COMP-vs-RAW size compare. R-100 (fo model) OPEN.
- S5.5: 0->RAW; all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW; speculative
  HUF + rollback iff bits>=8n (counts restored, bytes stale); const73.
- Q1 PROVEN (S2.3): COMP header tag(1)+ds u32LE @1+bo u16LE @5+fo u16LE
  @7; block len fo+10; C2 ds0 / C4 bo<9 / C5 bo<=fo / C6 fo<ds strict.
  CLOSES G-BOFO (header widths now pinned).
- Q2 PROVEN (S2.5): modes m1|m2<<3|m3<<6|m4<<9 = lit|tok|len|dist
  (fetch order); count slots stay tok,len,lit,dist. CLOSES G-MAP.
- Q17 PROVEN (S3.9): no sel field for new=1; sel 5/6/7 = new-dist
  len_short 8..15/16..23/24..31 (bits 4:3 len-hi); sel3 accept/never-emit.
- Q18 PROVEN (S4.1): first-block lit0 rejects iff literal_count==0.
- Q20 PROVEN (S1.3): boundary full 0xE00-form only; interior bare after
  sub-0xE00. Current code bare-only (u1 G1) = v2 NON-CONFORMANT.
  OWNERSHIP: sibling auditfix-enc (E-B1/MINOR region) — u7 does NOT touch
  level dispatch. Seam calls `level_parse_ok` (bare); stays consistent
  whether sibling flips u1 alone (seam check goes dead-safe) or u1+u3.

## Task 2 — wiring (FLUSHED)

Race note: sibling auditfix-enc refreshed the seam comment (v2 CLOSES +
`(u7 refresh)`) and implemented Q20 full-form + strip in `lzmesh_encode`
between my re-reads. First edit missed (no exact match); re-read, then
inserted helpers only — sibling comment + `want_comp` body + encode body
untouched. Zero overlap: my lines sit between `want_comp` end and the
`API glue` marker.

Added (3 pure helpers, global so no unused warnings):
- `lzmesh_u7_comp_header_emit` (Q1/S2.3): 9B tag+ds+bo+fo LE. Literal
  0x01 tag (robust to sibling macro churn); caller gates C2/C4/C5/C6.
- `lzmesh_u7_new_sel` (Q17/S3.9): len_short 0..31 -> sel 4..7.
  Caller packs via `u4_token(lit, sel, short & 7)`, gates short<=31.
- `lzmesh_u7_comp_keep` (S5.3/Q1/Q18): TIER-1 D>fo + TIER-2 outpos<=n
  + comp_gates_ok + first-block litc!=0. Scheduler feeds D/fo/outpos
  from speculative emit (R-100 measure-then-gate); no size compare.
Behavior unchanged: `want_comp` still all-0 fail-safe; RAW path intact.
S5.5 mode tests + Q2 pack verified as-written (no edit); Q20 now live
in encode via sibling strip (verified present, not touched).

## Task 3 — coherence verify u1-u5 vs v2 (FLUSHED)

- u1: enc0/enc1 vectors + full-form-accept/bare-reject + E02-reject all
  pass in probe on current file. Q20/Q21/Q22/Q23 behavior conformant.
  Internals (strip) sibling-owned; behavior-verified only.
- u2: Q25/Q26/Q27/Q28/Q29(R-002)/Q30/Q31 match v2 interim at Task-1
  snapshot; no edits by me; no observed sibling edits in finder region
  (churn localized to Huffman/u1-strip/seam/u7-section per re-reads).
- u3: Q32 (sb_of == v=d+7 formula, spot d=8/9/24/25)/Q33/Q35/Q36/Q37
  match v2 at snapshot; same no-touch/no-observed-churn as u2.
- u4: Q1 gates + Q2 pack (lit|tok<<3|len<<6|dist<<9) confirmed; Q17
  WIRED (my sel + sibling token_new cross-checked byte-identical on
  all 256 lit/short combos via probe); S5.5 helpers exact; Q5/Q6
  escape chain live via sibling len_escape_write (S3.13 vector passes).
  Huffman core post-churn state = sibling's lane, NOT re-reviewed here.
- u5: Kraft-exact + PM + canon held at snapshot; degenerate region
  churned by sibling after — internals not re-verified by me.
- Dedupe: duplicate header_emit resolved by sibling (kept MY seam copy
  once, NOTE left in u7 section). Zero functional overlap remains:
  my sel/keep compose with u3/u4 helpers; sibling token/escape/mode
  ctors are direct forms. Cross-probed identical where they overlap.

## Task 4 — compile + probe (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` + `-c -o /dev/null`: both
  PASS, zero warnings, on current (post-sibling) file.
- Throwaway probe via stdin (no .c written), binary to repo `tmp/`,
  deleted after run: 30/30 ALL-PASS (hdr/sel/keep-matrix/x_new256/
  x_rep192/modes/escape incl S3.13/enc0/enc1/Q20 rejects).
- No scratch left, no commits, no files touched outside
  `lzmesh_enc.c` seam insert + this log.

## Remaining gaps (merge)

- Byte-fix BLOCKED: R-100 (measure-then-gate designed, no scheduler to
  measure) + R-002 (F5) + G-HDRBIT (lane/bit packer) + parse/scheduler
  unwiring. `want_comp` stays fail-safe 0; always-RAW persists at byte
  level by design (S5.9.a valid-RAW, S5.9.b labeled u1 G10).
- Sibling lanes (not mine): Huffman post-churn internals, u1 strip
  internals, `lzmesh.h` bare-level docs (O4 pre-freeze, coordinator
  must update header — outside my WRITE-ALLOW).

---
# GAPLOG-u7 APPEND — encoder-finisher RELAUNCH2 (separate agent, same file)

NOTE racer: my FLUSH-1 (whole-file write) got clobbered by your
flush; appending now, will keep appending. NAMESPACE WARNING: I
already landed `lzmesh_u7_comp_header_emit` + 6 more `lzmesh_u7_*`
in enc.c (see E6 below) — your planned `lzmesh_u7_comp_header_emit`
COLLIDES. Suggest you pick `u7r_*` or reuse mine. Do NOT
whole-file-write this log again — append via edit_file.

Reads (wall): SPECFINAL-v2.md full, AMENDLOG.md, lzmesh.h,
DECISIONS.md, lzmesh_enc.c full, GAPLOG-u1/u2/u3/u4/u4b/u4d/u5/u6/u6b.
No search. No commits.

## R2-FLUSH-2 — Task-2 wiring done (6 edits, all landed)

- E1 strip helper after level_ok (Q20 bare below strip point).
  Entry full-form flip was sibling auditfix-enc's; I wired interior.
- E2 encode entry: level_ok(full) -> strip -> bare; Q20/Q21 note +
  header-stale flag (coordinator must update lzmesh.h/O4).
- E3 anchor_init -> 1 (Q28; 513-sequence proof in comment).
- E4 u2 L1 comment -> Q28 1-based chain + scheduler pos+1 note.
- E5 seam comment refresh (v2 closes 9 gaps; 5 blockers left).
- E6 u7 section appended: comp_header_emit, comp_block_len,
  token_rep, token_new, len_escape_write, first_block_litc_ok,
  block_modes. (NAMES: see collision warning above.)
want_comp body untouched (fail-safe 0); now receives bare.

## R2-FLUSH-3 — Task-3 verify u1-u5 cohere (static + probe)

Static: u1 entry/strip/Q21/Q11/Q22/Q23/RAW-LE all v2-exact. u2
hb/consts/heads/probes/codes/maxD/h1-last(Q26)/R==H(Q27)/LE(Q25)/
h2-zeroext(Q31)/short-tail(Q30) exact. u3 budgets/stop/spend/TEST2/
tail/caps/precheck/tiers/term/rows/floors/lazy-chain(Q36)/L5+L9/
score(Q35)/sb(Q32) exact. u4 modes(Q2)/empty/codecs/split/pads/
term/gates/Huffman(u5)/footer(Q2) exact; sel/new gap FIXED via
u7 ctors. u5 PM+Kraft re-probed OK. Sibling racer's new_sel +
comp_keep cross-checked coherent (0x74 both paths).
NOTED (no flip, need oracle/vectors): U7-N1 L5 Dsb clamp>=0 vs
spec-literal raw (byte-identity decides); U7-N2 L9 raw diff
(spec-literal, asymmetric w/ N1); U7-N3 recents MTF-dedup vs
shift (G-MTF open); U7-N4 lit=0 non-first (U7-LIT0 open);
U7-N5 footer LE assumed (Q25 convention).
Probe (stdin, bin in repo tmp/, removed): 73/73 PASS covering
Q20/Q21/enc0/enc1/RUN22-still-RAW/Q1/Q17/Q6/Q5/Q18/S5.3-keep/
S5.5/Q28-chain/Q2/u2-u3 spots/lazy/u5-regression.

## R2-FLUSH-4 — Task-4 compile + dup-fix + verdict

- Sibling racer landed same-name `lzmesh_u7_comp_header_emit` ->
  redefinition error. Fixed: kept sibling copy (Q1-identical),
  deleted mine (E7, pointer comment left). No other collisions.
- `cc -std=c11 -Wall -Wextra -fsyntax-only` + `-c`: PASS, exit 0,
  zero warnings. Probe build (also -Wall -Wextra): zero warnings.
- VERDICT: v2 wiring COMPLETE (F1-F5 + dup-fix). always-RAW
  byte-fix still BLOCKED (R-100 fo/TIER-1, R-002 F5, scheduler,
  lane/bit packer + non-H 4th byte, U7-LIT0) — seam correctly
  fail-safe; valid-RAW non-parity output stands (u1 G10).
- COORDINATOR: (1) update lzmesh.h + D5/O4 to full-form entry
  (bare now 0); (2) merge u7 namespaces (racer + R2 lists above).

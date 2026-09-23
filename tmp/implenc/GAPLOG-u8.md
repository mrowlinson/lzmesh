# GAPLOG-u8 — audit-fixer encoder (AUDIT E-B1 + encoder MINORs)

Role: u8 audit-fixer. Scope: `lzmesh_enc.c` audit regions ONLY;
u6 always-RAW defect region (`want_comp` seam + `lzmesh_encode`
fail-safe glue) untouched — sibling-owned.
Sources read (wall): SPECFINAL-v2.md (full S1-S7 + App A-E),
AMENDLOG.md, `lzmesh.h`, DECISIONS.md, GAPLOG-u1/u3/u5/u6b,
`lzmesh_enc.c` (full), AUDIT.md. No other contact. No commits.

## Fixes

- E-B1 (MAJOR-OPEN -> FIXED per v2-normative Q20 PROVEN): boundary
  entry now matches FULL 0xE00-form only (`lzmesh_u1_scratch_for`
  cases 0xE00/0xE01/0xE05/0xE09; bare/wide/negative reject via
  default). Flips GAPLOG-u1 G1 bare-only choice. Interior helpers
  (`level_parse_ok`, finder, lazy) stay bare per Q20 layered rule
  (bare below strip point, S5.3/CONST#23); strip point is merge work
  inside the sibling-owned seam. `lzmesh.h` level doc (0/1/5/9) +
  DECISIONS O3/O4 now stale vs v2 — coordinator-owned, flagged.
- E-B3 (MINOR BUG -> FIXED): `lzmesh_u4_token` lit mask &7 -> &3
  (S3.9/S3.10: lit is 2-bit, escape 3; old mask corrupted sel on
  lit>=4). Latent (no emit caller).
- E-B4 (MINOR -> FIXED): L5 short inline test uses raw signed ds
  (`4*dl > ds+4+P` in int64, Q33); removed `ds>=0` clamp that took
  where spec skips when next-sb < cur-sb. Standalone `l5_skip`
  helper untouched (unsigned formula, caller-owned inputs).
- E-B5 (MINOR -> NOTED): `lazy_decide` header carries no-claim note
  for order-sensitive cells (Q36 step5-vs-6 OPEN, R-020/R-039/R-044);
  interim +1rep0-before-cost order stands.
- E-B6 (MINOR -> FIXED for emit-time): new `lzmesh_u4_meta_single_lens`
  shapes the S3.8 meta-degenerate two-1-bit code (value + lowest
  unused dummy; Kraft 0x10000 exact). Merge emit MUST call it when
  the 11 meta values are all equal; `build` keeps rejecting n==1
  (symbol-level rollback path intact). Dummy-index byte-identity is
  merge/battery work.
- E-B7 (MINOR BUG -> FIXED): `comp_gates_ok` adds C3 (`ds > MAX`
  rejects, S6.5). Latent (glue gates src separately).
- E-B8 (MINOR OPEN -> NOTED): MTF-dedup vs plain-shift unresolved in
  v2; comment records interim + spec-query need (rep-token recents
  trace). No code change possible.

## Carried gaps (not this lane)

- E-B2 / u6 defect region: untouched per brief (sibling owns).
- E-B11 S5.9.b label content: coordinator deliverable.
- L9 redundant L<=4 check (enc ~541-547): dead-but-harmless, left.
- Banner "SPECFINAL.md only" + stale gaplog pins (E-B9/E-B10): merge.

## Verify

- `cc -std=c11 -Wall -Wextra -fsyntax-only lzmesh_enc.c
  -Iportrepo/include`: PASS, exit 0, zero warnings, 2026-09-17.
- Throwaway probe (stdin, binary removed after): 22/22 PASS —
  E-B1 full-form accept + bare/wide/neg reject + enc0 ff + enc1 7B
  vector; E-B3 mask; E-B4 skip-flip cell (old code returned 0) +
  take-stays cell; E-B7 C2/C3/MAX; E-B6 shape + Kraft-exact.
- E-B5/E-B8 comment-only (no runtime probe); E-B1 interior-strip +
  E-B6 dummy-index gated on merge/battery per above.

# GAPLOG-u13 — M1 revert: dual-accept → full-form-only (E-B1)

Lane: implenc. Role: M1-revert encoder. Wall: SPECFINAL-v2 + AMENDLOG +
APPENDIX-F-ADJUD + lzmesh.h + DECISIONS + lzmesh_enc.c + AUDIT(E-B1) only.
No port-src, no evidence contact. No commits.

## T1 — ruling + region + boundary (FLUSH 1)
- R-E-B1 SPEC-WINS (F-ADJUD §1, AMENDLOG ADJUDICATION): S1.3/Q20 full-only
  stands (PROVEN). Boundary MUST accept FULL 0xE00-form only, full-int
  match, no masking. Bare lives ONLY below strip point (interior).
  MERGE-M1 dual-accept MUST revert (over-accepts vs Apple on bare,
  same class as D-B4). u8 full-only fix stands as pattern.
- E-B1 region (AUDIT §1/§5): enc 27-39 + header; S1.3/Q20.
- Boundary code (lzmesh_enc.c @read):
  - `lzmesh_u1_scratch_for` 32-40: switch on 0xE00/0xE01/0xE05/0xE09,
    default 0. Full-only. No bare cases, no masking.
  - `lzmesh_u1_strip` 50-58: full→0/1/5/9, default -1. Full-only entry.
  - `lzmesh_encode` 1194-1198: `level_ok` (full) then strip to bare;
    bare/wide/neg fail 0 pre-S0. Comment matches S1.2/S1.3/Q20.
  - Interior `u3_level_parse_ok` (0/1/5/9) is post-strip bare — correct
    per layer rule, NOT dual-accept.
- Verdict T1: lane file already matches u8 full-only pattern. No
  dual-accept hunks present in implenc. M1 lives in port src (merge
  artifact, outside write-allow; DECISIONS MERGE-M1). T2 re-reads
  boundary pre-edit; expect no-op revert + verification.

## T2 — revert to full-only (FLUSH 2)
- Re-read boundary pre-edit (scratch_for 32-40, strip 50-58, encode
  entry 1190-1198): unchanged vs T1, still u8 full-only. Sibling u12
  has not touched boundary region.
- Dual-accept hunt: no `case 0:`/`case 1:`/`case 5:`/`case 9:` in
  scratch_for/strip; no low-byte mask (`& 0xFF`, `& 255`, `% 256`)
  in boundary; entry gates `level_ok` (full) then strips. Interior
  bare (`u3_level_parse_ok`, finder/level rows) is post-strip, correct.
- Action: NO-OP revert. Lane already equals post-revert state. Zero
  bytes changed in lzmesh_enc.c (no edit = no sibling conflict).
  M1 dual-accept remains only in port src merge artifact (DECISIONS
  MERGE-M1; outside write-allow; coordinator (d) applies same pattern
  there + header/CLI/tests per F-ADJUD §1a-c).

## T3 — run-corpus verification (FLUSH 3)
- Probe `tmp/u13-probe.c` vs lane enc + port header:
  `cc -std=c11 -Wall -Wextra -O2 -Itmp/portrepo/include
  tmp/implenc/lzmesh_enc.c tmp/u13-probe.c -o tmp/u13-probe`
  → exit 0, zero warnings; `./tmp/u13-probe` → U13-PROBE ALL-PASS.
- Full-form (0xE00/0xE01/0xE05/0xE09): scratch exact
  323468/1372044/1388428/8728460. Runs n=22/100/264/265/4096 all
  emit COMP (tag 01, tail FF), deterministic (2x byte-identical):
  E00 len 23/23/27/27/27 (L0 litonly, esc@n>=259); E01/E05/E09 len
  23/23/23/27/27 (run shape, esc@n>=265). Non-run n=100 E05 → 106B
  RAW (tag 00 + END). n=0 valid → 1B ff.
- Reject set (encode 0 + scratch 0): bare 0/1/5/9, 0xE02, 0x100,
  0x10000, 0x1E05, 0x100E05, 0x80000E05, -1, -5 — on n=0 AND all
  run sizes. Post-revert delta vs M1 dual-accept is exactly this:
  bare now rejects (M1 accepted bare identically to full per
  DECISIONS MERGE-M1); full-form bytes unchanged (zero lane bytes
  changed, shapes match u9/u10 pins).

## T4 — compile-check (FLUSH 4)
- `cc -std=c11 -Wall -Wextra -O2 -Itmp/portrepo/include -c
  tmp/implenc/lzmesh_enc.c -o tmp/u13-enc.o` → exit 0, zero warnings,
  zero stderr bytes. Object 26152B. Probe link (T3) likewise clean.
- Lane diff: zero bytes changed in lzmesh_enc.c (no-op revert).
  Only new file: this GAPLOG-u13.md. Probe artifacts kept for
  re-run: tmp/u13-probe.c, tmp/u13-probe, tmp/u13-enc.o. No commits.
- Wall kept: reads limited to SPECFINAL-v2 (§S1.3 + head), AMENDLOG,
  APPENDIX-F-ADJUD, lzmesh.h, DECISIONS, lzmesh_enc.c, AUDIT. No
  muse.search, no port-src, no evidence, no sibling-lane contact.

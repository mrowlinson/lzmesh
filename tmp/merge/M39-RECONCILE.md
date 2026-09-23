# M39-RECONCILE — R14-FULL freeze vs R4 bytes SPLIT reconciled (hash-basis delta, zero byte delta)

Date: 2026-09-17. Lane: merge-reconcile. Reads: tmp/merge/M39-PLAN.md +
tmp/sanitizer/SANITIZER-R4.md + SANITIZER-R5.md +
tmp/triage/REFRESH55-NOTES.md + MAILBOX.md tail (#95 filed: R55-FORMAL
2+5+0 + A59-SOUND + G21-68/19). Byte probes (read-only): lane
tmp/implenc/lzmesh_enc.c + r4work/enc_r4.c (sha1/md5/sha256/crc32,
wc, cmp). FORBIDDEN untouched (no LZMESH/, no evidence, no .c edits).
No commits. 1 write (this file).

## 1. Both hashes reproduced

- R4 pin: r4work/enc_r4.c = 7413L / 262577B,
  sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb — REPRODUCED EXACT.
- R14-FULL pin: same file, sha256
  0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  — prefix 0a4122e0 REPRODUCED EXACT on the same bytes.
- Non-matches ruled out: md5 9d7aaf51... / cksum 2622721182 /
  crc32 0xd5f5b226 — neither pin. Split basis = sha1-vs-sha256, closed.

## 2. Diff classification

- Class: DISTINCT-HASH-BASIS. R14 pin cites sha256 (8-hex prefix);
  R4 cites sha1 (40-hex full). Same 262577B/7413L byte string.
- Byte delta: ZERO. Size/lines/hash-triple all converge on one DUT.
- Wall-read timing: NOT a factor in the split (R4 cmp-copy was
  IDENTICAL vs lane at R4 wall). Timing matters NOW only because the
  lane has since moved (see §3).
- Scope: no scope delta; both pins = pack9-state enc
  (u33-SHAPE-E5 + u35-SHAPE-H1 arms, solver, emission seam).

## 3. Lane-move note (merge-input staging, not the split)

- Current lane tmp/implenc/lzmesh_enc.c = 7478L / 265438B,
  sha1 c728224f0e7bbbbe1838a49a5c76a993f75de807
  (+65L/+2861B vs pack9-state; cmp vs r4work DIFFERS at char 552).
- Pack9-state is NO LONGER lane-current. M39 merge input MUST stage
  from frozen pack9-state bytes (r4work/enc_r4.c or parent-blessed
  re-derivation), never from current lane. B0 cmp-IDENTICAL gates this.

## 4. Disposition

- BOTH pins govern jointly: they name the same bytes in two hashes.
  No contradiction, no re-freeze, no re-run owed FOR THE SPLIT.
- M39 merge record pins BOTH explicitly (sha1-29b69ff9... + sha256-
  0a4122e0... full 64-hex above) + 262577B/7413L + cmp-IDENTICAL
  lane-vs-merge-input. Satisfies B0; T3 cannot fire on this split again.
- Cite rule update (adopts + narrows M39-PLAN §1 / R5 §2):
  R4-CLEAN with sha1-29b69ff9; R14-FULL-freeze with sha256-0a4122e0;
  either cite SHOULD name its algorithm; never cite either hash
  without algorithm again (the 8-hex bare form caused this split).
- R5 §2 PRE-BAR-0: (a) lane re-measure DONE-HERE (c728224f, moved);
  (b) 0a4122e0 basis DECLARED-HERE (sha256 prefix of pack9-state
  bytes); (c) parent ruling still OWED but now trivial (record both).
- R5-exec still re-pins its OWN DUT per R5 §2 (inherits nothing blind)
  — unchanged by this reconcile.

## 5. Re-runs owed (by this reconcile: none; carries unchanged)

- Split itself: ZERO re-runs (byte-level closed, records-level).
- Unchanged carries: TAIL-REGRIND TOP (sole P0) + R8-GREEN-before-M39
  (T5) + R31-supplement + B1-B6 fresh on merged tree + B6 merged-tree
  sanitizer re-round + R5-exec L0-L6 (scratch leg, 739 byte-close L4,
  goldens-if-wall-lifts) + u34-bar post-M39 + v3-compile/adopt.
- Owed one-liner for next sanitizer touch: record sha256-full pin
  (§1) + algorithm-naming rule (§4) — verdict-immune, merge-bar-immune.

## 6. Gaps / non-claims

- R14-FULL freeze record itself NOT re-read (out-of-wall; pin carried
  via M39-PLAN §1 + R55-carry). If parent's freeze record names a
  different algorithm for 0a4122e0, parent ruling (c) overrides §4 —
  but sha256-prefix reproduction on R4 bytes is byte-fact, stands.
- No merged tree in read-allow; no merge executed here (PLAN +
  RECONCILE only). Merge timing still parent-owned.

READS: 5/5 hit (M39-PLAN, SANITIZER-R4, SANITIZER-R5, REFRESH55-NOTES,
MAILBOX tail #95). Probes: 2 files hashed (sha1/md5/sha256/crc32),
1 cmp, 2 greps. 1 write (this file). No LZMESH/ contact. No commits.

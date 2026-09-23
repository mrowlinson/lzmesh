# GAPLOG-u14 — E-B4 encoder closer (S5.8/Q33 L5 short signed Dsb)

Scope: AUDIT E-B4 (MINOR-latent) + SPECFINAL-v2 S5.8 [AMENDED Q33] only.
Wall: SPEC-v2 + AMENDLOG + lzmesh.h + lzmesh_enc.c + AUDIT. No other contact.

## 1. Finding (AUDIT E-B4 vs current code)

- AUDIT cites enc:531-534 (audited rev): L5 short gate clamped Dsb>=0,
  deviating from `4*Dlen > Dsb+4+P` when next-sb < cur-sb (takes where
  spec skips). Prescribed fix: raw signed ds, or record + per-cell gate.
- SPEC (v2 S5.8 [AMENDED Q33 PROBABLE]): "direction next-minus-cur, dl>0;
  len_next<=6 skip iff 4*Dlen>Dsb+4+P, P>=10 nominal 12, thresh6."
  Dsb = sb_n - sb_f is next-minus-cur hence SIGNED (negative when the
  next match is closer than current).
- Current `lzmesh_u3_lazy_decide` L5 gate (enc ~554-565): ALREADY raw
  signed (`int64_t ds`, `dl > 0 && 4*dl > ds+4+pp`, P clamped to >=10).
  Call-site conformant; comment cites E-B4.
- REMAINING GAP (this fix): helper `lzmesh_u3_l5_skip(uint32_t Dlen,
  uint32_t Dsb, unsigned P)` (~491-495) keeps UNSIGNED params, so it
  cannot represent negative Dsb at all — same E-B4 deviation class in
  helper form. Dead today (zero callers; lazy_decide inlines the gate),
  but a live trap for the COMP merge (E-B2 re-drive).

## 2. Fix (LANDED)

- `lzmesh_u3_l5_skip`: params retyped `uint32_t` -> `int32_t`
  (Dlen, Dsb), arithmetic `uint64_t` -> `int64_t`, strict `>` kept.
  Comment pins S5.8/Q33 + E-B4 (dl>0 + len_next<=6 stay caller-side).
- Mirrors `lzmesh_u3_l9_skip(int32_t,int32_t)` signed convention.
- `lzmesh_u3_lazy_decide` L5 gate already raw-signed; untouched.
- No run-path touch: shipped encode is single-RAW (want_comp=0, COMP
  never emitted per AUDIT E-B2); both symbols dead on run path
  (l5_skip: zero callers).

## 3. Verification (DONE)

- Compile: `cc -std=c11 -Wall -Wextra -c tmp/implenc/lzmesh_enc.c
  -Itmp/portrepo/include` -> CLEAN, zero warnings.
- L5 semantics probe (linked vs enc.o): (4,-2,10)->1 [E-B4 divergent
  case: old unsigned said 0], (1,-5,10)->0, (4,2,10)->0 [strict >],
  (5,2,10)->1. All match S5.8/Q33 `4*Dlen>Dsb+4+P`.
- Run-path byte-frozen BY CONSTRUCTION: edit confined to l5_skip body
  (enc 491-495); symbol has ZERO callers (searched); shipped encode
  is single-RAW (want_comp=0); no run-path byte can change.
- Run-path smoke (shipped RAW, snapshot): n0=1/ff (Q21), n1=7/00..ff
  (7B single-RAW), n64=70/00..ff, h64=305553135698704735. PROBE-PASS.
- No corpus/evidence contact; probe removed after run. No commits.
- E-B4 CLOSED. G9 gate item cleared.

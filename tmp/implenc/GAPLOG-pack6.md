# GAPLOG-pack6 — encoder PACKER-R6c: H1-DECODE ATOMIC (h1/h2/i1/i2 table-head → len[44])

Owner: enc-pack6c. Scope: H1-DECODE ONLY. No H2, no solver, no Q14. No commits.
Wall: sibling ONLY. Reads: Q11-ANSWERS (full) + SPECFINAL-v2 §5.6 (L583-598) + GAPLOG-pack5. Read-window note: tool returned L580-619 (2 ctx lines + S5.7 fragment L600+); only L583-598 used, S5.7 fragment ignored. FORBIDDEN: main project, evidence, all other lanes/rounds/pins. Prior attempts storm-killed ZERO file → this flush FIRST, refine after.
Enc: untouched. Runner: none (no decode runnable without grammar).

## S5.6 content (L583-598, exact scope read)

S5.6 = Lane padding ONLY. RULE-PAD1 (pad bit 0 = 1 iff lane suffix-assigned, exact 4538/4538) + RULE-PADHI B-TAB (L00 path) + k in 0..7 + decoders-ignore/encoders-emit + OPEN U3/GATE (B-hi gate unresolved). Zero bytes about HUF table grammar: no len[44] packing, no alphabet order, no code/length encoding, no table-length field. Decode-via-S5.6 = category error in brief; grammar lives outside read-allow (Q11 verdict already notes: "Symbolic 44 lengths need table grammar outside read-allow").

## Table-head bytes (from Q11 Appx A bodies, authoritative hex)

| src | body[0:17] (17B shown, idx0-16) | b16 (idx15) | b17 (idx16) |
|-----|---------------------------------------------|-------------|-------------|
| h1 | c0 ff fa 01 00 00 02 00 05 00 7e 00 00 00 c2 83 cb | 83 | cb |
| h2 | c0 ff fa 01 00 00 02 00 05 00 7e 00 00 00 c2 37 77 | 37 | 77 |
| i1 | c0 ff e0 01 00 00 02 00 05 00 7e 00 00 00 c2 e7 6d | e7 | 6d |
| l1 | c0 ff e0 01 00 00 02 00 05 00 7e 00 00 00 c2 4f 97 | 4f | 97 |
| i2 | c0 ff fa 01 00 00 02 00 05 00 7e 00 00 00 1a e3 fb | e3 | fb |

15B-prefix groups (replicate-confirmed):
- H-group (h1/h2): `c0fffa010000020005007e000000c2` (15B), diverge b16 (83 vs 37).
- U-group (i1/l1): `c0ffe0010000020005007e000000c2` (15B), diverge b16 (e7 vs 4f).
- i2: shares 14B with H-group (`c0fffa010000020005007e000000`), b15 = 1a vs c2 (Q11 prose says "13B/byte14" — off-by-one in prose, hex authoritative: 14B shared, byte15 diverges).

Counts (all m1=2 lit-HUF, dc=0): h1/h2/i2 n=510 litc=510 tc=1 lc=5 bo=15; i1/l1 n=484 litc=484 tc=1 lc=5 bo=15. Same counts across H-group + i2 (diff profile) and U-group (diff n) → head bytes profile-sensitive (b3 fa/e0, b15 c2/1a), tail payload seed-sensitive (b16+).

## H1-DECODE attempt → BLOCKED (no grammar in-wall)

- len[44]: UNPINNED. No mapping head-bytes → 44 symbol lengths derivable from S5.6 (pads only) + Q11 (bytes only, no grammar). Any 44-length vector emitted here would be invented, not decoded. Refused.
- Kraft check (sum 2^-len == 0x10000): UNRUNNABLE. Needs len[44]; no lengths, no sum. Not faked.
- Per-source divergences (byte-level, HIGH confidence): h1-vs-h2 b16 83/37; i1-vs-l1 b16 e7/4f (replicate pairs: table deterministic from multiset, payload diverges); h1-vs-i1 b3 fa/e0 (profile edge); h1-vs-i2 b15 c2/1a (profile tail edge). Table extent estimate 15B (common prefix) / 14B (i2 edge) — estimate only, NOT a grammar parse.
- Confidence: byte-YES (replicate-confirmed heads, 18/18 rt-ok sources); symbolic-NO (zero grammar in read-allow). H1 stays BYTE-YES / SYMBOLIC-HELD.

## Gaps (parent-side, ordered)

1. HUF table grammar (len[44] packing/order/encoding + table-length field) — REQUIRED for any symbolic decode. Not in S5.6, not in Q11. Without it H1-symbolic uncompletable in-wall.
2. Kraft==0x10000 check — owed, runs only after (1) yields len[44].
3. Table-extent disambiguation (15B vs 14B vs longer with profile tail) — falls out of (1).
4. Q11 prose off-by-one ("13B/byte14" for i2 edge; hex shows 14B/byte15) — flag to queryprobe owner, zero impact on bytes.
5. Next-attempt rides (NOT this atomic): H2-rollback, solver, Q14.

## VERDICT-line (pack6c)

- H1-DECODE: BLOCKED. S5.6 = pads only, no table grammar → len[44] UNPINNED, Kraft UNRUN. Byte heads + divergences recorded (HIGH confidence), symbolic refused (no invention).
- H-gate unchanged: H1 BYTE-YES / SYMBOLIC-HELD; H2-rollback HELD; H3 Q11-consumed-pending (this pack decodes nothing new).
- Needs: table-grammar read grant (parent-side) before any re-attempt of H1-symbolic. No commits.

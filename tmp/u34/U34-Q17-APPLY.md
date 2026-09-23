# U34-Q17-APPLY — Q17 answers applied to 3 held Huffman lifts

Date: 2026-09-17. Implementer lane (ENC), packer role.
Wall: sibling ONLY. Reads: U34-VERIFY-R1 + Q17-ANSWERS + GAPLOG-u34
(held-lift list source; VERIFY-R1 carries no held list) + lzmesh_enc.c
+ SPECFINAL-v2 + MAILBOX tail. No LZMESH/ contact. No commits.

## Held lifts (ex GAPLOG-u34 FLUSH3/FLUSH5)

1. B-TAB — needed: small-HUF oracle bytes incl. a B-TAB-listed lane
   (L in {7,9,10}) + L00-path discriminator + lastL definition.
2. META-DEGENERATE — needed: degenerate-meta (nz=1) oracle bytes
   pinning dummy pick + two-1-bit-code shape.
3. L1-only — needed: L5/L9 oracle bytes (h1-class + e5-class at
   L5/L9, dense-VIS case).

## Q17 coverage per lift (from Q17-ANSWERS text, in-wall only)

- Leg x (6 vecs, 30B/31B): modes m=0111/m=0101 → ZERO HUFFMAN
  substreams; bo==fo (19/19, 20/20) → empty lane region. Covers
  none of the 3 lifts.
- Leg y (5 vecs, 162–795B): tok/len/dist HUF present (m=0222) but
  in-wall text files only head/tail hex + fo-bo sizes; ib NOT
  derived in-lane, no lane-index decode, no listed-lane
  identification, no pad values, no meta-header decode. Large
  vectors, not the small-HUF ask. Covers none of the 3 lifts.
- Leg z (2 vecs, 81/83B): modes 0x0000/0x0008, no HUF-content
  decode filed. Covers none of the 3 lifts.
- Rig ran alg 0xE01 on ALL legs → zero L5/L9 bytes (lift 3
  uncovered by construction).
- Floor pin (VIS-triple, soundness debt on landed CERT-COMP): leg x
  is tc=1 with matches but no token-level (ml) decode filed
  in-wall; Q17 verdicts do not pin floor 3-vs-4. Debt stays open;
  landed code untouched.

## Lift attempts

- B-TAB: NO-GO (no listed-lane bytes, no L00 discriminator, no
  lastL def). No edit.
- META-DEGENERATE: NO-GO (no nz=1 meta bytes; dummy pick unpinned).
  No edit.
- L1-only: NO-GO (zero L5/L9 oracle bytes). No edit.
- Per REFUSE-AND-REVERT: lifting without covering oracle bytes
  risks moving non-target bytes → all three correctly refused.
  lzmesh_enc.c: ZERO edits (7478 lines, intact).

## Suite counts (this run, prebuilt + fresh-link parity)

Fresh links: `cc -std=c11 -Wall -Wextra`, zero warnings; q17_enc.o
131000B = in-lane enc.o size. Fresh binaries run, parity-checked,
then removed. Fixture hashes before/after: IDENTICAL (bigcheck
rewrote identical gold bytes; no new files left).

| Harness | Prebuilt | Fresh (current src) |
|---|---|---|
| reenc IDENT h1 h2 i1 i2 j1 j3 k3 l1 | 8/8 IDENT | 8/8 IDENT |
| bigcheck (9 vecs) | ALL-OK (4 emit+frame-ok, 5 decline-agree) | ALL-OK, same split |
| ncapcheck fuzz | 400 cases, accepted=18, mismatches=0, TOTAL 0 | same |
| selftest | fails=0 | fails=0 |
| litcheck h3 i3 i4 j2 k1 k2 | 6/6 tx-dif 0 | 6/6 tx-dif 0 |
| audit_exact (8 vecs) | costs equal, ndif 18/18/0/0/18/18/24/0 | multiset pattern same |
| e5probe | SELF-CONSISTENT + FILED-MATCH | same |

## Result

- Landed this run: 0 (nothing had covering Q17 data).
- Held: 3/3 (B-TAB, META-DEGENERATE, L1-only) — all holds remain
  safe-declines; fallback handles.
- Previously landed (CERT-COMP + NCAP): undisturbed, suites green
  7/7 harnesses prebuilt + fresh.
- Gaps owed (parent/next probe): B-TAB listed-lane bytes + L00 +
  lastL; degenerate-meta bytes; L5/L9 h1/e5-class bytes; VIS-triple
  floor pin; above-cap n>65536.

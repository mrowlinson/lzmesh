# U34-Q18-APPLY — Q18 answers applied to 3 held Huffman lifts

Date: 2026-09-17. Implementer lane (ENC), packer role.
Wall: sibling ONLY. Reads: U34-Q17-APPLY + Q18-ANSWERS (in-text ONLY;
res_q18_*.json never opened) + U34-VERIFY-R1 + lzmesh_enc.c + MAILBOX
tail. No LZMESH/ contact. No commits.

## Held lifts (ex U34-Q17-APPLY)

1. B-TAB — needed: small-HUF oracle bytes incl. a B-TAB-listed lane
   (L in {7,9,10}) + L00-path discriminator + lastL definition.
   Code: u35_layout U35-BTAB decline (listed (lastL,k) -> 0).
2. META-DEGENERATE — needed: degenerate-meta (nz=1) oracle bytes
   pinning dummy pick + two-1-bit-code shape.
   Code: u35_lengths + u33_lit_huff_bits E-B6 nz<2 decline.
3. L1-only — needed: L5/L9 oracle bytes (h1-class + e5-class at
   L5/L9, dense-VIS case). Code: u35 level!=1 gate.

## Q18 coverage per lift (from Q18-ANSWERS in-text only)

- Leg (a) (4 vecs, m=0100 w1-plain, lane 0602000008 ib=1 idx=4):
  ZERO Huffman substreams (no '2' digit in any m). Filed lanes are
  RAW-shape lane+index bytes, not HUF lanes. L00 discriminator +
  lastL def explicitly owed ("bytes filed, defs owed"). Covers
  none of the 3 lifts (a2 = e5-class, see probe note below).
- Leg (b) (3 vecs, m=1110/0111, bo==fo EMPTY lane): no meta bytes
  exist anywhere (empty lane region). Oracle itself avoids
  degenerate HUF: u=1 singletons emit 23B REPEAT shapes, u=2 emits
  25B x-family shape. Proves the nz<2 DECLINE is oracle behavior,
  not a gap — nothing to emit. Lift resolves as CONFIRMED-DECLINE.
- Leg (c) (E05/E09 == E01 byte-identical on Cext1024; c3 m=0101
  non-HUF): zero L5/L9-distinct bytes; zero h1-class-at-L5/L9
  bytes (c1/c2 are u33 e5-class, c3 is plain single-token,
  tc=1/litc=95/dc=1/bo=112 = 9+95+1+6+1, no HUF digit).
- Legs (d)/(e): freeze + tile128-kill; m=0100/0000, no HUF. No
  0222-class anywhere in Q18 (13/13 vecs HUF-free).

## In-lane probe (transient, in-text recipes only, removed after)

Built transient q18probe (lzmesh_encode at 0xE01/E05/E09) on
reconstructed inputs: b1/b2/b3 exact, a1/a2 via Cext recipe,
c3 via VIS recipe, e1 = Cext(128)x32. Compared vs filed OUT_HEX:

- b1/b2/b3: IDENT 23/23/25B (u33w=0 u35w=0; run/periodic shapes).
  META decline oracle-identical on all 3; any edit breaks IDENT.
- a2 (Cext510): IDENT 80B at E01 AND E05 AND E09 via u33.
  First oracle-byte-identity proof of the e5 shape (prior
  e5probe was param-match only); Q18 E05/E09-identical claim
  reproduced in-lane. e5-class level behavior already correct.
- a1 (Cext256): DIF-len (lane RAW 262B vs oracle 76B COMP).
  Filed a1 bytes VERIFIED byte-for-byte as e5 parse
  (p1,p2,m1,m2)=(7,44,70,142): ds=256/bo=60/fo=65, lit 01..2c,
  tok ff, len 03/25/22/6d, dist 06/13 (d2=44 sb2/suf2/low3),
  lane+idx 06/02/00/00/08, footer 0008/2/4/44/2/END — every
  byte consistent. In-lane u33_scan rejects ONLY on the
  brem%q2 exact-multiple rule (186%44=10; m2=142=3*44+10).
  OUT OF LIFT SCOPE (u33 boundary, not a held lift) + remaining
  want-gates untested under relaxation -> NOT touched.
  Filed as gap A1-MODULO for parent/next round.
- c3: DIF-len (lane RAW 1030B vs 128B COMP m=0101). Plain
  single-token shape, general-scheduler territory, not a held
  lift -> gap, not touched.
- e1: DIF-len (lane RAW 4102B vs 93B m=0000 tc=6). Multi-token
  general COMP, not a held lift -> gap, not touched.

## Lift attempts

- B-TAB: NO-GO (zero HUF-lane bytes in Q18; L00/lastL defs owed
  parent-side; no Q18 input reaches u35). No edit.
- META-DEGENERATE: CONFIRMED-DECLINE (b-leg bo==fo, oracle emits
  no degenerate HUF; lane IDENT 3/3 — decline IS the oracle
  behavior). No edit (edit would break IDENT).
- L1-only: NO-GO for the gated code (zero h1-class L5/L9 bytes;
  L5/L9 fresh floor 3 admits matches the L1 cert allows, so
  lifting the gate without L5/L9 certs mis-emits). e5-class
  half already landed + now oracle-verified IDENT x3 levels.
  No edit.
- Per REFUSE-AND-REVERT: all three correctly refused/confirmed
  without edits. lzmesh_enc.c: ZERO edits (7478 lines, intact).

## Suite counts (this run, prebuilt + fresh-link parity)

Fresh links: `cc -std=c11 -Wall -Wextra -I.`, zero warnings;
q18_enc.o 131000B = in-lane enc.o size. Fresh binaries run,
parity-checked, then removed. Fixture rollup before/after:
b4168242ff1bc710... IDENTICAL.

| Harness | Prebuilt | Fresh (current src) |
|---|---|---|
| reenc h1 h2 i1 i2 j1 j3 k3 l1 | 8/8 IDENT | 8/8 IDENT |
| bigcheck | ALL-OK | ALL-OK |
| ncapcheck | TOTAL mismatches=0 | TOTAL mismatches=0 |
| selftest | fails=0 | fails=0 |
| litcheck h3 i3 i4 j2 k1 k2 | 6/6 tx-dif 0 | 6/6 tx-dif 0 |
| audit_exact | exit 0 silent | exit 0 silent |
| e5probe | SELF-CONSISTENT + FILED-MATCH | same |

Q18-probe scorecard (new this run, transient): 6/9 IDENT-or-N/A
(b1/b2/b3/a2/a2e05/a2e09 IDENT; a1/c3/e1 documented gaps).

## Result

- Landed this run: 0 code lifts (nothing had covering Q18 data
  for the gated lines). Resolved without edits: META-DEGENERATE
  -> CONFIRMED-DECLINE (IDENT-proven); L1-only e5-half ->
  oracle-verified (IDENT x3 levels).
- Held: 2/3 code gates remain (B-TAB, L1-only u35 gate) — both
  safe-declines; fallback handles.
- Previously landed (CERT-COMP + NCAP): undisturbed, suites
  green 7/7 harnesses prebuilt + fresh.
- Gaps owed (parent/next probe): small-0222 HUF bytes + L00 +
  lastL defs (B-TAB); h1-class E05/E09 bytes + L5/L9 certs
  (L1-only); A1-MODULO u33 exact-multiple rule (verified parse,
  relaxation needs parent sanction); c3 plain-single + e1
  multi-token shapes (general scheduler); VIS-triple floor pin;
  above-cap n>65536.

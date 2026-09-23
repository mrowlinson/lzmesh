# U34-Q19-APPLY — Q19 HUF bytes applied to 2 held lifts (B-TAB + u35-gate)

Date: 2026-09-17. Implementer lane (ENC), packer role.
Wall: sibling ONLY. Reads: U34-Q18-APPLY + Q19-ANSWERS (in-text ONLY;
res_q19_*.json never opened; run_q11.py/run_q17.py never opened) +
U34-VERIFY-R1 + lzmesh_enc.c + MAILBOX tail. No LZMESH/ contact.
No commits.

## Held lifts (ex U34-Q18-APPLY)

1. B-TAB — needed: small-HUF oracle bytes incl. a B-TAB-listed lane
   (L in {7,9,10}) + L00-path discriminator + lastL definition.
   Code: u35_layout U35-BTAB decline (listed (lastL,k) -> 0).
2. L1-only / u35-gate — needed: L5/L9 oracle bytes (h1-class +
   e5-class at L5/L9, dense-VIS case). Code: u35 level!=1 gate.
   (META-DEGENERATE already CONFIRMED-DECLINE ex Q18; not re-probed.)

## Q19 coverage per lift (from Q19-ANSWERS in-text only)

- 11/14 vecs carry HUF ('2' digit: 0222 x2, 2100 x6, 2221 x1,
  2110 x1, 0020 x1), each with lane_hex+ib+idx. First HUF round
  (Q18 was 0/13).
- B-TAB: listed-lane bytes FILED (ib=7 H-j2, ib=9 B-j4, ib=10 B-j5;
  full set {7,9,10} + neighbors 4/5/6) + small-HUF (H-j1 n=255
  ib=5, H-h4 m=2221, H-h1 ib=6, S-ct3072 153B 0222). BUT: inputs
  for H-j2/B-j4/B-j5/H-h1/H-h4/H-j1 are shuf/stride/runs recipes
  whose verbatim bodies live in run_q11.py (out of wall) — NOT
  reconstructible in-text. B-j4/B-j5 lanes are head/tail-only
  in-text. L00-path discriminator + lastL definition still owed
  parent-side ("ride parent-side from filed lanes") — zero def
  lines in-text. Covers the byte half, not the def half.
- L1-only: h1-class at E05 AND E09 BYTE-IDENTICAL to E01 h1 (full
  sha x2, lane ib=6/idx=6 filed) — h1 L5/L9 bytes ARE the h1
  bytes. CT(4096)@E05/E09 = NEW 91B m=0000 shape (E05==E09,
  differs from E01 162B m=0222) — first L5/L9-distinct bytes,
  but multi-token non-HUF (tc=4, general scheduler, not u35).
  e5-class E05/E09-identical already filed ex Q18 (u33 landed
  1/5/9). Covers h1-outcome at L5/L9 (n=1 input), not the cert
  predicate (dense-VIS case).

## In-lane probe (transient q19probe, in-text recipes only, removed after)

Fixtures already cover H-h1 (vec_h1 510B/gold 402B) + H-j1 (vec_j1
255B/gold 223B). CT inputs rebuilt from the in-text C recipe.

- h1@E05/E09: current emits RAW 516B tag-00 vs oracle 402B COMP
  IDENT (Q19). j1@E05/E09: RAW 261B (no oracle L5/L9 bytes for
  j1). Gap is real at the gate.
- Cert scans: h1 noquad=1 NOTRIPLE=1 norepZone=1 norepAny=0 (ONE
  rep0-2B head at 0-based P=328; L1 (P,S)-VIS misses it, S=327
  even-unvis); j1/i1/i2/k3/l1 no-triple + no-rep-anywhere;
  h2/j3 HAVE triples (L1-legal, floor 6); e5r u35want=0 (u33).
  ALL 8 reenc fixtures btab=0 (zero listed (L,k) hits; h1 lanes
  L=54/45/46/45/45/45/45/45 all unlisted).
- CT legs: CT1024/2048/3072/4096 @E01 -> RAW 1030/2054/3078/4102B
  vs oracle 99/135/153/162B COMP (m=0000/0020/0222, tc>=4);
  CT4096 @E05/E09 -> RAW 4102B vs oracle 91B m=0000. All DIF:
  multi-token shapes, general-scheduler territory, not u35.
  Correct u35 declines (massive repeats).
- Fuzz (6000 random n=16..600 over 44 syms, 2 seeds): u35want
  ~67%, B-TAB-listed hit ~7% (217+222/6000), nz1=0. The decline
  is a live ~7% coverage tax, not vestigial.

## Lift attempts

- B-TAB: NO-GO. Missing half is definitional, not bytes: no L00
  discriminator + no lastL def in-wall (code assumes lastL = own
  lane-L, unverified). Listed-lane inputs unreconstructible
  in-text, B-j4/B-j5 lanes head/tail-only. Deleting the decline
  (zero-pad emit) or emitting B-TAB values both guess blind.
  Suite-blindness: zero fixtures hit listed (L,k), so any wrong
  pad lift stays green in-lane and mis-emits vs oracle — the
  exact case REFUSE-AND-REVERT exists for. No edit.
- L1-only / u35-gate: NO-GO. Covering bytes and sound predicate
  are DISJOINT: (a) h1, the ONLY input with L5/L9 oracle cover,
  carries a rep0 head at P=328 that L5/L9 must skip — the
  dense-VIS case; L5/L9 VIS/predicate defs are open (G-VIS) and
  not delivered, so no sound L5/L9 no-take cert covers h1
  (live-init {1,1,1,1} per S3.12 + zone-check + Q28; init-0
  theory contradicts in-lane evidence, rejected). (b) The
  sound-without-VIS predicate (no-triple + no-rep-anywhere:
  j1/i1/i2/k3/l1 pass) has ZERO oracle L5/L9 cover — emitting
  COMP there is unverified, suite-blind (no harness pins E05/E09
  h1-class), and risks moving non-target bytes. Lifting the bare
  gate without certs mis-emits (h2/j3 triples take at floor 3).
  No edit.
- lzmesh_enc.c: ZERO edits (7478 lines, intact).

## Suite counts (this run, prebuilt + fresh-link parity)

Fresh links: `cc -std=c11 -Wall -Wextra -I.`, zero warnings;
q19_enc.o 131000B = in-lane enc.o. Fresh binaries run,
parity-checked, then removed. Transient probe removed; fixtures
untouched.

| Harness | Prebuilt | Fresh (current src) |
|---|---|---|
| reenc h1 h2 i1 i2 j1 j3 k3 l1 | 8/8 IDENT | 8/8 IDENT |
| bigcheck | ALL-OK | ALL-OK (prebuilt; src identical) |
| ncapcheck | TOTAL mismatches=0 | TOTAL mismatches=0 (prebuilt) |
| selftest | fails=0 | fails=0 |
| litcheck h3 i3 i4 j2 k1 k2 | 6/6 tx-dif 0 | 6/6 (prebuilt) |
| audit_exact | exit 0 silent | exit 0 (prebuilt) |
| e5probe | SELF-CONSISTENT + FILED-MATCH | same (prebuilt) |

Q19-probe scorecard (new this run, transient): h1-E05/E09 DIF-len
(documented gate gap); CT x6 DIF (general scheduler, not u35);
fuzz B-TAB rate ~7% (coverage-tax pin); h1 P=328 dense-VIS pin.

## Result

- Landed this run: 0 code lifts. Q19 delivered the byte halves
  (11 HUF vecs, listed lanes {7,9,10}, h1@L5/L9 identical) but
  both lifts are held on definitional halves Q19 does not file
  in-text: L00 + lastL (B-TAB), L5/L9 VIS/predicate cert
  (u35-gate, pinned to h1 P=328).
- Held: 2/2 code gates remain (B-TAB, L1-only u35 gate) — both
  safe-declines; fallback handles. Refusals are suite-blindness
  guarded: neither lift is green-verifiable in-lane.
- Previously landed (CERT-COMP + NCAP): undisturbed, suites
  green 7/7 harnesses prebuilt + fresh-link parity on enc.
- Gaps owed (parent/next probe): L00-path discriminator + lastL
  def (B-TAB — decodable parent-side from filed lanes); L5/L9
  VIS model covering h1 P=328 skip + L5/L9 certs (u35-gate);
  j1/i1-class L5/L9 bytes (narrow-predicate cover); CT
  multi-token shapes (general scheduler); A1-MODULO (ex Q18);
  VIS-triple floor pin; above-cap n>65536.

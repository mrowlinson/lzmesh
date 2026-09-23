# T5-FROZEN-FLIPFOLLOW — flip close-out (replay lane, port + oracle legs)

Date: 2026-09-17. Runner: replay flipfollow. Inputs: T5-FROZEN-FLIPS.md
(A10 RETRY-OWED literal-b16 + S4 FILED-WINS-provisional) + T5-FROZEN-R1.md
+ MAILBOX tail. Oracle contact: lane oracle_probe harness only, black-box
decodes (no binary inspection). No portrepo edits. No commits. No
FORBIDDEN LZMESH/ contact. Verdict owns all grading.

## 0. Legs run (21 rows, det 21/21, crash 0)

Port (port_cli dec x, DECODE_SIZE unset, 2x each): A10-lit, A10-int,
A10b, S4, S5a, A1, R1.
Oracle (oracle_probe dec e05, DECODE_SIZE exact AND exact+64, 2x each):
A10-lit, A10-int, A10b, S4, S5a, A1, R1.
Vectors rebuilt verbatim from frozen-r1/redrive.py construction
(abab 29B fields, rawB splice, patch-op semantics). Literal-vs-intent
differ at exactly one byte (off17: 01 vs 00); b16=00 confirmed no-op
(off16 already 00), so literal == b11=3f + w321=999.
Artifacts: flipfollow/RUN-flipfollow.log, flipfollow/legs-flipfollow.jsonl.

## 1. A10 verdict: PORT-WINS (truth) — filed ACCEPT wrong on both readings

- Literal leg (RETRY-OWED close): port REF det-Y, zero bytes, clean
  stderr — ALSO mismatches filed "ret=999 A*999 exact". Sub-case (a)
  (wrong-mutant rebuild gap) ELIMINATED; reading (b) (b16 typo for b17)
  stood as FILED-WINS provisional per flips §1.
- Oracle decider: intent REF @DS999 + @DS1063 (det, clean); literal
  REF @DS999 + @DS1063 (det, clean). Oracle agrees with port on BOTH
  readings — no P0-shape finding vs port.
- Per flips §1 asymmetry rule (oracle-REF = filed text wrong):
  PORT-WINS. Filed A10 ACCEPT row is corrected, never cited as accept.
  The ds=999 + d1 + run=0 combination refuses on both sides.

## 2. S4 verdict: PORT-WINS (truth) — filed ACCEPT wrong

- Port re-confirm: REF det-Y, zero bytes, clean (reproduces frozen row).
- Oracle decider: REF @DS1000 + @DS1064 (det, clean). Oracle agrees
  with port — no P0-shape finding vs port; decode-0 stays closed.
- Per flips §2 asymmetry rule (oracle-REF = filed text wrong):
  PORT-WINS at EXTENDED-equivalent. Filed S4 "ret=1000 B*1000 exact"
  row is corrected, never cited as accept.

## 3. Controls

- A10b: port REF + oracle REF @DS1000/@DS1064 — matches flips §3
  prediction (oracle-REF per C17). RECORD-ONLY stands.
- S5a / A1 / R1: IDENT ACC byte-exact on BOTH sides, port==oracle
  shas match (cfbe7d2d / 153b445d / d82c6aa1). Oracle harness healthy;
  REF legs are genuine refuses, not harness flake.

## 4. Gaps / caveats

- port_cli binary drifted since R1 freeze (md5 bdc6e2a8 -> 3b43848b;
  relink after enc land 17:00, bin 17:09). Dec source identity
  UNCHANGED (1928L/70901B, sha-prefix 549d27ab == R1 pin EXACT) and
  all 7 port legs reproduce frozen rows exactly — drift benign for
  these legs, but strictly the literal leg ran on relinked bytes.
- Oracle contract (black-box): alg e05 required (x refuse-alls);
  DECODE_SIZE mandatory; DS<truelen truncates at rc0, so every oracle
  leg ran exact + exact+64 — both agree on all 7 vectors.
- Carried (unchanged from flips §4.3): text-comp 7 + sandwich 1
  unrebuilt, period3 TRUE bytes absent, S3 ANALOG-only.

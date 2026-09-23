# Q3 FLUSH3 — task3 E2b-R1/R2 terminator legs (87 oracle decodes, 0 crash/nondet)

Bases (pinned hex in res_qe.txt): F5-n39 e01 32B modes 0x0000 (R14 OPIN ohex);
LR e05 30B modes 0x0040 (R14 PHEX). Decoded with matching alg + ds.

## Verdict for M32 T5
- R1 (modes 0x0040): oracle ACCEPTS, SAME-output, on ALL tested shapes:
  F5-native00->40 ok SAME; LR-native40 ok SAME; R=1/R=2 trailing-short
  emits ->40 ok SAME. 0x40 = LENIENT terminator (see off20).
- R2 (modes 0x0080): oracle REFUSES on ALL tested shapes (F5, LR, R=1, R=2,
  all len-walks). 0x00c0 also refused everywhere. M32 MUST NOT emit 0x80.
- LR is modes-40-NATIVE: LR->00 refused (strict requires its own shape).

## Trailing-len walks (accept + bytes)
- F5 off18 (c0, escape marker): ANY change refused x all modes (6 vals x3).
- F5 off19 (len-lo, base 16): only 0x15 ok, modes00-only, DIFF ret=39
  (out = shorter-41-run + 42s/43s tail; exact hex res_qe.txt). 00/01/02/17 ref.
  NOTE: modes40 does NOT accept the 0x15 variant (lenient only on off20).
- F5 off20 (len-hi?, base 04): modes00 accepts {04,05} SAME, refuses {00,01,03};
  modes40 accepts ALL tested {00,01,03,04,05} SAME. => 0x40 SKIPS off20 check.
- LR off15 (tok, base c7): cf+40 ok SAME; c0/47 ref (high-bit mask-ish).
- LR off17 (base 47): ALL refused (00/01/46/48 x both modes) — structural.
- LR off18 (base 04): {00,04}+40 ok SAME; {01,03,05} ref.

## Oracle emits for trailing-short (32,3,R) e01
R=1..4 ALL COMP modes 0x0000 (never 40/80): len 29..32, ds 36..39,
bo=fo 18..21, tc=2 lc=2 litc=5..8, tok 07 c0 16 0R (len-lo = R). Full hex
per R in res_qe.txt. Oracle ACCEPTS its own R=1/R=2 (of course) AND the
0x40-forgeries thereof (SAME bytes) but REFUSES 0x80-forgeries.

## M32 direction
Emit R1/0x40 freely on term shapes (oracle-identical SAME bytes); NEVER R2/
0x80 on these shapes (oracle refuses). 0x40's leniency (off20-skip) also
means: port decoding 0x40-terminated input must skip/ignore the len-hi check
to match Apple (else port-underaccept vs oracle SAME-output).

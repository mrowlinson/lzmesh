# R9 FLUSH4 — triage: null-delta, REV-8 + ZA-415 hold, zero new rows (task 4 DONE)

- Classes: (DIFF,MUT) 0 / (REV,MUT) 8 / (ZA,MUT) 415.
  Zero (DIFF,VALID), zero valid findings of ANY kind (2,240/2,240
  valid agree), zero CRASH/TIMEOUT/NONDET.
- Row-identity R8->R9: ZA added=0 removed=0; REV added=0
  removed=0; DIFF/CRASH/NONDET 0/0. R8-only 0, R9-only 0
  (closure redrive vacuous). Transitions: ZA->ZA 415,
  REV->REV 8, nothing else.
- e00 REV-8 verdict: NOT CLOSED. 8/8 still REV, all plen==raw
  on R9 port; R8 port rc=0 on all 8 (same behavior both
  rounds). M31 extends the exclusion chain to a NULL entry: u6v
  refused+reverted (0 bytes in tree), so cap (M20) + wrap lit/
  decode_len (M21) + wrap match (M23) + overlong-5B (M24) + u6v
  (M31-refused) ALL move zero carried REV rows. The P1 Q1
  exactly-N/L0 mechanism stays code-level-only (M31 T6: binary
  proof blocked by the refusal). Silent acceptance of
  oracle-refused corrupts. P1, REV-C21-gap lane work (u6v-rework).
- ZA verdict: 415 remain (e00 288 SAME / e01 49 / e05 44 /
  e09 34; byte1 108 / bit3 96 / bit1 87 / byte4 83 / swap2
  41). 10/10 smallest re-probed ZA-CONFIRMED. The P1 Q2 B1/B2
  leniency stays unlanded (B1 reject leg refuted on o79
  multi-block-L0; accept leg was already oracle-GAP per u6v
  FLUSH4). Remainder is non-slack, decoder-leniency lane, P1
  (u6v-rework: narrow B1 off oracle-accepted L0 multi-block
  shapes, decode-verify with REAL decoders incl o79).
- TRUNC verdict: stays GONE. DIFF bucket empty over all
  109,760 pairs (no both-ok divergence anywhere).
- Expansion verdict: stays GONE. DIFF empty; all 8 REV
  plen==raw (explicit re-probe); ZA port-refused. Zero
  plen>olen rows.
- Seeds: 423/423 carried mut rows byte-stable (moved 0);
  both repros byte-identical to R8 (R9R1==R8R1, R9R2==R8R2).
- Flow books: R8 ok 27,787 -> R9 27,787; ref 81,550 -> 81,550.
  Sanity exact.
- Repros: 2/2 live-verified (R9R1 rev-carried-e00 51B: oracle
  refused / port ok 100B; R9R2 za-mut 23B: oracle ok / port
  refused) + manifest.json.
- Next: FUZZDEC-R9.md (task 5).

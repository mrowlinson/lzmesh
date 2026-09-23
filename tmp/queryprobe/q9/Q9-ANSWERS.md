# Q9-ANSWERS — packer oracle encode legs (pack3)

Owner: enc-pack3 runner. Date: 2026-09-17. No commits.
Request: Q9-REQUEST.md (21 encodes + 2 provisions, cap 60).
Oracle: /usr/lib/libcompression.dylib compression_encode_buffer, alg 0xE01
(canonical full level; e00 excluded as fast-level outlier per rig README;
e01 reproduces S3.13 spec bytes). Rig: tmp/queryprobe/oq.py encode/verdict/parse_comp.
Replica record: host MacBook-Pro.lan, arm64, libcompression.dylib system;
vectors hand-built per Q9-REQUEST (no corpus seed); encoder deterministic per
rig anchors (no replica double-encodes spent).
Mode-tag code: 0=RAW, 1=REPEAT, 2=spec-HUF. mode column: container-raw -> RAW(0);
container-comp -> footer0 low2 (rig README: mode=low2, e01+ emits m0/m1/m2).
Decodes are roundtrip checks only, NOT budgeted. Budget = lines in enc.log.

FLUSH LOG: appended per leg.

## Leg (a) results (alg=0xE01)

| id | n | outlen | sha12 | kind | ds | bo | fo | modes | low2 | m1 m2 m3 m4 | hib | end_ok | rt | mode |
|----|---|--------|-------|------|----|----|----|-------|------|-------------|-----|--------|----|------|
| a01 | 1 | 7 | 12350ded0afb | raw | 1 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a02 | 2 | 8 | 3cf2c5b1e58e | raw | 2 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a03 | 3 | 9 | afdc67606063 | raw | 3 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a04 | 4 | 10 | 87dc4efaeeca | raw | 4 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a05 | 5 | 11 | 7d40237d1e2c | raw | 5 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a06 | 6 | 12 | e326679e841c | raw | 6 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a07 | 7 | 13 | 62272fa8e14b | raw | 7 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a08 | 8 | 14 | 961070c0c7d6 | raw | 8 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a09 | 9 | 15 | 77258ef29d68 | raw | 9 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a10 | 10 | 16 | 83a6b68b39c4 | raw | 10 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| a11 | 5 | 11 | 5ace086173a7 | raw | 5 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| c11 | 11 | 17 | fe0aad9aa6c8 | raw | 11 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| c05 | 5 | 11 | 234a5569cf5d | raw | 5 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |

### Raw hex leg (a)

#### a01 in[1]: 41
out[7] sha12=12350ded0afb kind=raw:
```
00 01 00 00 00 41 ff
```

#### a02 in[2]: 41 41
out[8] sha12=3cf2c5b1e58e kind=raw:
```
00 02 00 00 00 41 41 ff
```

#### a03 in[3]: 41 41 41
out[9] sha12=afdc67606063 kind=raw:
```
00 03 00 00 00 41 41 41 ff
```

#### a04 in[4]: 41 41 41 41
out[10] sha12=87dc4efaeeca kind=raw:
```
00 04 00 00 00 41 41 41 41 ff
```

#### a05 in[5]: 41 41 41 41 41
out[11] sha12=7d40237d1e2c kind=raw:
```
00 05 00 00 00 41 41 41 41 41 ff
```

#### a06 in[6]: 41 41 41 41 41 41
out[12] sha12=e326679e841c kind=raw:
```
00 06 00 00 00 41 41 41 41 41 41 ff
```

#### a07 in[7]: 41 41 41 41 41 41 41
out[13] sha12=62272fa8e14b kind=raw:
```
00 07 00 00 00 41 41 41 41 41 41 41 ff
```

#### a08 in[8]: 41 41 41 41 41 41 41 41
out[14] sha12=961070c0c7d6 kind=raw:
```
00 08 00 00 00 41 41 41 41 41 41 41 41 ff
```

#### a09 in[9]: 41 41 41 41 41 41 41 41 41
out[15] sha12=77258ef29d68 kind=raw:
```
00 09 00 00 00 41 41 41 41 41 41 41 41 41 ff
```

#### a10 in[10]: 41 41 41 41 41 41 41 41 41 41
out[16] sha12=83a6b68b39c4 kind=raw:
```
00 0a 00 00 00 41 41 41 41 41 41 41 41 41 41 ff
```

#### a11 in[5]: 00 00 00 00 00
out[11] sha12=5ace086173a7 kind=raw:
```
00 05 00 00 00 00 00 00 00 00 ff
```

#### c11 in[11]: 41 41 41 41 41 41 41 41 41 41 41
out[17] sha12=fe0aad9aa6c8 kind=raw:
```
00 0b 00 00 00 41 41 41 41 41 41 41 41 41 41 41
ff
```

#### c05 in[5]: 41 42 43 44 45
out[11] sha12=234a5569cf5d kind=raw:
```
00 05 00 00 00 41 42 43 44 45 ff
```


### Fault probe: c11 (n=11 alleq) x levels (suite-fault headroom)

- c11 @0xe00: outlen=17 sha12=fe0aad9aa6c8 kind=raw ds=11 rt-ok mode=RAW(0) hex=00 0b 00 00 00 41 41 41 41 41 41 41 41 41 41 41 ff
- c11 @0xe05: outlen=17 sha12=fe0aad9aa6c8 kind=raw ds=11 rt-ok mode=RAW(0) hex=00 0b 00 00 00 41 41 41 41 41 41 41 41 41 41 41 ff
- c11 @0xe09: outlen=17 sha12=fe0aad9aa6c8 kind=raw ds=11 rt-ok mode=RAW(0) hex=00 0b 00 00 00 41 41 41 41 41 41 41 41 41 41 41 ff

### Verdict leg (a): NEITHER — no flip
- a01..a10 + a11: ALL container-RAW (outlen n+6, tag 00, verbatim + END).
- c05 control: RAW as predicted (both readings) PASS.
- c11 control: RAW, predicted REPEAT under BOTH readings FAIL.
- Per Q9-REQUEST decision rule (controls MUST match else no ruling): NOT a
  ruling for A or B. No split either (unanimous RAW) — the leg's shared
  assumption (n=11 alleq yields byte-visible REPEAT) is refuted at the
  container layer, identically at all 4 levels (fault probe: same sha12).
- Precedence (S5.5 alleq-gate vs n<=10 floor order) NOT decided by this leg:
  container framing goes RAW-store for n<=11 regardless of content, so no
  token-mode tag is byte-visible. Owner re-scope needed (e.g. force COMP
  framing / larger-n boundary hunt — NOT run here, out of request scope).
- FLUSH leg-(a) done. Budget used: 16 (13 + 3 fault-probe).

## Leg (b) results (alg=0xE01)

| id | n | outlen | sha12 | kind | ds | bo | fo | modes | low2 | m1 m2 m3 m4 | hib | end_ok | rt | mode |
|----|---|--------|-------|------|----|----|----|-------|------|-------------|-----|--------|----|------|
| b1 | 51 | 57 | 54e3d4614810 | raw | 51 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| b2 | 51 | 57 | 4e58eb797786 | raw | 51 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| b3 | 51 | 57 | f80b878bafe9 | raw | 51 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| b4 | 51 | 57 | 48c80dd8b436 | raw | 51 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |

### Raw hex leg (b)

#### b1 in[51]: 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b 1c 1d 1e 1f 20 21 22 23 24 25 26 27 28 29 2a 2b 2c 01 02 03 04 05 06 07
out[57] sha12=54e3d4614810 kind=raw:
```
00 33 00 00 00 01 02 03 04 05 06 07 08 09 0a 0b
0c 0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b
1c 1d 1e 1f 20 21 22 23 24 25 26 27 28 29 2a 2b
2c 01 02 03 04 05 06 07 ff
```

#### b2 in[51]: 07 06 05 04 03 02 01 2c 2b 2a 29 28 27 26 25 24 23 22 21 20 1f 1e 1d 1c 1b 1a 19 18 17 16 15 14 13 12 11 10 0f 0e 0d 0c 0b 0a 09 08 07 06 05 04 03 02 01
out[57] sha12=4e58eb797786 kind=raw:
```
00 33 00 00 00 07 06 05 04 03 02 01 2c 2b 2a 29
28 27 26 25 24 23 22 21 20 1f 1e 1d 1c 1b 1a 19
18 17 16 15 14 13 12 11 10 0f 0e 0d 0c 0b 0a 09
08 07 06 05 04 03 02 01 ff
```

#### b3 in[51]: 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b 1c 1d 1e 1f 20 21 22 23 24 25 26 27 28 29 2a 2b 2c 01 01 01 01 01 01 01 01
out[57] sha12=f80b878bafe9 kind=raw:
```
00 33 00 00 00 02 03 04 05 06 07 08 09 0a 0b 0c
0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b 1c
1d 1e 1f 20 21 22 23 24 25 26 27 28 29 2a 2b 2c
01 01 01 01 01 01 01 01 ff
```

#### b4 in[51]: 01 01 01 01 01 01 01 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b 1c 1d 1e 1f 20 21 22 23 24 25 26 27 28 29 2a 2b 2c
out[57] sha12=48c80dd8b436 kind=raw:
```
00 33 00 00 00 01 01 01 01 01 01 01 01 02 03 04
05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14
15 16 17 18 19 1a 1b 1c 1d 1e 1f 20 21 22 23 24
25 26 27 28 29 2a 2b 2c ff
```


### Verdict leg (b): pads NOT pinned — all 4 container-RAW
- b1..b4: ALL container-RAW (outlen 57 = n+6, tag 00, rt-ok). Predicted
  spec-HUF(2) under both readings — MISSED at container layer.
- Pads: NONE — raw framing carries verbatim bytes only, no lanes, no
  Q00/R02 residue observable. H2 stale-window map: no data.
- Rollback taken/not: NOT distinguishable in-wall (container-RAW is
  consistent both with rollback-taken and with size-driven RAW-store;
  no HUF bitstream emitted to inspect). H1 gate margin: no data.
- len[44] provisions (b1, b3): NOT provisionable in-wall — no HUF table
  bytes emitted; oracle-internal code lengths not observable from
  RAW-store output. GAP (owner: needs COMP-framed T5-shape input or
  oracle-internal dump; NOT run here, out of request scope).
- Proposed-P-T5: b1 output bytes (verbatim RAW-store) recorded above;
  usable as COUNT-REPLAY golden IFF oracle-suite T5 input == b1 shape
  (unverifiable in-wall — T1/T5 canonical inputs not defined in-wall).
- No fault-probe spent: size economics (COMP framing+table ~100B+ vs
  RAW 57B for 51 high-entropy bytes) + leg-(a) byte-identical
  cross-level probe make a level effect implausible; leg (b) has no
  control rule, so this is a complete (negative) answer, not a fault.
- FLUSH leg-(b) done. Budget used: 20.

## Leg (c) results (alg=0xE01)

| id | n | outlen | sha12 | kind | ds | bo | fo | modes | low2 | m1 m2 m3 m4 | hib | end_ok | rt | mode |
|----|---|--------|-------|------|----|----|----|-------|------|-------------|-----|--------|----|------|
| c1 | 11 | 17 | 964cf09b776a | raw | 11 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| c2 | 12 | 18 | 24b3c7d561d4 | raw | 12 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| c3 | 13 | 19 | 46dd1411705b | raw | 13 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |
| c4 | 14 | 20 | 641daaa3e08c | raw | 14 | - | - | - | - | - - - - | - | True | rt-ok | RAW(0) |

### Raw hex leg (c)

#### c1 in[11]: 41 42 43 44 45 46 47 48 49 4a 4b
out[17] sha12=964cf09b776a kind=raw:
```
00 0b 00 00 00 41 42 43 44 45 46 47 48 49 4a 4b
ff
```

#### c2 in[12]: 41 42 43 44 45 46 47 48 49 4a 4b 4c
out[18] sha12=24b3c7d561d4 kind=raw:
```
00 0c 00 00 00 41 42 43 44 45 46 47 48 49 4a 4b
4c ff
```

#### c3 in[13]: 41 42 43 44 45 46 47 48 49 4a 4b 4c 4d
out[19] sha12=46dd1411705b kind=raw:
```
00 0d 00 00 00 41 42 43 44 45 46 47 48 49 4a 4b
4c 4d ff
```

#### c4 in[14]: 41 42 43 44 45 46 47 48 49 4a 4b 4c 4d 4e
out[20] sha12=641daaa3e08c kind=raw:
```
00 0e 00 00 00 41 42 43 44 45 46 47 48 49 4a 4b
4c 4d 4e ff
```


### Verdict leg (c): Test4 domain NOT pinned — byte-RAW x4, no tok signal
- c1..c4 (n=11..14 mixed): ALL container-RAW (outlen n+6, tag 00, rt-ok).
  Predicted byte-mode spec-HUF(2) — MISSED at container layer, incl. c4
  (n=14, where tok reading expects HUF).
- Per Q9-REQUEST rule ("byte-RAW outputs would REFUTE our byte oracle and
  re-scope Test4"): the byte-mode predictions AS CONTAINER-LAYER CLAIMS are
  refuted; Test4 needs re-scope. The tok-domain reading is NOT confirmed
  either — no HUF bytes emitted, no tok counts observable in-wall from
  RAW-store output.
- P-T1 provision: NOT provisionable — T1 canonical input not defined
  in-wall. GAP.
- P-T5 provision: b1 output bytes (leg b) serve as PROPOSED P-T5 only,
  conditional on oracle-suite T5 input == b1 shape (unverifiable in-wall). GAP.
- FLUSH leg-(c) done. Budget used: 24.

## Rollup
- Leg (a) precedence: 13 encodes + 3 fault-probe. NEITHER, no flip.
  Precedence decided? NO (container RAW-store for n<=11 all content,
  byte-identical all 4 levels; c11 control missed under both readings).
- Leg (b) T5 pads: 4 encodes. Pads pinned? NO (all container-RAW, no
  lanes/pads; rollback + len[44] unobservable in-wall).
- Leg (c) T1/T5 replay: 4 encodes. COUNT-REPLAY byte-ident unblocked? NO
  (c1-c4 all container-RAW; P-T1/P-T5 true provisions gapped; only
  conditional b1 RAW-store bytes recorded).
- Cross-leg finding: container framing (RAW-store vs COMP) masks S5.5
  token-layer mode selection for all Q9 vectors (n<=51); every Q9
  prediction miss is at the container layer. Owner re-scope: COMP-framed
  vectors (larger n / lower entropy) or oracle-internal dumps needed for
  H1/H2/Test4/precedence.
- Budget used: 24/60 (enc.log: 13 leg-a + 3 c11 fault-probe + 4 leg-b +
  4 leg-c). Provisions delivered: 0 true (2 conditional/gapped).
- Gaps: (1) level unspecified in-wall — ran e01, qualified; c11 probe
  showed level-independence at n=11. (2) Replica/seed record: no in-wall
  copy found outside forbidden rounds — own record in header (host/lib/
  hand vectors/determinism-per-rig). (3) len[44], rollback flags,
  tok modes, T1/T5 canonicals: unobservable/undefined in-wall.

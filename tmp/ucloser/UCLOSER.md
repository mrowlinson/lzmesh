# UCLOSER — named-U-item closer (0xE05 live host, own harness)
Style: numbers first, terse fragments. Tags: MEASURED / INFERRED+chain / APPLE-DOC.
Host: macOS 27.0 26A428, dec_scratch=65536 enc_scratch=1388428 [MEASURED].
Harness: ucloser.c (enc/walk/dec/deccut, <compression.h>, 0xE05), dump.py (S2/S3), gen_*.py. All own, dir only.
Walk: 17/17 MATCH (14 single 0B..1000B + periods + rand + text; 3 multi 8/6/1blk 500KB). C+py agree. Threshold 21 RAW / 22 COMP. [MEASURED]

## TERM U4: empty-ff cap0 — CLOSED (behavior) + ambiguous by construction
- 27 trials. ff cap0/1/2/10/1028 → ret0 mlen0 (5/5). Empty-src 0B cap0/1/2 → 0/0 (3/3). Bad/00/01 cap0/1 → 0/0 (10/10). ff+trail (00,000102,HELLO) cap0/5 → 0/0 (6/6). A1 cap0→0/0, cap1→1/1, cap2→1/1. [MEASURED]
- Verdict: empty stream ret0 all caps. Success (0B) vs failure indistinguishable (ret0, mlen0, no writes). END→written (written=0) consistent. Cap0 question untestable by construction (no signal separates 0-success vs 0-fail). Behavior CLOSED, distinguishability NARROWED (impossible).

## TERM U5: trails >1B / valid after END — CLOSED first-END-stop
- 104 trials (4 bases A1/R1K/TXT/M8 × 13 trails × exact+huge). All ret==exact Y. [MEASURED]
- Trails: 00/FF/02 1B; 00x2/00x7/00x8; ABx100; badmix7; rawZ+FF; rawZ-noFF; A1full-after; 01-trunc2; 00x1024. Lengths 1..1024, incl valid raw+FF + full stream + trunc headers. Ignored all.
- Verdict: first END stops. Bytes after ignored regardless length/content/validity. CLOSED.

## TERM U6: bad-tag shapes — CLOSED all 253, truncation rule
- 566 trials. 253 tags 02-FE +FF pos0 cap0/1 → 0/0 all (506). Bad alone (5 samp) → 0/0. [MEASURED]
- Prefix+bad+FF: raw1+bad (02/03/7f/fe) cap0→0/0, cap1→1Y (quirk), cap2/huge→0 mlen1. Craft3 bad1 (02/fe): cap100→100Y, cap350/2000→0 mlen100, cap50→50Y. Bad2: cap300→300Y, cap350/2000→0 mlen300. M8 bad1 (02/fe): cap16573→16573Y, cap500k/2M→0 mlen16573, cap1000→1000Y. Bad0+raw → 0/0 all caps. Bad after END → ignored (ret1). [MEASURED]
- Raw payload all 256 byte values decodes (tags inside payload not tags). All256+bad: cap256→256Y, cap2000→0 mlen256. [MEASURED]
- Verdict: 02-FE all invalid pre-END every position. Termination = truncation rule (written iff written==cap else 0; raw byte-granular, cmp block-atomic + C7-passing complete contribute; undersized cap→cap Y). Post-END ignored. C7: 1 following byte (even bad value) lets complete cmp contribute (M8 bad1 mlen16573 vs blk0end trunc mlen0). CLOSED.

## TIEBREAK U1: len3-D672 vs thresh7 — CLOSED artifact + distance-dependent thresh
- 93 inputs (36 unique det, x3=0 cap_ok, A100+F0+P+F1+P+S) + 50 det iters. 0 len3 taken (0/93 incl 55 rand). [MEASURED]
- Thresh (TAKEN=dis≥1): D8/12/40/200: L5,6 NOT (tok3 dis0), L7,8 TAKEN (tok4 dis1 sym07/0B/17/27). 16/16. D300/400/600: L7 NOT, L8 TAKEN (sym2B/2F/37). 6/6. D800: L7/8/9 NOT, L10/12 TAKEN. D1000: L5-9 NOT, L10/12/16/20 TAKEN (sym37). Det 10 iters 5/5 cases (D12L6/L7, D1000L6/L9/L10). Walk 35/35 MATCH. [MEASURED]
- Rand control D1000L6 5 seeds + hunt 50 seeds → 0/55 dis (tok2 dis0). TIEBREAK single len3 (e1/sym37) not reproduced. [MEASURED]
- Verdict: len3 random-filler artifact (single case, 0/93 here). Structured (no rand) threshold holds but distance-dependent (7 ≤200, 8 at 300-600, 10 at 800-1000), refines R-TB3 flat-7. Suffix-D672 moot (no len3 to confirm). CLOSED.

## TIEBREAK U2: decoder suffix width — CLOSED s (S3.11.a correct)
- Single-dist encoder payloads (own repro): s1 D12 02 (2b), s2 D40 05 (3b), sb4 D200 19 (5b), sb6 D600 4B (7b). Bit sb=1 always. [MEASURED]
- Multi-dist 35× sym18 (sb3, D57/65/73/81/89 cycle, x3=0, n2581): tok REPEAT 35×EE, dis REPEAT 35×18, len HUFFMAN, lit RAW 2021. Lanes [13,5,5,4,4,4,5,4] idx4. Roundtrip 2581Y. Det 3/3 sha343a2d086627f5eb. [MEASURED]
- Suffix brute-force 8 lanes: width3 (s) hits 8/8 (offs 83,18,18,15,15,15,21,17, all 5/4 suffixes match expected Ds). Width4 (s+1) hits 0/8. [MEASURED]
- Verdict: encoder writes sb bits (not sb+1). Single-dist 02/05/19/4B = s + stale bit 1<<sb (rollback, S5.5.b) mimicking leading1. [INFERRED chain: multi s firm + single bit-sb=1 consistent both + rollback leaves stale; TIEBREAK s+1 misreads stale.] Decoder reads s (roundtrip correct 35-dist; s+1-read would misalign after 1st/lane → wrong Ds → wrong bytes, but 2581Y). [INFERRED chain.] S3.11.a CORRECT. CLOSED.

## TERM U1: mid-bitstream fail order — NARROWED partial (3 classes)
- 22 trials. Header/footer invalid (C2 ds0, C4 bo8, C5 bo>fo, C7 fo17, C8 tok0, C12 dis>tok, mode-res, RAW ds0, lit5000): 11/11 → 0/0 fast (no writes). [MEASURED]
- Tok1000 (C8-C12 pass, replay C16): 0 + silent full 2581 (cap==written→0, no quirk). Len1000 (C pass, lanes short): 0/0 (look-ahead, pre-replay). [MEASURED]
- Verdict: order C8-C12 → look-ahead → replay (C16 after writes). Validation fails lack quirk (vs bad-tag/trunc quirk). Full 21-constraint matrix + 8B-vs-C7 + Kraft still open (needs extensive crafting). NARROWED (needs validation-matrix).

## TERM U2: RC-splice reject — NARROWED first-byte chain
- RC raw100+R1K+FF: cap1100/5000→0 mlen100; cap100→100Y; cap50→50Y. CR R1K+raw10+FF: 1010Y both caps. R1K lit1 tok07 len999. [MEASURED, reproduces R4]
- Verdict: RC rejects (compressed after raw), CR decodes (asymmetric). [INFERRED chain: first-byte S4.1 (offset100≠0, lit1 unconsumed) → C18 (0≠1) + C17 (1099≠1100) → 0, mlen100 raw prefix.] Needs lit0-splice control to prove (lit0 after raw should decode). Replay out of scope. NARROWED.

## TERM U3: single build — NARROWED (only host)
- Host only (27.0 26A428). No second Apple build (download/out of scope closer live-host). [MEASURED host.]
- NARROWED (needs 2nd build, R3.41).

## TIEBREAK U3: rep ties — NARROWED absence (no proof)
- 36 files / 155 toks: new50, rep0 105, rep1/2/3 0. No rep ties observed. [MEASURED]
- Impossibility argument (intermediate updates recent; cover needs overlap conflict) stands. [INFERRED, TIEBREAK §7.]
- NARROWED (needs proof; exhaustive search infeasible black-box).

## TIEBREAK U4: hash length — NARROWED (≤7B/multi, not separable)
- D12L7 TAKEN (dis1): P1==P2 (5051..56), 8th F1[0]=0B vs S[0]=00 differ. 7B taken despite 8th differing → hash ≤7B or multi (8B alone would miss). [MEASURED, reproduces Note.]
- 7B-hash vs 4B+min7 same output (L≤6 skip both). NARROWED (needs static/hash-table, not separable black-box).

## TIEBREAK U5: min9 vs min7 — CLOSED (min7 all levels, min9 none)
- Level sweep D12 L5-10 (24 trials, all MATCH): 0xE00 all NOT (tok1 dis0, encl79-82, literals-only). 0xE01/05/09 threshold 7 (L5,6 NOT tok3 dis0; L7-10 TAKEN tok4 dis1, encl53/54/55/55/55/55 identical). [MEASURED]
- Verdict: min7 at 1/5/9, none at 0, min9 at none. S3.9.c min9 contradiction stands (method/construction differs or incorrect, not level-dependent). CLOSED.

## Totals
- ~920 trials (walk17 + U4 27 + U5 104 + U6 566 + U1 143 + U2 8 + U5l 24 + U1v 22 + U2t 7 + hash/rep analysis). 0 pok≠1 (no ret>cap, no silent-corrupt in these).
- CLOSED: TERM U4/U5/U6, TIEBREAK U1/U2/U5. NARROWED: TERM U1/U2/U3, TIEBREAK U3/U4.
- Files: ucloser.c, dump.py, walk_*.py, u4/u5/u6*.py, u1_*.py, u2_*.py, u5_levels.py, *_out.txt, UCLOSER.md (this).

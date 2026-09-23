# GAPLOG-pack9 — packer PACK9: E5-PARSE + H1-PAYLOAD (11/13 → 13/13)

Owner: enc-pack9. Scope: close last 2 DIFs (e5 2-token, h1 HUF)
via `lzmesh_encode` (0xE01). No commits. No oracle runs (Q15
filed bytes ONLY).
Wall: sibling ONLY. Reads: GAPLOG-pack8 + Q15-ANSWERS + SPECFINAL-v2
§5.5/§5.6/§3.12/S3.7/S3.8/S3.3 + lzmesh_enc.c (emission work
allowed, throwaway-first). FORBIDDEN: LZMESH/, evidence, ALL other
lanes/rounds/pins. Encodes spent: 0.

## FLUSH1 — Task-1 E5-TRACE (golden FULLY decoded, no enc edits yet)

E5 golden (80B): tag01 ds510 bo64 fo69 modes0x0008 tc2 lc8
litc44 dc2. mstr lit0 tok1 len0 dist0 (tok-REPEAT).
Body: lit44 @9..53 (01..2C) + tok1B @53 (ff) + len8B
@54..62 (032522ff6b010000) + dist2B @62..64 (0613) +
region5B @64..69 (06 | 02000008, ib1).

Token decode (S3.9 sel7=new len24..31, S3.10 esc3/esc31):
- tok0=tok1=0xff: lit3-esc + mc31-esc.
- t0: lit=3+3=6, mc=31+0x25=68, ml=70.
- t1: lit=3+0x22=37, mc=31+0x16b=394, ml=396
  (u32 holds REST: value=escape+u32; S3.10 "return escape+extra"
  with extra:=u32; "Value 255" = rest-255. S3.13 mc16777213
  recheck: 7+0x00fffff6 CONFIRMS escape+u32.)
Dist: 0x06->d7 (sb0), 0x13->sb2/low3/suf2->d44.
Suffix: slot1 -> lane1 1B (0x06: suf2 + PAD1=1, hi0).
Parse: t0 = 7 lits (01..07: +1 pre-emit + 6) + d7/ml70
(pos7..76, extends 7B into B-block: B[0:7]==01..07);
t1 = 37 lits (08..2C) + d44/ml396 (pos114..510).
Coverage: 1+6+37+70+396=510 EXACT.
RULE FOUND: total = 1 + sum(lit VALUES) + sum(ml); S3.10
"lit_run=lit-1" is a spec slip (u18/u19 agree: u18 lit=p-1
gives 1+(p-1)=p lits; u19 lit0->0/lit1->1).

Mis-parse verdict: BOTH tokens (we emit RAW; no multi-token
arm exists). Fix = new shape arm (2-concat periodic),
throwaway-first, placed AFTER all existing arms (steal-proof).

## FLUSH2 — Task-1 E5-FIX (e5 IDENT, 12/13, landed)

Arm u33 SHAPE-E5 (appended, ~500 lines + 3-line wiring after
u32): Axa++Bxb sequential (p1 4..8, p2>=9 cap 2048, a,b>=2),
t0 = p1 lits + d=p1/m1=a*p1, t1 = (p2-p1) lits + d=p2/m2 to
end, tok ff/ff REPEAT, len-RAW, dist-RAW, lane1-1B + ib1-4B.
Gates: sequential (gap-take-free PROOF), floors, long-take x2,
take#1 u12_slots_clean, take#2 dense-VIS last-writer dual-hb
ANALOG, no-backext-1, lit-rollback via pack1 bits, comp_keep.
Debug: take2 first failed (slots_clean i!=S rule wrong for
S2=70: same-byte i=0..63 collide); FIX = last-writer-wins
(fail iff i>S2), e5-PROVEN (slot reads 70, generalizes
slots_clean whose S=0 makes i>0 == i!=0).
Proto sweep: e5 IDENT first-try after fix; other 12 unchanged
(11 IDENT + h1 DIF). Landed identical (diff-clean), warning-
free. 12/13 = 92.3%.

## FLUSH3 — Task-2 H1-FIX (h1 IDENT, 13/13, landed)

Decode (throwaway h1decode.py): ib6 lanes[54,45,46,45,45,45,45,
45]=370+6idx; meta[2,0,0,0,0,2,1,0..] no-align, bitmap 0x3F,
48 vals -> 01-07:5, 08-1f:6, 20-2c:5 (Kraft exact); 510 syms
== input order i%8; pads ALL 0 (distc=0; all (lastL,k)
B-TAB-unlisted -> L00-vs-not undetermined, output 0 either
way); total bits 2927 < 4080 kept.
Solver probe: pack1_lengths == golden EXACT (ndif 0);
u4_build diverges (18 DIFs, tie-break) -> u35 uses pack1
ONLY (u4 never for HUF bytes: gap note).
Cert: h1 maxrun 3 (one 3-run at 328: step2-zone even P ->
MISS), no repeated triple (max ml 2 < 4 <= floor (3,7]),
L1 rep0-only+hash. Rule: decline iff head at P<=257.
Arm u35 SHAPE-H1 (L1-only, emit takes level + re-certifies):
freq -> pack1 lengths/canon -> meta -> vals -> lane bit
counts -> kept (bits<8n) -> pads (decline iff B-TAB-listed:
U35-BTAB) -> index_pack -> bo/fo -> tok c0 + len bytes ->
lanes direct-to-dst two-pass -> footer (1,lc,n,0) + END.
Proto2 sweep: h1 IDENT FIRST TRY; 13/13. Landed identical
(diff-clean), warning-free. 13/13 = 100%.

## FLUSH4 — Task-3 RESWEEP (13/13 IDENT = 100%, battery re-green)

Landed `enc_pack9_final.o` full sweep (Q15 filed + carryovers):

| vec | gold | emit | verdict |
|-----|------|------|---------|
| d06 | 23B | 23B | IDENT |
| f1 | 29B | 29B | IDENT |
| f2 | 32B | 32B | IDENT |
| f3 | 49B | 49B | IDENT |
| f4 | 25B | 25B | IDENT |
| e5 (C-exact) | 80B | 80B | IDENT (u33, new) |
| h1 (SHUF7) | 402B | 402B | IDENT (u35, new) |
| r43 | 30B | 30B | IDENT |
| d8 | 36B | 36B | IDENT |
| d9 | 42B | 42B | IDENT |
| t5a | 57B RAW | 57B | IDENT |
| t5b | 84B | 84B | IDENT |
| h6 (T5) | 84B | 84B | IDENT |

Battery: `run_pack9_battery` (pack7 runner rebuilt vs landed)
ALL-OK 14/14 (selftest + 5 counts + S3.3 + empty-region +
dist 7/7 + h6 x5). 2 pre-existing throwaway-only warnings
unchanged. Enc warning-free.
Level smoke: e5 L0->RAW, L1/L5/L9->80B COMP (level-free emit:
same bytes); h1 L1->402B, L0/L5/L9->RAW (L1-only gate).
All terminate, valid framing.
Identity 100% (target met). Goldens rt-ok (Q15) -> our IDENT
bytes decode by transitivity (no in-wall decoder; testlane
walled).

## VERDICT-line (pack9)

- Byte-identity: 13/13 (pack8: 11/13). New IDENT: e5 (u33),
  h1 (u35). DIFs: NONE.
- T5 DONE (pack8, still green). E5 DONE (2-token class for
  concat-sequential). H1 DONE (L1-no-take lit-HUF class).
- u34-ready? YES for scheduler integration: last 2 DIFs closed
  with narrow proved arms; u34 owns generalization (gaps 1-7).
  Multi-token + HUF-payload paths now have byte-exact precedent.
- Q16? NO new queries needed: all vectors IDENT from filed
  bytes. (Optional future Q: e5-class L5/L9 + skewed-T5 p33..56
  + U3 listed-lane discriminator — all generalization, not
  identity.)
- Runners (throwaway, exit 0): dissect_pack9.py, h1decode.py,
  probe_pack9_solver.c, probe_pack9_u33dbg.c, run_pack9_one.c,
  run_pack9_sweep_*.py, run_pack9_battery.c, smoke_pack9_lv.c,
  u33_sect.c, u35_sect.c, enc_pack9_proto/p2.*. Enc edits: u33
  + u35 sections + 6-line wiring. No commits. 0 encodes.

## Gaps (owed, parent-side, ordered)

1. u33 L5/L9 unverified (fires, E01-IDENT; oracle L5/L9 parse
   unprobed) + take#2 hb-dual is ANALOG (post-hoc verified).
2. u33 class narrow: sequential-only (general-A/B gap takes),
   p2<=2048 (U33-P2CAP), both-tok-ff + long-take required.
3. u35 L1-only (L5/L9 no-take certs unbuilt); n<=4096
   (U35-NCAP); B-TAB-listed lanes declined (U3 discriminator
   still open); meta-degenerate (E-B6) declined.
4. u4 PM solver NOT oracle-identical on ties (18-DIF probe);
   never use for HUF bytes (pack1 only). Callers of u4_build
   for rollback estimates: audit owed (u34).
5. S3.10 spec slips PROVEN: "lit_run=lit-1" should be lit
   (total = 1 + sum lit-values + sum ml; e5+u18+u19 agree);
   "Value 255" = rest-255 (value = escape+u32; e5+S3.13 agree).
6. Pack2 43B-body source still parent-owed (pack8 gap-3).
7. Q11 BODY -1B erratum restated (pack8 gap-6).

## VERDICT (pack9): 13/13 IDENT (100%); battery 14/14; BOTH
DIFs CLOSED (e5-parse, h1-payload); no new queries needed.

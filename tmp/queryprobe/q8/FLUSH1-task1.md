# Q8 FLUSH1 — task1 reads done (2026-09-17)

## Reads (all in-allow)
- COMPVERIFY-R20.md §3: B2-OVERLONG-REFUSE — 0/9 replicas + 4/29 twin-diverges (u=2,3,4,18), framing-validated, twin-controls green.
- B2-R20.txt: verdicts ONLY, zero hex bytes. Replica/twin vectors NOT in-wall.
- SPECFINAL-v2.md S3.10: decode_len escape+extra, FF->u32le chain. No over-long reject clause = MUST-accept arbitration under test.
- DECISIONS.md M35-T5 c19: 5 over-long (match u8/u254/u254-short, lit u16/u254) + 5 1B twins + 2 u255 floors: port 12/12 + ORACLE 12/12 ACCEPT byte-exact. M24-T6 u6q P1: e00 5B-overlong u<=254 -> C16-FAIL (refuse arm, still in tree? c19 accept-only overlays for non-e00?).

## Reconstruction plan (no exact R20 bytes in-wall)
- FLIP n31 [A14,X2,B14,Y1] = "A"*14+"X"*2+"B"*14+"Y" x e01/e05/e09. Expect oracle-native 31B tag01 ds31 bo=fo=20 modes0 3/3/5/0 (R20 §2 pin). Forge: first-len u 0x04 -> FF+u32le (bo/fo 20->24, 35B). Pin-match = exact-shape rebuild.
- u19n24 = "A"*12+"B"*12 (M22-T5 pin: ds24 bo14 fo14 lit 41 42 tok 07 47 len 02). Forge on u=0x02.
- L2R5 rawlen44 u=0x02: input def OUT-OF-WALL. Analog-shape probe only, noted.
- Twins FLIP-pos0: twin(u) = 1B subst at first-len; ol(u) = FF+u32le(u) + bo/fo+4. Probe u=2,3,4,18 both members (+ spot others).
- M35-T5 12/12: base inputs out-of-wall. Shape-analogs on FLIP/u19n24 natives (match u8/u254, lit u16/u254, floors), noted as analog.

## Oracle rig
- oracle_probe NOT on PATH. Sibling q-dirs off-limits. Building own q8 rig (C + system compression.h, algorithm 0xE0x). System headers only, no repo contact.
- Budget: <=200 oracle decodes. Count every decode call.

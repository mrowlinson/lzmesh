# GAPLOG-u6m — dec multi-block closer (M18 62881 diagnosis)

Owner: u6m. Sources: SPECFINAL-v2 + AMENDLOG + App-E/F, lzmesh.h,
DECISIONS.md (M18), lzmesh_dec.c, GAPLOG-u16 (headers only). No other
reads. No commits. C11 -Wall -Wextra clean.
Race: none (dec multi-block region only). Block-iteration/framing
region ONLY + this log.

## Task 1 — reads + v2 rules (FLUSHED)

- M18: port enc 62881 e00 -> 53B 2-block (u16 live); leg1
  port-dec-port53 rc=10 0B SELF-REFUSED; leg2 oracle-dec-port53 rc=10
  0B; leg3 port-dec-oracle79 rc=0 byte-exact 62881B; leg4 62880 27B
  exact. 53B emission verified, 62881 ROUNDTRIP NOT. Defect pinned
  u16 emit-side by leg3 (decoder eats oracle multi-block fine). M12
  stays open.
- U16 shape (headers only): L0 n in (62880,65535] -> k=ceil(n/62880)
  even-split (62881 -> 31441+31440), each block u10-identical L0
  (litc=ds_i, tok 0xC0, extra=ds_i-4, footer 1/5/ds_i/0) + END.
  Assumes per-block first-byte pre-emit on later blocks (S4.1
  block-entry reading).
- V2 multi-block framing: S2.8 walk sum(ds)==n END-exact zero
  trailing; S1.8 sizer framing-only; S4.8 decoder return-on-END
  ignore-trailing; S4.2 refs cross-block window >=16M, scratch
  per-block (multiblock totals uncapped, 80004 ACCEPT); S3.12
  recents {1,1,1,1} carry across blocks incl RAW; S4.1 first-byte
  pre-emit + Q18 first-block litc!=0; S3.10 total
  (first?1:0)+sum lit_run+sum ml==ds; S4.3 C18 lit-exact end check;
  S5.3.a +1 first block; S2.3 C2/C4/C5/C6 per block; S2.5/Q2 footer.
- Decoder lane state: lzmesh_decode HAS while(1) block loop (RAW +
  COMP arms, pos+=blk, recents carry, w_tot=written, C13
  w_tot+wblk, cap-hit prefix, END-return). NOT single-block-only.
  Replay pre-emits literals[0] iff is_first_block=(pos==0) (u6b
  D-B5). Leg3 (oracle 79B 3-block decodes) consistent with loop.
- Next: forge minimal 2-block per v2, test lane decoder (P1 valid
  vs P2 u16-shape), then 62881-class.

## Task 2 — diagnose: encoder bytes malformed, decoder correct (FLUSHED)

- Probe (stdin `cc -x c`, lane dec.c + probe, binary repo tmp/
  rm after; 2 -Wformat display-only warnings on P2b printf, verdict
  logic clean): 7/7 PASS, exit 0.
- P0 single ds20 L0 (litc20 run19) -> 20B exact (baseline first-block
  shape works). P1 2-block valid-OptB (blk2 litc19 run19) -> 40B
  exact. P2 u16-shape (blk2 litc20 run19) -> walk 40 + decode 0
  (walk-ok + decode-0, S1.8/Q9 class). P2b valid-OptA (blk2 litc20
  run20) -> 40B exact. P3 62881 valid-OptB 31441+31440 (blk2
  litc31439) 53B -> 62881B exact. P4 62881 u16-shape (blk2 litc31440
  run31439) 53B -> walk 62881 + decode 0 (M18 leg1 reproduced on
  lane). P5 3-block valid 20961+20960+20960 79B -> 62881B exact
  (oracle block-count class works).
- Root: u16 later blocks reuse first-block shape (litc=ds_i,
  run=ds_i-1). V2 total is (first?1:0)+sum lit_run+sum ml==ds
  (S3.10): first block 1+(ds-1)==ds OK; later block 0+(ds-1)+clamp
  fills wblk==ds BUT lit_used=ds-1 != litc=ds -> C18 reject (S4.3
  consumed<litc -> C18; S4.4 LIT overhang rejects, only MATCH
  clamps). Header gates pass (C8-C12, modes, count0-RAW, C6,
  ceiling per-block); failure is replay/end-check (decoder-only
  per S1.8/Q9). S4.1/Q18 gate names FIRST block only; S5.3.a +1
  first block; S4.1 entry pos 1 singular (stream-entry, not
  per-block). Lane is_first_block=(pos==0) matches.
- Split schedule EXONERATED: P3 proves 2-block 53B CAN be valid
  with corrected later litc (same size/count as u16 emission); P5
  proves 3-block 79B works. M18 "split schedule / later-block
  header" pins to later-block HEADER (litc off-by-one), not count.
- Verdict: BYTES MALFORMED per v2. NO decoder change (role rule).
  Enc fix (not mine): later L0 blocks use first?=0 total — OptB
  (litc=ds-1, extra=ds-4, clamp 1) or OptA (litc=ds, extra=ds-3,
  clamp 0). Both decode here; oracle shape picks winner (G8).

## Task 3 — implement fix if decoder-side (FLUSHED: NO-OP)

- Decoder HAS v2 multi-block iteration (while(1) loop, pos+=blk,
  recents carry S3.12, w_tot C13 S4.2/S4.3, cap-hit S4.5,
  END-return S4.8, sizer sum S2.8). P1/P3/P5 prove valid multi-block
  decodes incl 62881-class 2-block + 3-block. No gap found. Zero
  bytes touched in lzmesh_dec.c (byspec: malformed bytes -> report
  WITHOUT decoder change).

## Task 4 — prove 62881-class decode (FLUSHED)

- P3: forged 53B 2-block 31441+31440 v2-valid (blk2 litc31439
  OptB) -> lane decodes 62881B byte-exact fill. Same 53B/2-block
  envelope as u16 emission; only later litc differs (31439 vs
  31440). Proves 62881 2-block decodes when payload is v2-valid.
- P5: forged 79B 3-block 20961+20960+20960 v2-valid (later
  litc ds-1) -> 62881B byte-exact. Proves 3-block iteration
  (oracle 79B block-count class) on lane.
- P4: forged 53B u16-identical (blk2 litc31440) -> walk 62881 +
  decode 0. Reproduces M18 leg1 self-refusal on lane; pairs with
  P3 to isolate the single later-litc byte-pair as the flip.
- No regressions by construction: lzmesh_dec.c zero bytes touched;
  P0/P1/P2b confirm single + small multi-block paths intact.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -c lzmesh_dec.c -o /dev/null` PASS
  exit 0 zero warnings (code unchanged since u6k FINAL).
- Probe binary removed (repo tmp/ clean). No commits. Wall kept:
  SPEC-v2 + AMENDLOG + App-E/F + h + DECISIONS + dec.c + u16
  headers only. No enc.c, no port src, no evidence, no search.

## Handoff (enc lane owns M12 rework)

- Later L0 blocks: use first?=0 total (S3.10). OptB minimal edit
  (later litc=ds_i-1, keep extra=ds_i-4) or OptA (keep litc=ds_i,
  extra=ds_i-3). Both decode here; oracle cross-decode picks
  winner for G8 byte-identity. Split count (2 vs 3) is free per
  S2.8/S5.9.a; header is the defect, not schedule.
- Suggested oracle pins: port 53B-OptB vs oracle 79B cross-decode
  both legs; byte-compare later-block litc/extra vs Apple.

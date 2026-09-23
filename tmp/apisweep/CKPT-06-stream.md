# CKPT-06 — stream probe CLOSED

Root causes found via narrow dis (offsets/enums/sets only, no flow transcription):
- init zeroes 32B struct -> fields must be set AFTER init. My h4 order was wrong.
- Layout order0 {dst,src,state@32} proven by byte-identity (cell1/2 ident=1).
- init dispatcher accepts exactly {100,205,306,801,802,891,900,901,B02}. E/D absent.
- reinit: same minus {306,B02}. identify: 1-arg?, returns -1 unknown; no msh arm.
- isvalid takes STATE*, magic ABCD0005. gss takes stream*, returns state-size.
Verdicts: E05 init -1 both ops all levels (16+ cells), sib -1, reinit -1, ges=gds=0,
identify(E05bytes)=-1. Streaming CANNOT carry LZMESH. Byte-identity N/A (no bytes).
Positive control: 0801 stream == one-shot bytes both directions.
Cells total ~170 (h4b 11 + h4c 45 + h4d 31 + h4e 42 + states).
Loose: 0205/0900 one-shot bytes unidentified (-1) — framing detail, non-LZMESH, low.
Next: APISWEEP.md verdict + coverage table + missed list.

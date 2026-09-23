# CHECKPOINT-01 — main 63 cells encoded+decoded+walked
time: 2026-09-17T~01:05Z. logs: enc_e00_e01.log (126 lines), dec_roundtrip.log (366, 0 fails), blockdump_all.log
fix: blockparse lane u32le check now whole-source (S3.3.f/S3.4.a look-ahead). D2 lens [10,2x6]+2=24 OK.

key meas (pred=>meas):
- 21/22 stored/COMP crisp zeros (B1 R27B, B2 C23B). text/random still R at 22 (B4/B6 U). P-c1 OK.
- zeros: E00 litonly (tokC0 litc=D) vs E01 rep-match (tok07 litc=1) SAME bytes (23/27B) diff shape. e01M-rep needs token+litc (counts same tok1/dist0). P-b1 size-half wrong (equal, both minimal), M-shape right.
- period n100: E00 H (p2-p16 C) then U (p32/p64 R106B). E01 all C M, lit RAW=period, tok ff/7f, dist1, empty bitstream (p2-p8) or 5B suffix-bit (p16+). E00-H-vs-U boundary alph16/32@n100. P D6/D7 wrong (pred C, meas U).
- text100: U/U (no repeats in 100B prefix, H no pay). P right.
- text>=200: E00 C H L growing; E01 C 150-154B single blk (lit154 H, tok2-4, dist2-4). F3-F9 E01 const 154B (same 123B bitstream, len u32 grows). P right.
- E00 n16386 text: 1C D=16386 (tail absorbed, NOT 2C). P-c3/F9 wrong (pred 2C). true split >16386 (fuzz J3 finds).
- zeros 64K/1M: E00 3C/19C (D-shape 16385/32768/62448). E01 1C 27B (D=64K/1M! lit1 rep-match). KEY: E01 D unbounded by E00 budget (matches cover huge raw, litc tiny).
- dup32k: E00 U singleR 65542. E01 R16385+C49151 (litRAW16386!) total 32814. mixed as pred. KEY e01U/e00p divergence.
- random all n: U/U n+6 equal. P right.
- decode: 366/366 match=1 (E05+E01+E00 dec_sels). P-d holds.
- scratch: E00enc323468 E01enc1372044 E05enc1388428 E09enc8728460 dec65536 all. E01~E05 (match finder), E00 small (litonly).

next: fuzz (--fuzz) + new 250-270 zeros sweep (E00 step D259 vs E01 D265). then E01BOUNDS.md.
lane parser fixed; verdicts.log via summarize.py after fuzz.

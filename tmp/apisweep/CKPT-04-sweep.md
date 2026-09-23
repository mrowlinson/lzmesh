# CKPT-04 — id sweep CLOSED (65536/65536, 0 crashes)

Responders: 565. Max responder 0x0E09. 0x0F00-0xFFFF: all zero.
E-range exact (task e): E00 ess=323468; E01 ess=1372044; E05 ess=1388428;
 E09 ess=8728460; dss=65536 all four. E02-E04,E06-E08,E0A-E0F: all-zero = rejected.
eA=23 all four levels on 64xA (hex 01 40 00 00). Zero match failures anywhere.
Families (high byte): 01:2 02:10 03:1(0306) 04:1(decode-only 0407,dss=526320)
 05:10(zlib hdr 78..) 06:3 07:3(5A424D) 08:4(0801,0802,0891,08A1) 09:2
 0A:256 ess-only except 0A01-0A1F encode(43B) + 0A00 enc=0
 0B:10 encode with ZERO scratch 0C:3 sparse 0D:256 ALL encode identical(60B)
 0E:4 strict.
Dispatcher notes: D-family ignores low byte; E-family strict-4; B-family scratchless.
Next: h4 stream probe (state sizes + trio validation + E05 attempts + fork-guarded identify).

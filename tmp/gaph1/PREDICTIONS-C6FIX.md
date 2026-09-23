# PREDICTIONS C6 FIX — committed BEFORE probes (no probe logs exist yet)
Style: terse fragments. Reason: S2.4 C6 footoff<ds. Original small-ds compressed cells (ds3-23) fail C6 (footoff11-60). Encoder would emit raw, decoder MUST reject. To isolate intended checks (not C6), all cells revised to ds>footoff via large matches (len esc extra50 -> match59/83). Bytes via forge simulation (overlap-aware). Footoff recomputed (byte_region+bitstream). All C8-C12 rechecked PASS except intended.
Fix method: token len esc (rep0 0x07 / new1 0x3F) + len extra50 (0x32). Match: rep code7+50=57 len59; new code31+50=81 len83. Lits minimal (1+lit_run). Dists same sb/suffix (C13 still PASS via prefix or lit growth, or FAIL as intended). HUFFMAN lane sizes unchanged unless counts change (noted).
Revised ds/bytes (only deltas, else per PREDICTIONS.md):
- W0-05: ds30 (1+29? Actually 07+20? Use 07+50? Let's use 07+50=59 match, ds60. Wait original fix said ds30? Standardize to 07+50=59 ds60. Pred ACCEPT ret60 bytes58*60.
- W0-06 (C14): tok3F (new len esc) len1(50) dist0 lit1 ds84 (1+83). footoff12. Pred REJECT C14.
- W0-07 (S4.1.b): lit0 tok07 len1(50) ds59 footoff11. Pred REJECT S4.1.b.
- W1-09: 3xC7 (both esc) lenHUFF6 (all 01? Need lit4+match10? 6 lens all 01: each token lit4 match10. ds58 (1+9+48). footoff43. Pred ACCEPT 58+59*57? Wait lits X+9Y (group11). Bytes 58+59*57.
- W1-10: ds60 footoff35. REJECT C16.
- W1-11: tok3F len1(50) distHUFF1 sb0 ds84 footoff33. ACCEPT 58*84.
- W1-12: tokFF (both esc new) len2(05 lit8, 50 match83) distHUFF1 sb1(d9) lit9 ds92 footoff42. ACCEPT (bytes sim, dist9 overlap).
- W1-13: no fix (ds85 footoff61 PASS).
- W1-14: 11x3F len11(50) distHUFF11 sb0 ds914 (1+913? 11*83=913+1=914). footoff53. ACCEPT 58*914.
- W1-15..18: ds60 footoff35. REJECT (intended).
- W2-19: tokHUFF07 lenRAW1(50) litHUFF1 ds60 footoff40. ACCEPT 58*60.
- W2-20: litHUFF4 tokHUFFC7 lenHUFF2(00,50? 00 group0, 50=0x32 group6 -> 2 groups! To keep single group, use len extras 01 (lit4) +07 (max group0, match16)? Then ds=1+4+16=21 footoff48 FAIL. Need 2 groups (used16). Accept 2-group lanes (recompute in forge). ds=1+4+59=64? Lit extra01 (lit4), len extra50 (match59). Lits X+4Y (group11). ds64 footoff? Lanes lit4+tok1+len2(2 groups, used16): L0 larger (used16: 2 per lane? 16/8=2 each). Compute in forge. Approx footoff50. 50<64 PASS. ACCEPT.
- W2-21: lit1 tok3(3E new len30 match32, no lens) len0HUFF dist3HUFF sb0 ds97 (1+96). footoff? ~60. PASS. ACCEPT.
- W2-22: ds60 footoff40. REJECT 2nd Kraft.
- W2-23: tokREPEAT07 len1(50) litHUFF1 ds60 footoff32. ACCEPT.
- W2-24: ds60 footoff30. REJECT S3.2.a.
- W2-25: tokRAW07 len1 ds60 footoff32. ACCEPT.
- W2-26: litREPEAT tokHUFF07 len1 ds60 footoff32. ACCEPT.
- W2-27: litHUFF1 tokRAW3(3E) len0HUFF distRAW3 sb0 ds97 footoff44. ACCEPT (len0 header present).
- W2-28: ds97 footoff36. REJECT (missing len0 header).
- W3-29..39: tok dc(3F) len dc(50) dist dc(08 sb1) lit0 B0raw100B. B1 ds=dc*83. Total100+ds. footoff=21+3*dc? Actually bitoff9+3*dc, footoffbitoff+12. C6 PASS (e.g., dc9 ds747 footoff48). ACCEPT all B (42*(100+ds)).
- W3-40: sb9 dc9 (3F+50+4F) B0raw6000B B1 ds747 total6747 footoff? bitoff36? Actually tok9+len9+dist9=27B bitoff36 footoff57? Payload17 region21 footoff57. 57<747 PASS. ACCEPT.
- W4-41: tok9(3F) len9(50) distHUFF9 sb0 lit1 ds748 (1+747) footoff49. ACCEPT 58*748? First X +747 X =748 X.
- W4-42: same ds748 footoff50 (extra L7 byte). ACCEPT tolerance.
- W4-43: tok2(3F) len2(50) dist2(08,08 suf0,1) B0pattern100 B1 ds166 total266 footoff21. ACCEPT (bytes sim: large matches dist9/17 len83).
- W4-44: tok3 len3 dist3 ds249 total349 footoff25. ACCEPT sim.
- W4-45..50: tok1(3F) len1(50) dist1(sb3/sb1) B0pattern100 B1 ds83 total183 footoff17. ACCEPT sim.
- W4-51: B0pattern200 B1 ds83 total283. ACCEPT sim.
- W4-52: tok2 len2 dist2(00,08) B0pattern100 B1 ds166 total266 footoff20. ACCEPT sim.
- W5-53: ds747 total847? Wait B0raw100B +B1 ds747 =847. footoff48. ACCEPT.
- W5-54: ds747 footoff48. REJECT ib0.
- W5-55: ds747 footoff66 (index22). REJECT ib24.
- W5-56: ds747 footoff65 (index21). ACCEPT (range-only) else REJECT finding.
- W5-57: lit1 tok07 len1 ds60 footoff16 (region4). REJECT S3.3.b.
- W5-58: ds60 footoff17 (region5). ACCEPT tolerance.
- W5-59: tok8 len8 dist8 B0raw100B B1 ds664 total764 footoff44 (payload7). REJECT L7-missing.
- W5-60: ds664 total764 footoff45. ACCEPT.
- W5-61: lit1 tok07 len1 ds60 footoff20 (payload4 bad fields). REJECT S3.3.d.
- W5-62: tok1 len1 dist1 B0pattern100 B1 ds83 total183 footoff44 (region32). ACCEPT sim.
- W5-63: ds747 footoff60 (index16). ACCEPT else finding.
- W5-64: ds83 total183 footoff36 (region24). ACCEPT sim.
- W6-65: no fix (ds60 footoff59 PASS).
- W6-66: no fix (ds61 footoff59 PASS).
- W6-67: tok16 len16 distHUFF16 B0raw100B B1 ds1328 total1428 footoff70. ACCEPT.
- W6-68: tok17 len17 distHUFF17 B1 ds1411 total1511 footoff72. ACCEPT.
- W6-69: tok47 (lit1 len esc) len1(50) lit2 ds61 (1+1+59) footoff13. ACCEPT lit-first 58+59*60.
- W6-70: litHUFF2 tokHUFF47 len1 ds61 footoff40. ACCEPT same.
- W6-71: ds60 footoff11. REJECT C14/C16 (order TBD).
- W6-72: ds60 footoff11. REJECT C16.
- W6-73: ds60 footoff11. REJECT C15.
- W6-74: ds84 footoff12. REJECT C14.
- W6-75: tok0(00) tok1(7F lit1 new len esc) len1(50) dist1(d100) lit1 ds87 (3+84? tok0 1+2=3, tok1 1+83=84, total87) footoff19. REJECT C13+C15.
- W6-76: tok0 tok1FF dist1 len0 lit1 ds87 footoff18. REJECT C13+C16.
- W6-77: tok0 tok1C0 len0 lit1 ds60 footoff12. REJECT C15+C16.
- W6-78: tok3F len1 dist1(d100) lit1 ds84 footoff18. REJECT C13.
- W6-79: lit2 tok07 len1 ds60 footoff13. REJECT C18.
- W6-80: lit1 tok2(07x2) len2 dist2(reps, unused) ds119 (1+118) footoff16. REJECT C19. C12 2<=2 PASS.
- W6-81: lit4 tokC7 len3(00,50,00? lit0, len50, leftover00) ds63 footoff17. REJECT C20.
- W6-82: litHUFF2 tok07 len1 ds60 footoff32. REJECT C18.
- W6-83: tokCF rep1 len2(01,50: lit4 match59) lit5 ds64 (1+4+59) footoff17. ACCEPT 58+41*63? X+4A+59A=64B (58+63x41).
- W6-84: lit1 tokHUFF07 len1 ds60 footoff32. ACCEPT 58*60.
C7 all PASS (trailing FF). C8-C12 all PASS except intended (80 C12 PASS via tok2). C13-C20 as intended.
Bytes for large-overlap matches (dist<match) via forge simulate (byte-by-byte forward, S4.4.a). Pred bytes = sim output (recorded in forge log, still BEFORE Apple decode? Sim is own model, not Apple. Pred=sim, meas=Apple. If sim wrong (order assumption), then pred!=meas -> finding (order). Good.
No probes run yet. Next: forge+harness, then W0.

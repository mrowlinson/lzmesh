# GAP-08 — distance-representation edges L1+L2 (evidence)
Terse. 70 cells run. 68 pred=meas. 2 FAIL = discovery (u32 wrap, sb29+ ACCEPT).
Pred deck: PREDICTIONS.md (70, V2) + ADDENDUM.md (6 wrap) committed BEFORE probes.
Harness: forge_decode.py (own forge, S3.3 lanes+index, S3.11 dist) + Apple dlopen.
Lib: /usr/lib/libcompression.dylib, ALG 0xE05, scratch NULL, dst exact (huge to 2G).
Logs: L1.log (34), L2.log (30), ADDENDUM.log (6). This file: GAP08.md.

## L1 lane/wrap battery (34 all-RAW PASS)
Rule proven: suffix i from lane i mod 8, LSB-first, wrap concatenates, all-RAW uses lanes.
- A02 dc2 d9,17 sym08/08 sb1/1 suf0/1 lanes0:1b 1:1b ds2007. pred ACCEPT tail5E5F5859.
  meas 2007 tail5e5f5859 PASS. lane1 proof.
- A03 dc3 +d10 sym09 suf0 ds2009. pred tail5E5F58596162. meas 2009 same PASS. lane2.
- A04 dc4 +d18 sym09 suf1 ds2011. pred +5B5C. meas 2011 PASS. lane3.
- A05 dc5 +d11 sym0A suf0 ds2013. pred +6464. meas 2013 PASS. lane4.
- A06 dc6 +d19 sym0A suf1 ds2015. pred +5E5F. meas 2015 PASS. lane5.
- A07 dc7 +d12 sym0B suf0 ds2017. pred +5E5F (tail0 copy). meas 2017 PASS. lane6.
- A08 dc8 +d20 sym0B suf1 ds2019. pred +6162. meas 2019 PASS. lane7.
- B09 dc9 +d13 sym0C suf0. lanes0:2b(i0+i8) 1..7:1b. ds2021.
  pred full 5E5F|5859|6162|5B5C|6464|5E5F|5E5F|6162|5961. meas 2021 same PASS.
  wrap lane0 2nd use proof (t8 5961 iff concat).
- B10 dc10 alt9/17 ds2021. lanes0:2b1:2b. pred ACCEPT allA. meas 2021 allA PASS.
- B11 dc11 ds2023. pred ACCEPT. meas 2023 PASS.
- B12 dc12 ds2025. meas 2025 PASS. B13 ds2027 PASS. B14 ds2029 PASS. B15 ds2031 PASS.
- B16 dc16 ds2033 lanes all2b. meas 2033 PASS. full 2nd round wrap.
- C17 dc17 d9..24,9 sb1 all suf alt0/1. lanes0:3b 1..7:2b. ds2037.
  pred tails 5E5F|5859|6162|5B5C|6464|5E5F|5E5F|6162|5961|6464|5B5C|5E5F|645E|5961|5E5F|5B5C|5F64.
  meas 2037 full memcmp PASS. 3rd use lane0 proof (last 5F64).
- C24 dc24 ds2049 lanes3b. meas 2049 PASS. C25 ds2051 PASS. C32 ds2065 PASS.
- C33 ds2067 PASS. C40 ds2081 PASS. C46 ds2093 lanes0..5:6b. meas 2093 PASS.
- E01 dc1 d57 sb3 low0 suf0 sym18 lane0:3b ds2005. pred ACCEPT tail2E2F. meas 2005 2e2f PASS.
  U-sb3 ACCEPT core.
- E02 d60 sym1B ds2003. meas 2003 allA PASS. E03 d113 sym18 suf7. meas 2003 PASS.
- E05 dc2 d57,113 lanes0:3b1:3b ds2005. meas 2005 PASS.
- F01 d2 sym01 ds2005 tail6464. meas 2005 6464 PASS. even-d.
- F02 d4 sym03 ds2003 PASS. F03 d6 sym05 PASS. F04 d8 sym07 PASS. F05 d10 sym09 PASS.
- F06 d12 sym0B PASS. F07 d14 sym0D PASS. F08 d16 sym0F PASS. no parity reject.

## L2 sb24..31 (30: 28 PASS, 2 FAIL=wrap)
ACCEPT all-A len ds, sha chunked 1MB. REJECT ret0.
- G24a d134217721 symC0 sb24 suf0 ds134217723. pred ACCEPT. meas 134217723 sha cdf56896.. PASS.
- G24b d268435448 symC7 suf16777215 ds268435450. meas 268435450 sha8a4296f4.. PASS.
- G24c d200000000 symC7 suf8222784 ds200000002. meas 200000002 PASS.
- G24d d134217721 bytes=d-1 ds134217722. pred REJECT. meas 0 PASS (C13).
- H25a d268435449 symC8 ds268435451. meas 268435451 PASS.
- H25b d536870904 symCF suf33554431 ds536870906. meas 536870906 PASS.
- H25c d400000000 symCF suf16445568 ds400000002. meas 400000002 PASS.
- H25d REJECT. meas 0 PASS.
- I26a d536870905 symD0 ds536870907. meas 536870907 PASS.
- I26b d1073741816 symD7 suf67108863 ds1073741818. meas 1073741818 PASS.
- I26c d800000000 symD7 suf32891136 ds800000002. meas 800000002 PASS.
- I26d REJECT. meas 0 PASS.
- J27a d1073741817 symD8 ds1073741819. meas 1073741819 PASS.
- J27b d2147483640 symDF suf134217727 ds2147483642. meas 2147483642 sha876cb22c.. PASS (2G).
- J27c d1500000000 symDF suf53282272 ds1500000002. meas 1500000002 PASS.
- J27d REJECT. meas 0 PASS.
- K28a d2147483641 symE0 suf0 ds2147483643. meas 2147483643 PASS (2G).
- K28b d2147483642 symE1 ds2147483644. meas 2147483644 PASS.
- K28c d2147483643 symE2 ds2147483645. meas 2147483645 PASS.
- K28d d2147483644 symE3 ds2147483646. meas 2147483646 PASS.
- K28e d2147483645 symE4 ds2147483647=MAX. meas 2147483647 PASS (max legal, bytes=d).
- K28f d2147483646 symE5 dsMAX bytesMAX-2. pred REJECT (d+2>MAX arithmetic). meas 0 PASS.
- L29min d4294967289 symE8 sb29 suf0. d>MAX. pred REJECT. meas 0 PASS.
- L29max d8589934599 symF6 sb30 suf1 (MISLABEL, not sb29). pred REJECT. meas 2003 ACCEPT FAIL.
  wrap: (8<<30) u32=0, d'=0+6+8*1-7=7 legal. VOID pred, wrap evidence.
- L30min d8589934585 symF0 suf0. pred REJECT. meas 0 PASS (d'=4294967289 huge).
- L30max d17179869175 symF6 suf1073741823. pred REJECT. meas 0 PASS (d'=8589934583).
- L31min d17179869177 symF8 suf0. pred REJECT. meas 0 PASS (d'=4294967289).
- L31max d34359738359 symFE suf2147483647. pred REJECT. meas 0 PASS (d'=17179869175).
- L29low7 d4294967296 symEF suf0. pred REJECT. meas 0 PASS (d'=0, C13 d==0).
- L31mid d17179869185 symF8 suf1. pred REJECT. meas 2003 ACCEPT FAIL.
  wrap: d'=0+0+8-7=1 legal. sb31 wrap ACCEPT proof.

## Wrap addendum (6/6 PASS, u32 arithmetic)
Hypothesis: sb>=29 (8<<sb) mod 2^32=0. d'=(low+8*suf-7) mod 2^32. ACCEPT iff 1<=d'<=bytes.
- W29s1l0 sb29 low0 suf1 d64 4294967297 d'1. pred ACCEPT 2003. meas 2003 allA PASS.
- W29s1l1 low1 suf1 d64 4294967298 d'2. pred ACCEPT. meas 2003 PASS.
- W29s0l7 low7 suf0 d64 4294967296 d'0. pred REJECT (d==0). meas 0 PASS.
- W30s1l0 sb30 low0 suf1 d64 8589934593 d'1. pred ACCEPT. meas 2003 PASS.
- W31s2l0 sb31 low0 suf2 d64 17179869193 d'9. pred ACCEPT. meas 2003 PASS.
- L29maxFIX sb29 max d8589934584 symEF suf536870911 d'4294967288. pred REJECT. meas 0 PASS.
Wrap confirmed 8/8 (2 FAIL +6 addendum). k29+ always-reject FALSIFIED.
Correct rule: sb29+ wraps u32, ACCEPT iff wrapped 1..bytes. Record as arithmetic (u32 overflow),
not behavior. S3.11 range note: field sb 0..31 legal, values sb29+ wrap (decoder uses u32).

## k28 arithmetic (confirmed)
sb28 min low0..4 legal with ds=d+2<=MAX (K28a..e ACCEPT). low5 d2147483646 needs ds2147483648>MAX
impossible, forged dsMAX bytesMAX-2 => C13 reject (K28f PASS). sb28 max (low7 suf max) huge >MAX,
always reject (not probed huge, arithmetic: dmax4294967288>MAX). k28 edge = low4/5 boundary.

## Errcode census
REJECT 13 cells all ret 0. ACCEPT 57 cells all ret ds. No other codes. Census complete.
REJECT: G24d,H25d,I26d,J27d,K28f,L29min,L30min,L30max,L31min,L31max,L29low7,L29maxFIX,W29s0l7 (13).
ACCEPT: rest 57 (L1 34 + L2 19 + addendum 4). 0-only confirmed for this battery.

## Unresolved (6, need HUFFMAN-header harness)
- D01..D05 sb0-HUFFMAN: HUFFMAN modes + sb0 (0 suffix bits). Forge needs valid Kraft headers
  (2-sym min) + round-robin bit-write + lanes. Pred ACCEPT (no lane reads). Design in PREDICTIONS.md.
  Deferred to GAP-04-H1 harness (shared). No probe run.
- E04 U-sb3 unaligned: HUFFMAN lit/tok + RAW dist sb3 (suffix from lane0 nonzero bitpos).
  Pred ACCEPT. Same harness need. Deferred.
Even-d: closed (F01..08). U-sb3 aligned: closed (E01..03,E05). sb0 aligned RAW: closed (F01..04).
Wrap all-RAW: closed (B/C). Lane1..7: closed (A). sb24..28: closed (G/H/I/J/K). sb29+: closed as wrap
(not always-reject). Suffix-lane edges: closed except HUFFMAN-mode interaction (6 cells).

## Files
PREDICTIONS.md (70 V2, pre-probe) + ADDENDUM.md (6, pre-addendum-probe).
forge_decode.py, runner_l1.py, runner_l2.py, runner_addendum.py, smoke_l2.py.
L1.log, L2.log, ADDENDUM.log. All under tmp/gap08/. No commits. No forbidden contact.

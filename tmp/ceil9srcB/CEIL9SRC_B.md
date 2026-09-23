# CEIL9SRC_B — static hunt for the CEILDYN9 term (Pal 26.5 + Msh 27.0, lldb-confirmed)

Wall: KICKOFF o1/l500; 03 o1/l500+o501/l500+o1001/l500(full1200); 02 o1/l500+o501/l501(1-1001,
closed); 10 o133/l166 ONCE closed never again; sibling CEILINGSRC9_A o1/l500(full93).
No search/grep/rg LZMESH docs. Apple binary TEXT + own harness only. Writes tmp/ceil9srcB/ only.
No commits. Terse fragments. Targets: Pal sha 5b66dd28 (621 syms, exact sizes); host Msh arm64e
(__text 414668 __const 487057 __cstring 748 — all match 03 appendix; slide 0x4BBC000).

## (a) Census — every +9 site (addr + bytes + function + disasm)

Pal _pal_encode_buffer (0x1bb68-0x1da44):
- 1bd80 88 27 00 11 add w8,w28,#0x9 | HEAD: cmp w8,w3; b.hi 1d960(absorb-skip-scan).
- 1c26c 89 27 00 11 add w9,w28,#0x9 | PERTOK: cmp w28,w10; ccmp w9,w3,#2,lo; b.ls 1be94.
- 1c28c 89 27 00 11 add w9,w28,#0x9 | L0: w28=rem+lpos; b 1d900. (L0 TEST2)
- 1c9cc 89 27 00 11 add w9,w28,#0x9 | SKIP5: cmp/ccmp; b.ls 1c29c else 1cccc.
- 1d8f0 89 27 00 11 add w9,w28,#0x9 | SKIP9: cmp/ccmp; b.ls 1d020 else PAD.
- 1d900 3f 01 03 6b cmp w9,w3 | PAD; 1d904 e8 02 00 54 b.hi 1d960 absorb(x1=E) else split.
- level (NOT split): 1bc6c bf 24 00 71 cmp w5,#0x9; 1bdb0 bf 24 00 71 cmp w5,#0x9.
Pal _PalEncoderFlush (0x1da44-0x1e2cc):
- 1db68 ca 26 00 11 add w10,w22,#0x9 | HEADER: outlen+9 vs outcap; then tag 0x01 + u32 size.
- 1e038 57 25 00 2a orr w23,w10,w0,lsl #9 | flags assembly (mode_dist<<9). Shift, not value.
Pal _pal_encode_scratch_size: 1bb38 1f 24 00 71 cmp w0,#0x9 (level; hashbits cap).

Msh host (slid; msh_encode_buffer 0x19630EB40-0x196310A9C; MshEncoderFlush 0x196310A9C-0x196311440):
- 0x19630ed78 88 27 00 11 add w8,w28,#9 | HEAD (SAME bytes as Pal).
- 0x19630edc4 89 27 00 11 add w9,w28,#9 | L0 (SAME).
- 0x19631092c 89 27 00 11 add w9,w28,#9 | PERTOK/L1 (SAME).
- 0x19630f518 89 27 00 11 add w9,w28,#9 | SKIP5 (SAME).
- 0x19631046c 89 27 00 11 add w9,w28,#9 | SKIP9 (SAME).
- 0x19631093c 3f 01 03 6b cmp w9,w3 | PAD; b.hi 0x1963109b4 absorb (SAME).
- 0x196310bcc 49 27 00 11 add w9,w26,#9 | HEADER (renamed w22->w26; same role).
- level: 0x19630ec84/0x19630eda8 bf 24 00 71 cmp w5,#9; scratch 0x19630eb28 cmp w0,#9.
Span sweep (decode-based, all sh): no (#9,lsl#12) in encoder; all 6+2 unshifted.

## (a) Census — 257/258: ABSENT everywhere (both binaries)
- Pal: regex over all 2581 encoder insns (hex+dec spellings, any mnemonic): zero 257/258.
- Msh: decode sweep of whole __TEXT (add/sub/cmp/movz/movn): 257/258 exist ONLY outside encoder
  (nearest below 0x19630B560, above 0x196332E08); encoder span ZERO. movn gap scan: 0 hits.
- lc mechanism (the emergent 257): subs R,#3 + cmp #0xff:
  Pal 1dce0 a8 0e 00 71 subs w8,w21,#3; 1e24c e9 1f 80 52 mov w9,#0xff;
  1e250 + 1e278 1f fd 03 71 cmp w8,#0xff; escape iff R-3>=255 <=> R>=258.
  Msh 0x196310cf8 a8 0e 00 71; 0x1963113c0 mov; 0x1963113c4/0x1963113f0 1f fd 03 71. SAME.
- 256: exactly once each (DEAD): Pal 1dbf0 5f 01 04 71; Msh 0x196310c18 5f 01 04 71.
  ctx+0x30 = 0x2156c const both (Pal 1bc0c; Msh 0x19630ebd4) -> cmp always hs.
- 255: Pal 12 cmp + 7 mov (6 lenpaths + END 1da00); Msh 12 cmp + 7 mov (END 0x196310a54). Parity.
- 39: Pal 1c834/1d5b4 1f 9d 00 71 (lazy take), 1d91c 5f 9d 00 71 (split rem-cap = U4 site);
  Msh 0x19630f37c/0x196310110, 0x196310958 5f 9d 00 71. SAME.
- +1: Pal 123 sites (census9.txt); Msh span in host-census.txt (149 lines incl 9/255/256).
  Classes: count++/rem--/budget-- (every token/len/lit/dist emit); pos+1 skip, lpos+2 (L2 term),
  outlen+1 END (Pal 1d9f8/Msh 0x196310a4c), E+5 raw (1d984/0x1963109d8), x1+15 copybound.
  over-relevant +1s: tokc+1 per block (terminator token), END+1. Full lists in files.

## (b) Decompile 1:1 — decompile-TEST2.md (tmp only)
Regions: D1 head+levels{0,1,5,9} (else ret 0); D2 L0 w28=stop; D3 token tail+stop+TEST2;
D4 skips (w28+=(w28-lpos)>>8 +1); D5 PAD/split(x1=lpos+rem, 39/0x4000 cap)/absorb(x1=E)/step-4
(E+5/raw memcpy/0xFF); D6 terminator (R0:tok00 R1:lit+40 R2:80 R>=3:escape+C0, rep0-L2) +
lc(R)=1+(R>=258?4:0); D7 sum/16>0xF40 reject + header+9 + RAW/COMP + budget<<1 cap 0xF3F0.
Also: stop-init quirk 0x4000 (Pal 1bcd0/Msh 0x19630ec70), MAX_SIZE guard, lpos=x1 reset at Flush end,
x1=lpos+rem (L0: =pos+rem since pos==start), R==0 skips length path, LEN5 falls into LEN1-addr.

## (c) lldb confirm (own probe9b; 9 cells; regs+branches at deciding sites)
- n9: HEAD w28=1 -> ABSORB direct (no PAD: 1+9=10>9); X1=9=E; LEN w8=5 -> LEN1 (lc1); FLUSH+9 w26=0.
- n258: L0 w28=16385 -> PAD w9=16394>w3=258 ABSORB; X1=258; LEN w8=254 -> LEN1 (lc1). U3a.
- n259: PAD 16394>259 ABSORB; LEN w8=255 -> LEN5 path (lc5). U3b. Edge 254/255 exact.
- n16393: PAD 16394>16393 ABSORB (edge by 1); LEN w8=16389 (R-3); over+15. T1a.
- n16394: PAD 16394 vs 16394 SPLIT; X1=16385; b1 HEAD w28=16385 -> L0 w28=49153 -> PAD ABSORB;
  b1 R=9 w8=6 LEN1; FLUSH+9 b1 w26=4147 (b0 len). T1b.
- n174057 T4: PADs 16394/49162/111610<=E SPLIT (X1 16385/49153/111601), 174058>174057 ABSORB;
  LEN w8 16381/32765/62445/62453 (R-3); over_full b2 +6 (R=62448 lc5), over_final b3 +14 (E-stop 8).
  FLUSH+9 w26 0/4147/12391/28051 (cumulative lens). 40 hits.
- n236505 T5: 4 splits + absorb (236506>236505); over_full b3 +6, over_final b4 +14. 50 hits.
- L9 n5000 zeros: HEAD -> SKIP9 producer w28=5000 -> PAD 5009>5000 ABSORB; NO length hits (R=0,
  pure-L2 terminator); FLUSH+9 w26=0. Scan path feeds same PAD.
- L9 n5000 alph4: 933x SKIP9 producer (w28 1,2,3,4,5,7,12,... skip-accel); PAD 5002>5000 ABSORB;
  LEN w8=4 (R=7); tc=901. PERTOK (L1-only) never hit at L9. 941 hits.

## (d) Verdict — CEILDYN9 term identity
- TRUE +9 (TEST2, black-box threshold): parser LOOK-AHEAD = 9-byte scan requirement (8B hash load
  at lazy +1 probe; S3.9.c family). Evidence: (1) HEAD skips scan iff tail<9 (n9 cell: no PAD hit);
  (2) every scan-entry requires w28+9<=E (b.ls fallthrough structure, all 4 loop producers);
  (3) 8B load at pos+1 needs pos+9<=E exactly (OOB otherwise); (4) min split tail 9 (n16394 b1:
  tail=9 RAW; tail<9 unrepresentable by split). L0 inherits via shared PAD (code reuse, not need).
- SECOND +9 (Flush): COMP_HEADER reserve (outlen+9 vs cap -> tag+u32 writes). Independent site,
  independent base (outlen vs w28), independent compare (cap vs E). Same value, coincidence.
- NOT coder overhead: TEST2 decides pre-coding, identical at L0 (no coder involvement); Huffman
  header (~73b) never appears near TEST2; no +9 at AppendStream/mode sites.
- NOT litrun term: +9 attaches to pos/stop (w28), never to R/litc; terminator cost R+lc+1 has no 9;
  w28 construction (rem+lpos / pos+adv / skip) has no +9 (applied only at TEST2 compare).
- lc 257: emergent (3+254), subs-#3 + cmp-#0xff; U3 edge proven w8=254->1B / 255->5B.
- over cells: over_full=1+lc (token+len, R>=258 -> +6); over_final=(E-stop)+1+lc (+14 at T4/T5:
  8+1+5). T4[8..40]/T5[11..39] prior ranges consistent (L0 pins: +6 full, +14 final).

## Port-harness MUSTs
- MUST reproduce TEST2 exactly: absorb iff (pos_or_stop)+9 > E (unsigned, strict); x1=E absorb,
  x1=lpos+rem split with (rem<=39 || max(tc,lc)<0x4000) else +0. Off-by-one flips T1/T3/T4 edges.
- MUST enforce 9B scan floor: never scan/match-find with E-pos<9; tiny inputs skip to absorb.
- MUST emit terminator per R class (0:00 1:lit+40 2:80 >=3:escape+C0) with lc=R-3>=255?5:1 (u32 full
  value when >=255, incl 255 itself as 5B). MUST NOT special-case 257 (derive from 3+254).
- MUST keep per-block ctx: lpos=x1 reset, budget<<1 cap 0xF3F0, rem=budget, recent save/restore on
  RAW, outlen+9 header reserve with fit+NULL checks, sum/16>0xF40 reject, C6 strict<.
- MUST implement step-4: absorb-fail or outlen>E -> single RAW(E)+FF (E+6); E==0 -> FF alone.
- MUST (byte-identity): levels {0,1,5,9} else ret 0; stop-init 0x4000 quirk; L0 w28=stop direct.

## Evidence lines (values)
- T1: 16393 absorb (PAD 16394>16393, X1=E, over+15, tot19056); 16394 split (X1=16385, b0 over+7).
- T3-shape: (covered by A 6/6; here T4/T5) T4 n174057: X1s 16385/49153/111601, PADs 16394/49162/
  111610/174058 vs E, overs +7/+6/+6/+14, tots 19056/35408/65104/65104, lens 4147/8244/15660/15660.
- T5 n236505: 5blk, X1s +174049, PAD 236506>236505 absorb, overs +7/+6/+6/+6/+14.
- U3: n258 R257 w8=254 LEN1 lc1 enc23; n259 R258 w8=255 LEN5 lc5 enc27 (+4 = u32 escape).
- U4: split-cap site Pal 1d91c / Msh 0x196310958 (cmp rem,#0x27 + max vs 0x4000); not dynamically
  hit in L0 cells (rem huge, max tiny -> always rem branch; formula verified statically).
- HEAD: n9 direct-absorb (10>9, no PAD/L0/len-5B); FLUSH+9 w26=outlen (0/4147/12391/28051/43711).

## Unresolved
- U4 dynamic: no cell hit the rem>39 AND max>=0x4000 -> x1=lpos+0 branch (needs 16k+ tokens;
  L9 alph4 tc=901 insufficient). Static shape certain; dynamic zeroing unobserved.
- U6 L9-scan over cells (T4[8..40]/T5[11..39] at L9): L9 runs here were small (n5000); T4-size L9
  run not done (would need ~174057B L9 encode under brs; feasible, not run).
- L9 token-tail rejoin micro-path (PERTOK L1-only; L9 tokens rejoin via skip pad — exact rejoin
  addr not traced). Irrelevant to +9 (all paths share PAD), noted.
- C6/footer/Append Msh addrs not individually re-read (clone-parity assumed from 40+ matched
  sites; Pal addrs authoritative). No claim in this file depends on them.
- Dead #0x100 rationale (vestigial? other-build-varying?): unknown. Always-hs on both builds.

## Files (tmp/ceil9srcB/; no commits)
CEIL9SRC_B.md CKPT3-static.md CKPT4-host-static.md decompile-TEST2.md probe9b(.c) cell.sh
scan9.py scan2.py scan3.py census9.txt census2.txt host-census.txt pal-enc-disasm.txt pal-enc-range.txt
plus9-windows.txt test2-tail.txt flush.txt append.txt enc-head.txt host-enc-dis.log
host-windows.txt msh-head-tail.log msh-syms.log msh-bytes.log recon1.log dispatch.log
scan9.log scan2.log cell-L0-*.log cell-L9-*.log ckpt2-gate.log data-syms.txt code-syms.txt
table-inventory.txt objdump-err.log

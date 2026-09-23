# Q6 FLUSH1 — task1 reads done

Wall: read_file-only outside q6/. No base search, no oq.py/o5.py reads,
no port/main/evidence/.c. Harness will be written fresh (ctypes dlopen).

## Read (allow-list only)
- HUF-CENSUS-R1: E1 13325/16983 HUF (78.5%); e00 97.2% HUF, e01/e05/e09
  ~71-73%; text ALL HUF (772/769/770); lit-HUF litc range 12..62448
  (min litc=12: s05-n56-random e05/e09 modes 0x042); tok-HUF min tokc=11
  (tension w/ S5.5 (13,14]); top shapes lit-only 5177 / t+l+d 3165 /
  all-four 2916; u33 target = smallest e01/e05/e09 lit-only n=52..64.
- Q4-ANSWERS (508 dec): Q4a e00 per-u sharp onset table (u2: RAW21/HUF42
  43B minimal; u1 REPEAT@22; single-symbol never HUF; k=11 REFUTED);
  Q4b R=k+1 RAW->COMP flips + D2 litc13->14 HUF flip + texture-dependence
  (C4 litc18 no-HUF; low-u periodic never HUF); Q4c trailing drives m1,
  H2(dc1) stricter than H1(dc0), litc EXACT-gate; Q4d L4 {10,01};
  Q4e text240 HUF all levels (e00 190B m2110 / e01 103B m2101 /
  e05=e09 112B m2000 litc69), seq256 RAW x4.
- Q5-ANSWERS (3652 dec): Q1 sub-legs (not Q6 scope); B1 misfire
  (multi-tok RAW, arm tc==1); regime corrections; keyed discriminant.
- Q3-ANSWERS (4975 dec): N-regime table; QC knife-edge; QE R1-lenient
  (0x40 ACCEPT, emit-00); QB untestable.
- P1-ANSWERS: A1/A2/A3 s01-ctx gates; B1 unified length; B2 data-ranges;
  S3.3.d-bulk FALSIFIED.
- GAPLOG-u31: clean negative (Cand-A spec-illegal, Cand-B triple-blocked;
  single-symbol never HUF; k=11 REFUTED; u32+ proof bar).
- GAPLOG-u32: TC2 Final (u30-TC1 + ONE interior r2 esc3 + R[1,9] term,
  litc<=10 veto; 1721/0; byte-ident NOT claimed).
- OPEN-FIXES + REFRESH19: M35 = u32+c19 T1-T2 checkpoint; u6x->M36;
  Q4b+ still owed (Q6 feeds R-081/texture/L4/H1-H2); traps current.
- SPECFINAL-v2: S1.2 selectors {0xE00,E01,E05,E09} (= oracle algorithm
  ids); S1.5 scratch E00 323468/E01 1372044/E05 1388428/E09 8728460,
  dec 65536; S1.6 NULL scratch == canonical; S2.3 COMP =
  tag@0+ds u32@1+bo u16@5+fo u16@7, block len fo+10; S2.5 footer 5xu16
  modes,tokc,lenc,litc,distc, modes m1|m2<<3|m3<<6|m4<<9
  lit/tok/len/dist, HUF=2; S5.5 mode tests (0->RAW, all-eq REPEAT,
  n<=10 RAW, spec-HUF+rollback iff bits>=8n, tok (13,14], Test4 11-13
  RAW, const73); R-081 edge 11..50 OPEN; S5.7 L0 no-match tc1 dc0
  litc==n, L1 rep0-2B+1-hash no-lazy, L5 full+lazy, L9=L5+search.

## Derived container/API recipe (from above only)
- Oracle: compression_encode/decode_buffer(dst,dstcap,src,srclen,NULL,alg),
  alg in {0xE00,0xE01,0xE05,0xE09}. enc dst cap n+64 min 1024; dec dst
  128KB fixed (probes n<=16K); ret==n+memcmp = RT-OK; ret 0 = refuse.
- Parse: tag 00 RAW (ds@1, bytes@5, END@5+ds, len n+6); 01 COMP
  (bo@5,fo@7, footer@fo 5xu16, len fo+10); ff END. Multi-block walk.

## Q6 plan (budget <=6000 dec; enc uncounted per Q3 precedent)
- (a) per-u onset at e01/e05/e09: uniform-cycle-u textures, u in Q4a set,
  bisect RAW->COMP + first-HUF per (sel,u). ~650 dec.
- (b) text-shape minima: 3 minted text-ish textures x3 sels, min-n HUF.
- (c) litc sweep fixed u: e00 fine n-sweep (=litc) u in {2,5,8,14} +
  e05 D2-trail litc curve. ~400 dec.
- (d) HUF x rep-chain: scale TC2/TRAIL families to HUF onset? + forges.
- (e) smallest ACCEPTED HUF bytes overall: fine small-n grid all sels.
- Est total ~1900 dec. Track crashes/nondet (expect 0).

Next: o6.py fresh harness + Q4a-pin validation.

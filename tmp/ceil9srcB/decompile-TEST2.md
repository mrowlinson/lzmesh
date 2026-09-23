# Decompile 1:1 — TEST2 / terminator / length / header regions (tmp scratch, delete at end)
Pal (26.5 arm64) primary + Msh (27.0 arm64e) pairs. Manual pseudo-C from disasm, addr per line.
NOT for repo/spec (R3.45/47); tmp/ceil9srcB only, no commits.

## Map (encode frame; ctx = sp+0x38; x20=src, x21/24=litbase, w3/x3=E, w5=level, w28=pos)
ctx+0x00 src, +0x08 E(copybound), +0x10 out, +0x18 outlen, +0x1c outcap, +0x30 const 0x2156c,
+0x38 litbase, +0x40 litc, +0x48 lenbase, +0x50 lenc, +0x58 tokbase, +0x60 tokc,
+0x68 distbase, +0x70 dc, +0x80 recent[4], +0xa4/+0xb4 saved-recent, +0xc8 budget,
+0xcc rem, +0xd0 blkstart, +0xd4 stop, +0xd8 lpos.
sp+0x104 rem, +0x108 blkstart, +0x10c stop, +0x110 lpos, +0x98 tokc, +0x88 lenc.

## D1 head + level dispatch [Pal 1bd30-1bdbc | Msh 0x19630ed18-0x19630edb4]
```
if (E == 0) goto tiny;                    // 1bd30 cbz x3,1da34 | Msh ed18 cbz->a8c
litc = lpos = 1; lit[0] = src[0];         // 1bd68-1bd78 | Msh ed5c-ed6c (x24 litbase)
pos = w28 = 1;                            // 1bd7c | Msh ed74
HEAD: w8 = pos + 9;                       // 1bd80 add w8,w28,#9 | Msh ed78 SAME
  if (w8 > E) goto ABSORB;                // 1bd84 cmp; 1bd88 b.hi 1d960 | Msh ed7c/ed80 b.hi a9b4
  if (level > 4) {                        // 1bd8c cmp #4 | Msh ed84
    if (level == 5) goto L5;              // 1bda8/1bdac b.eq 1c294 | Msh eda0/eda4 b.eq edcc
    if (level != 9) return 0;             // 1bdb0/1bdbc | Msh eda8/edb0
    goto L9;                              // 1bdc0 b 1d020 | Msh edb4 b fb68
  }
  if (level == 0) goto L0;                // 1bd94 cbz 1c280 | Msh ed8c cbz edb8
  if (level != 1) return 0;               // 1bd98/1bda0 | Msh ed90/ed98
  goto L1;                                // 1bda4 b 1be94 | Msh ed9c b 1053c
```

## D2 L0 producer [Pal 1c280-1c290 | Msh 0x19630edb8-0x19630edc8]
```
L0: w28 = rem + lpos;  // = stop (no tokens spent)  // 1c280-1c288 | Msh edb8-edc0
  w9 = w28 + 9;        // 1c28c | Msh edc4 SAME bytes
  goto PAD;            // 1c290 b 1d900 | Msh edc8 b 1093c
```

## D3 shared token tail + per-token TEST2 [Pal 1c20c-1c27c | Msh 0x1963108d0-0x196310938]
```
// (length-escape write precedes: v=min(val,255); len[lenc++]=v; rem--; if val>=255 {len[lenc]=val32; lenc+=4; rem-=4;}
tok[tokc++] = (lit<<6)|(rep<<3)|len;      // 1c210-1c22c | Msh 108d4-108f4
rem--;                                    // 1c230-1c258 subset | Msh 108f8-10920 subset
m = max(tokc,lenc);                       // 1c23c-1c248 | Msh 10904-10910
stop = lpos + (m < 0x4000 ? rem : 0);     // 1c24c-1c25c | Msh 10914-10924
pos = w28 += adv;                         // 1c260 | Msh 10928 (w21 vs w19 rename)
w9 = pos + 9;                             // 1c26c | Msh 1092c SAME bytes
if (pos <= stop-ish && w9 <= E) goto L1;  // 1c270 cmp; 1c274 ccmp; 1c278 b.ls 1be94
  // exact: cmp pos,stop; ccmp w9,E,#2,lo; b.ls loop. pos==stop loops once more (Z).
goto PAD;                                 // 1c27c b 1d900 | Msh (falls into PAD)
```

## D4 skip TEST2 x2 [Pal 1c9b8-1c9e0, 1d8dc-1d8fc | Msh 0x19630f504-0x19630f528, 0x196310458-0x19631047c]
```
w9 = pos - lpos;                          // 1c9c0 | Msh f50c/10460
w19 = pos + (w9 >> 8); pos = w28 = w19+1; // 1c9c4-1c9c8 | Msh f510-f514 / 10464-10468
w9 = pos + 9;                             // 1c9cc | Msh f518 / 1046c SAME bytes
cmp/ccmp/b.ls as D3 else goto PAD-ish;    // 1c9d0-1c9e0 | Msh f51c-f528 / 10470-1047c
```

## D5 PAD + split/absorb + step-4 [Pal 1d900-1da08 | Msh 0x19631093c-0x196310a64]
```
PAD: if (w9 /*pos-or-stop + 9*/ > E) goto ABSORB;  // 1d900 cmp; 1d904 b.hi | Msh 1093c/10940 SAME
SPLIT: m = max(tokc,lenc);                // 1d908-1d914 | Msh 10944-10950
  x1 = lpos + ((rem<=39 || m<0x4000) ? rem : 0);   // 1d918-1d930 | Msh 10954-1096c
  // exact: cmp rem,#0x27; ccmp m,#0x4000,#2,gt; csel; add w1,w9,w8(lpos)
  r = Flush(ctx, x1);                     // 1d940 | Msh 1097c (bl MshEncoderFlush)
  if ((int)r >= 0) goto HEAD;             // 1d958 tbz w0,#31,1bd80 | Msh 109ac tbz->ed78
  goto WHOLE_RAW;                         // 1d95c | Msh 109b0
ABSORB: r = Flush(ctx, E);                // 1d960-1d968 | Msh 109b4-109bc
  if ((int)r < 0 || outlen > E) goto WHOLE_RAW;    // 1d970-1d980 | Msh 109c4-109d4
  goto DONE_TAIL;                         // (1d980 b.ls 1d9e8 | Msh 109d4 b.ls 10a3c)
WHOLE_RAW: if (E+5 > dstcap) return 0;    // 1d984-1d990 | Msh 109d8-109e4
  out = RAW(E); outlen = E+5; memcpy;     // 1d994-1d9e4 | Msh 109e8-10a38ish
DONE_TAIL: if (outlen >= dstcap) return 0;// 1d9e8-1d9f0 | Msh ...
  out[outlen++] = 0xFF; return outlen;    // 1d9f8-1da08 | Msh 10a4c/10a54
tiny(E==0): (1da34: w8=w9=0) -> cmp 0,0 -> DONE_TAIL writes FF, returns 1. // Msh a8c-ish
```

## D6 Flush terminator + length [Pal 1da7c-1db2c, 1dc80-1dce4, 1e24c-1e2a8 | Msh +0x?? pairs]
```
R = w21 = x1 - lpos;                      // 1da9c subs | Msh 10af8 subs w21,w20,w8
if (R == 0) goto TOK0;                    // 1daa0 b.eq 1dae0 | Msh 10afc b.eq 10b40
if (R != 1) goto BULK;                    // 1daa8 | Msh 10b04 b.ne 10c98
  lit[litc++] = src[lpos++]; rem--;       // 1daac-1dad8 | Msh 10b08-10b38
TOK0: lpos += 2; tok[tokc++] = R<<6; rem--;  // 1dae0-1dafc (R==0: tok 0x00; R==1: tok 0x40)
  goto STOPUPD;
BULK: memcpy16(lit+litc, src+pos, R);     // 1dc80-1dcb4 (quad loop; memcpy if x1+15>E)
  litc += R; lpos += R; rem -= R; lpos += 2;  // 1dcb8-1dcdc | Msh 10cd0-10cf4
  t = R - 3;                              // 1dce0 subs w8,w21,#3 | Msh 10cf8 (a8 0e 00 71)
  if (t >= 0) goto LENESC;                // 1dce4 b.hs 1e24c | Msh 10cfc b.hs 113c0
  tok = 0x80; goto TOKEMIT;               // R==2: 1dce8-1dcec | Msh 10d00-10d04
LENESC: v = min(t,255); len[lenc++]=v; rem--;  // 1e24c-1e274 | Msh 113c0-113ec
  if (t < 255) goto LEN1;                 // 1e278 cmp; 1e27c b.lo | Msh 113f0/113f4
  len[lenc] = t32; lenc += 4; rem -= 4;    // 1e280-1e2a0 | Msh 113f8-1141c
LEN1: tok = 0xC0;                         // 1e2a4 | Msh 11420
TOKEMIT: tok[tokc++] = tok; (rem--;)      // -> 1daec | Msh -> 10b4c
STOPUPD: stop = lpos + (max(tokc,lenc)<0x4000 ? rem : 0);  // 1db0c-1db2c | Msh 10b70-10b90
```
lc(R): R<=2: +0 bytes (tok 0x00/0x40/0x80). R>=3: 1 + (R-3>=255 ? 4 : 0).
  R-3<=254 <=> R<=257: THE 257 (emergent; no such immediate).

## D7 Flush sum-check + header +9 [Pal 1db3c-1dbd0 | Msh 0x196310b98-0x196310bf4]
```
sum = lenc+litc+tokc+5*dc;                // 1db3c-1db50 | Msh 10b98-10bb4
if ((sum>>4) > 0xF40) return -1;          // 1db54-1db5c | Msh 10bb8-10bc0
outlen9 = outlen + 9;                     // 1db68 add w10,w22,#9 | Msh 10bcc add w9,w26,#9
outlen = outlen9;                         // 1db6c | Msh 10bd0
if (outlen9 > outcap || out == NULL) return -1;  // 1db70-1db7c | Msh 10bd4-10bdc,10c5c
out[outlen_old] = 0x01;                   // 1dbb8-1dbc0 | Msh 10be0-10be8 (x27 base)
u32(out+1) = x1 - blkstart; /*decoded*/   // 1dbc4-1dbcc | Msh 10bec-10bf4
if (ctx+0x30 < 0x100) goto RAWPATH; // DEAD: const 0x2156c // 1dbec-1dbf4 | Msh 10c10-10c1c
...Huffman... else RAWPATH: tag=0x00 etc; budget<<=1 cap 0xF3F0; blkstart=lpos=x1; stop=x1+budget; return 0.
```

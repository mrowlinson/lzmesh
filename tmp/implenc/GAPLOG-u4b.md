# GAPLOG-u4b — enc-u4-RACER verification (sibling u4 section)

Role: u4-RACER. Marker TODO-u4 GONE on read; sibling u4 section present
(lines 559-1019). VERIFY path: compile + spec review. NO code edits.
Sources read: SPECFINAL.md (S1-S7 + App A-E), lzmesh.h, DECISIONS.md,
GAPLOG-u1/u2/u3, lzmesh_enc.c (full).

## Compile

`cc -std=c11 -Wall -Wextra -fsyntax-only tmp/implenc/lzmesh_enc.c
-Itmp/portrepo/include`: PASS, exit 0, zero warnings, 2026-09-17.

## VERIFIED (spec-pinned, match spec text)

- V1 modes_pack m1|m2<<3|m3<<6|m4<<9 + mode_ok 0-2 / 3-7 reject (S2.5/S3.2/S7.2).
- V2 empty_mode_ok count0->RAW (S2.6).
- V3 sel/token (lit<<6)|(sel<<3)|len, sel=new?4:rep; rep<=2 emittable (S3.9).
- V4 len long iff v>=0xff, 5B else 1B; lit_run=lit-1 (S3.10).
- V5 dist_split inverse of d=(8<<sb)+low+8*suf-7, (8<<sb)=0 for sb>=29,
  u32 wrap (S3.11/S6.3); suffix iff d>=9 (S3.6).
- V6 recents init {1,1,1,1} (S3.12).
- V7 mode_trivial 0->RAW / all-equal->REPEAT / 8n<=n+73->RAW / else HUF
  candidate; rollback bits>=8n (S5.5). n<=10 <=> 8n<=n+73 exact.
  tok (13,14] step falls out via rollback; consistent-by-construction.
- V8 pad0_one (distc>=8)||(lane<distc); btab 6 entries exact; k<=7;
  lane_final data|(P<<m) (S5.6).
- V9 term escape R>=3; clamp min(end,ds) (S5.3.a/S2.8).
- V10 comp_gates_ok C2 ds0 / C4 bo<9 / C5 bo>fo / C6 fo>=ds (S2.3).
- V11 w23 = min(34-clz(nsym),maxlen) (S3.7); nsym==0 -> 0.
- V12 canon LSB-first rbit canonical assignment correct (traced 1+2+2 case).
- V13 huff_bits = 73 + sum(freq*len) (S5.5 const73).
- V14 footer_emit five u16 order modes,tok,len,lit,dist (S2.5).
- V15 S5.3.a terminator pieces in u3 (token/class/lc) match spec rows.

## DISCREPANCIES (functional, need owner/merge action)

- D1 MAJOR pm_pass lengths are rank-proportional approximation
  (`lens=(i*L)/n+1`, G-PM comment), NOT package-merge. S3.7 mandates
  package-merge; plain/rank lengths forbidden. Byte-identity BLOCKED.
- D2 MAJOR build() never enforces Kraft==0x10000 exact gate (S3.7);
  pm_pass always returns 1 so quantum-doubling path is dead. Approx
  lengths (e.g. n=3,L=10 -> Kraft 37376) would decoder-reject.
- D3 MINOR pm_pass uses static mutable pm_w/pm_o scratch: breaks M9
  thread-safety; caller idx/dep/cnt params already exist but dep/cnt
  unused. Move to caller scratch at merge.
- D4 COSMETIC canon first next[] block computes dead values; harmless,
  real assignment in second block. Cleanup at merge.
- D5 SCOPE no COMP bitstream/block-writer emit fns, no two-level header
  writer (S3.8), no lane/batched emit (S3.5/S6.1); want_comp=0 stub;
  lzmesh_encode unwired (u1 RAW fallback stands). Merge remainder.

## GAPS (ambiguous, sibling choice recorded or needed)

- G-MAP m1..m4 -> stream mapping assumed tok,len,lit,dist (footer count
  order); S3.1 fetch order is lits/toks/lens/dists. NEEDS-RULING (noted).
- G-MTF recents_update MTF-dedup vs plain 16B shift (S3.12.a "shift per
  token"). Choice undocumented vs spec; vectors decide.
- G-FOOTEND footer LE assumed (consistent with u1 G7 enc1 vector).
- G-W23NSYM w23 takes total nsym incl zero-freq; spec nSym live-vs-total
  unstated. Recorded.
- G-DEG1 n==1 build assigns single 1-bit code (Kraft 0x8000, would fail
  exact gate); unreachable via mode_trivial all-equal->REPEAT. OK pending D2.
- G-PADGATE B-hi L00-path gate per S5.6 OPEN (U3 discriminator unrun). Noted.
- Inherited blocks: R-002 (u2 F5 stub), R-100 (fo model), S5.9 labeling.

## PERF notes (App. B)

- Helpers O(1)/O(n); pm_pass O(L*n) one-shot per substream; no per-symbol
  alloc/refill. Table-driven emit pending with D5.

## Verdict

Sibling u4 helpers V1-V15 VERIFIED spec-exact. Table-build core NOT
verified: D1+D2 block byte-identity Huffman claims. No code touched.

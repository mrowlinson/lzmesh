# GAPLOG-u4d — Huffman + block writer + mode-select/rollback + padding + seam (S2/S3/S5)

Owner: u4-RACER-D. Scope: TODO-u4 section + `lzmesh_encode` COMP seam only. u1/u2/u3 untouched.
Sources read: SPECFINAL.md (S1-S7 + App A-E), `lzmesh.h`, DECISIONS.md, GAPLOG-u1/u2/u3.
Marker TODO-u4 was PRESENT at read → implemented (race: implement path).

## Implemented (spec-pinned, self-tested)
- Footer/modes (S2.5/S3.2/S2.6/S7.2): `modes_pack` (m1|m2<<3|m3<<6|m4<<9),
  `mode_ok` (3-7 reject), `empty_mode_ok` (count0-RAW), `footer_emit` (5x u16).
- Token (S3.9): `sel` (new?4:rep), `token` ((lit<<6)|(sel<<3)|len),
  `rep_emittable` (never sel 3); self-test: (3,rep0,0)->0xC0 matches S3.13 E00 tok.
- Length (S3.10): `len_is_long` (v>=0xff -> ff+u32, 5B), `len_nbytes`, `lit_run` (lit-1).
- Distance (S3.11/S6.3): `dist_split` (sb via u3 + low/suf, u32 wrap, 0 for sb>=29),
  `dist_has_suffix` (d>=9); self-test: 17-value round-trip incl sb24 (200M) exact.
- Recents (S3.12): init {1,1,1,1}, MTF-dedup update, save (RAW restore contract).
- Mode-select/rollback (S5.5): `mode_trivial` (0->RAW, all-equal->REPEAT,
  8n<=n+73 i.e. n<=10 ->RAW, else HUF candidate), `huff_rollback` (bits>=8n),
  `huff_bits` (const73 + sum f*len). tok (13,14] step treated as consequence, not rule.
- Padding (S5.6): `pad0_one` (RULE-PAD1 exact), `btab` (6 listed cells verbatim),
  `k_in_range` (0..7), `lane_final` (data|(P<<m)).
- Terminator remainder (S5.3.a/G-TERM): `term_is_escape` (R>=3), `term_clamp` (+2->ds).
- COMP gates (S2.3): `comp_gates_ok` (C2 ds0, C4 bo<9, C5 bo<=fo, C6 fo<ds strict).
- Huffman core (S3.7): `w23` (min(34-clz(nsym),maxlen)), `pm_pass` (KMT
  package-merge, parent pointers, caller scratch, O(L*n), no alloc/static),
  `build` (w23 limit, doubling rebuild, infeasible->0 so caller rolls to RAW),
  `kraft16`/`kraft_ok` (==0x10000), `rbit`, `canon` (ascending per-length, rbit
  LSB-first), scratch sizers (items 9*L*nsym u32, sel 2*L*nsym B).
  Self-test: {1,1,8}->{2,2,1}, uniform4->{2,2,2,2}, skewed6@L4->{1,2,4,4,4,4}
  (cost 384, hand-verified optimal), Kraft exact all; degenerate n=1 -> len 1.
- Seam: `want_comp` (0 until merge) + fail-safe call in `lzmesh_encode`
  (nonzero pre-merge returns 0, never partial COMP). Encode vectors re-verified
  byte-identical (enc0, enc1, invalid-level, scratch9).

## Gaps
- G-MAP [NEEDS-RULING]: m1..m4 -> stream mapping unstated. CHOICE: slot order =
  footer count order (tok,len,lit,dist). One-arg change at call sites if ruled
  fetch-order (lit,tok,len,dist).
- G-BOFO [NEEDS-RULING, BLOCKS COMP EMIT]: bo/fo field widths unstated (S2.3
  names offsets only). No COMP header bytes written; gates only. Merge must rule
  widths (+endianness, presumed LE per u1 G7) before any emit lands.
- G-HDRBIT [BLOCKS COMP EMIT]: two-level header bit layout (S3.8: 11x3b meta +
  32b bitmap + packed lengths + symbols RR) + lane index framing (S3.3) + bit
  order below the level of detail needed for byte-exact emit. Lengths/codes
  (this lane) are merge-ready; the bit-packer is NOT written (not guessed).
- G-GROUP: 32-group bitmap grouping (symbol stride) unstated; no code written.
- G-LENENC: S3.10 inline 3/7|0x1f token-field mapping unstated; only the
  >=0xff 5B rule implemented. One-fn change when ruled.
- G-MTF: "16B atomic move-to-front shift" (S3.12.a). CHOICE: MTF with dedup
  ("move-to-front" operative). Plain-shift flip = ~5 lines if decode lane rules so.
- G-TERMPAY: R>=3 escape payload bytes past C0 unstated; predicate + clamp only.
- G-PADTAB: B-TAB cells beyond the 6 listed (lastL,k) unstated. CHOICE: 0
  (matches non-L00-hi-zero rule). Discriminator R-058 still open (U3/GATE).
- G-QUANTUM: w23/overflow semantics read as initial-limit-then-double (S3.7);
  feasible at w23 by construction (2^w > nsym); doubling path untriggered in
  tests. If "quantum" means freq-scaling instead, `build` loop is the one fn.
- G-KRAFT16: exactness gate in 2^16 units valid for maxlen<=16 (spec uses 10/5).
- G-PM: KMT tie-break (package-before-singleton on equal weight) is spec-silent;
  deterministic + optimality-preserving. Cross-check vs decode lane at merge.
- G-SB (inherited u3): `dist_split` trusts `u3_sb_of`; if width model flips, both move.
- Merge contract (NOT in this lane): block scheduler driving u1 scratch carve +
  u2 finder + u3 lazy/budget + u4 emit; fo model (R-100); F5 (R-002); bo/fo +
  header bit layout (G-BOFO/G-HDRBIT); meta-level build (maxlen 5, same `build`
  fn); speculative HUFFMAN write + rollback residue into pads (S5.5.b).

## Non-goals (deliberate)
- No COMP bytes emitted: would be unvalidatable (no decode lane contact) and
  risk decoder-invalid output. S5.9 non-parity label (u1 G10) stands.
- No `lzmesh_encode` behavior change: seam is fail-safe; all u1 vectors preserved.
- Byte-identity NOT claimed: blocked by R-002 (F5 stub), R-100 (fo), G-BOFO/G-HDRBIT.

## Compile
- `cc -std=c11 -Wall -Wextra -fsyntax-only tmp/implenc/lzmesh_enc.c -I tmp/portrepo/include`: clean, 0 warnings.
- `cc -std=c11 -Wall -Wextra -c ...`: clean, 0 warnings (obj to /tmp, removed).
- Piped self-tests (no files written, transient bins removed): U4-SELFTEST
  ALL-PASS (38 checks) + U4-ENCODE-UNCHANGED ALL-PASS (4 checks).

## PERF notes (App. B)
- Table build one-shot per substream, O(L*n) time, caller scratch (<=97KB @
  256sym/L10, fits u1 carve), no alloc, no statics (M9 thread-safe), no
  per-symbol refill; emit path is table-driven O(n). E09-vs-E05 cost split
  lives in finder/lazy call scope (u2/u3), not here.

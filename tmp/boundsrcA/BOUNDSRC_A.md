# BOUNDSRC_A — encoder fresh-match distance bounds (static + 1 dynamic)
Style: terse fragments. Wall: clean-room. LZMESH reads: KICKOFF full; 03 full;
02 L1-1001; 10 L133-298 ONCE. No LZMESH-doc search. Sibling: CONSISTENCY*.md heads only.
Tools: nm/otool/xxd/ipsw/r2+rz-ghidra/capstone/lldb(own harness). No commits.

## Verdict
Bounds TABLE-driven, not immediate-encoded. u32 table maxDistance[7], indexed min(len,6),
exclusive-upper compare. TAKE_fresh(d,len) ⟺ d < maxD[min(len,6)].
- len 3: d<=4095 (bound 4096). DYNAMIC-CONFIRMED (H2 site, d4095 TAKE / d4096 SKIP).
- len 4: d<=65535 (bound 65536). Static only.
- len 5: d<=1048575 (bound 1048576). Static only.
- len>=6: d<0x80000000 (unbounded). Static only.
- len<3 fresh: never (bound 0). Static only.
Decoder never references table (encoder-only policy, static corroboration).

## Evidence — table
- Symbol: _ZL14MshFilterMatchjj.maxDistance (27.0-sim), .maxDistance (26.5 Pal unexamined).
- Sim27 addr 0x25d3003a4, 28B (next sym _kBrotliInsBase @0x3c0). Fileoff 398244.
- Host27 (26A428) fileoff 0x65c24 → VM 0x1917ACC24. Same 28 bytes, unique in file.
- Bytes: 00 00 00 00 x3 | 00 10 00 00 | 00 00 01 00 | 00 00 10 00 | 00 00 00 80
- u32le x7: [0, 0, 0, 4096, 65536, 1048576, 2147483648]. No other claimant; exact.

## Evidence — (a) immediate hunt (values 4095/4096/65535/65536/1048575/1048576, hex+dec+lsl#12)
- Global 516 hits / 99121 insns (Brotli/Rav/LZ4/Huffman-shared; out of scope).
- Msh encoder fns: 4 hits, ALL triaged OUT (zero bound compares):
  - E1 0x25d2a0ebc [_msh_encode_scratch_size] orr w10,w9,#0x100000 — scratch math.
  - E2 0x25d2a0fc8 [_msh_encode_buffer] add x9,x9,#0x10,lsl#12 — +65536 align/carve math.
  - E3 0x25d2a1628 [_msh_encode_buffer] tst w11,#0xffff — u32-xor 2B quick-probe.
  - E4 0x25d2a23ac [_msh_encode_buffer] tst w11,#0xffff — same idiom, second site.
- Decoder-side (noted, out of scope): msh_decode_scratch_size mov #0x10000; decode_buffer cmp #0x10,lsl#12.

## Evidence — table use sites, sim27 (adrp+add #0x3a4 → ldr w,[base,idx,uxtw#2])
All in _msh_encode_buffer (0x25d2a0edc-0x2dc0). Common head: rbit/clz extend → len →
cmp #0x6; mov #0x6; csel idx,lo → ldr bound → sub d,cur,cand → cmp d,bound.
- S1 0x25d2a18b0 load@0x18b8 (x11/w9) sub w21 → b shared-cmp 0x25d2a1b60
- S2 0x25d2a1b50 load@0x1b58 (x10/w9) sub w21 → cmp w21,w9 @0x1b60; b.hs rej@0x1d2c; cbz w8 rej
- S3 0x25d2a2630 load@0x2638 (x12/w9) sub w19 → b shared-cmp 0x25d2a28e0
- S4 0x25d2a28d0 load@0x28d8 (x11/w9) sub w19 → cmp w19,w9 @0x28e0; b.hs rej@0x2c58; cbz w8 rej
- S5 0x25d2a2af4 load@0x2afc (x12→w12) sub w10 → cmp w10,w12 @0x2b04; b.lo take@0x2bec else skip@0x2c24
- S6 0x25d2a2bd4 load@0x2bdc (x11→w11) sub w10 → cmp w10,w11 @0x2be4; b.hs skip@0x2c24; cbz w21 skip; take@0x2bec
Context: S1/S2+S3/S4 pre-lazy fresh-hash (cmp #0x27=39, clz dist-cost, lsl2 4x, +4/+8 below);
S5/S6 +1/+2 chooser (cost cmp lsl2/+4). Triage: 6/6 match-take-path, 0 OUT.
Decoder refs: rep_distance/4/8 only (6x); maxDistance 0x (encoder-only).

## Evidence — (b) TOP-1 decompile (_msh_encode_buffer, r2+rz-ghidra, tmp-only top1-*.txt)
Predicate at pdg L628-636 + L658-665 (S2/S1), verbatim shape:
  len=uVar14; if (5<len) idx=6; bound=*(MshFilterMatch...maxDistance+idx*4);
  d=cur-cand; if (d<bound) goto take;
Table symbol rendered MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_.
Clamp `if(5<len)idx=6` ⟺ idx=min(len,6). Caveats: goto-heavy; 1 unreachable-block warn @0x2dbc (tail pad).

## Evidence — (c) ONE dynamic confirm (lldb, own harness, host 27.0 26A428)
- Harness: N=12288 xorshift base, plants ABC@0+ABC@d (cases 1-6), ABCD control (7-8),
  AB-repeat CDE plants (9-10); levels E05/E01/E09. Static: 10/10 rt-OK, scratch 65536/1388428.
- Host sites (file VM + slide 0x4bbc000, TEXT base 0x196303000): 6/6 adrp→table decode PASS.
  H1 load@...306c→H2cmp; H2 cmp@...5330 d=w21/b=w9 take@...533c skip@...5504;
  H3 load@...3e00→H4cmp; H4 cmp@...40c4 d=w26/b=w9 take@...40d0 skip@...4458;
  H5 cmp@...42f0 d=w11/b=w12; H6 cmp@...43e4 d=w11/b=w13; take@...43f0 skip@...4428.
- Verdict lines (whole-run counts: exactly 2 filter events, both H2/idx3):
  - case9 ab3 E05 d=4095: H2 via-load=H1 idx=3 d=4095 bound=4096 → TAKE edge fired.
  - case10 ab3 E05 d=4096: H2 via-load=H1 idx=3 d=4096 bound=4096 → SKIP edge fired.
- Random-base cases (1-8, incl E01/E09 + len-4 control): ZERO filter events — no candidate
  reaches filter (8B-hash miss / no probes), consistent with enc-flat 12294.
- AB-case single-event each: periodic matches ride rep path (no filter); only novel CDE
  plant traverses fresh-hash + filter. H4/H5/H6 silent this run (paths unexercised).
- Prior lldb invocations: 2 setup-debug (no-run/bp-mechanics, 0 filter observations) +
  2 -F-vs-API mechanism tests + 2 config-only runs. One confirm run holds all evidence.

## Port MUSTs
- MUST enforce as ENCODER candidate filter only: accept fresh (d,len) ⟺ d < maxD[min(len,6)],
  maxD=[0,0,0,4096,65536,1048576,0x80000000] (exclusive-upper form, u32).
- MUST apply to every fresh-hash candidate pre-lazy AND +1/+2 chooser probes (6 inlined sites).
- MUST reject fresh len<3 (idx0-2 bound 0). Rep-distance path MUST bypass filter (immediate take).
- MUST NOT enforce in decoder: accept any d>=1 within written bytes (C13); beyond-bound MUST decode.
- MUST use unsigned compare; len clamp min(len,6) (NOT min(len,5): idx6→2^31 is the unbounded arm).
- Byte-identity: filter sits BEFORE lazy cost/backward-ext (a d4096-L3 never reaches chooser).

## Unresolved
- U1: idx4/idx5 arms (65535/1048575) + idx6 (2^31) — static only, no dynamic events this run.
- U2: H4/H5/H6 compare sites never fired — paths unexercised (only H2 confirmed live).
- U3: H1-vs-H2 load split: this run both events via H1; H2-load conditions unknown.
- U4: E00/E01/E09 share same filter code? E01/E09 silent in random ctx (no candidates, not absence).
- U5: 26.5 Pal table values not dumped (assumed same; unchecked).
- U6: rep-path filter bypass inferred from AB silence, not traced.
- U7: decoder beyond-bound ACCEPT (coordinator black-box) not re-probed here; static support only.
- U8: host/sim H5/H6 idx-reg differ (w12/w11 vs w10) — codegen drift, semantics same.

## Files (all tmp/boundsrcA/, delete at track end)
BOUNDSRC_A.md CHECKPOINT-0..5.md nm-all.txt nm-msh.txt text-disasm.txt hunt.py hunt-out.txt
adrp.py adrp-out.txt top1-pdg.txt top1-clean.txt hostscan.py host-sites.txt harness.c harness
confirm.py run.lldb lldb-confirm.log cache-out/libcompression.dylib host-out/libcompression.dylib
Target SHAs: sim27 010fdddf…75ae3 (6377472B, my ipsw extract); host 26A428 extract 6549504B.

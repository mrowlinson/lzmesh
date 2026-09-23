# MINLENSRC — encoder min-length gates: source findings
Terse fragments. Numbers first. All addrs unslid file vaddrs unless noted run= (slide 0x4bbc000).

## 0. Verdict (exact min-len predicates, E05/E09 = L5/L9 loops)
- fresh: min L3. L2 impossible (no 2B hash; maxD[2]=0). L3 needs dist<4096; L4 dist<65536; L5 dist<1048576; L6+ unconstrained (dist<2^31).
- rep0: min L2, any distance (no filter on rep path).
- rep1/rep2: min L4, any distance.
- rep3: NEVER as rep (no finder emits sel3; MTF supports sel3 but unreachable).
- NO gain gate: no length-vs-cost rejection anywhere; lazy only DEFERS (to +1/+2), final cbnz always takes (len>0 guaranteed).
- L1 (E01): fresh min L6, rep0-only min L2, no rep1/2/3, no lazy, no filter.
- L0 (E00): no match finding at all.

## 1. Port-harness MUSTs (exact consts)
- MUST fresh-verify widths: H1 7B (mask 0xffffffffffffff), H2 5B (0xffffffffff), H3 3B (0xffffff). Order H1->H2->H3, first pass wins.
- MUST ext-start lens equal verify widths (7/5/3); rep ext-starts 2/4/4.
- MUST maxDistance[7] = [0,0,0,4096,65536,1048576,2147483648]; filter = dist < maxD[min(len,6)] (STRICT, b.hs rejects).
- MUST apply filter ONLY to H2/H3 takes (H1 len>=7 skips: maxD[6] passes all).
- MUST rep order rep0(2B tst)->rep1(4B cmp)->rep2(4B cmp)->hash; first hit short-circuits rest.
- MUST rep-take immediate (no lazy, no filter, no backward-ext).
- MUST lazy (fresh only): backward-ext (cap = litrun, see note) -> len>39 take -> cost/defer -> final take. Deferral targets: +1rep0 (2B), +1hash (L5: 7B single-probe; L9: full 7/5/3 + filter), +2rep0 (3B).
- MUST loop guard: match-find only while pos+9 <= len (tail <9B = literals).
- MUST skip-ahead: on NOMATCH pos += 1 + (litrun>>8); skipped literal-pos NOT hash-inserted (probes must sit at VISITED pos with small litrun).
- MUST take codes: rep0=0, rep1=-1, rep2=-2, fresh=dist>0. sel3 (rep3) unreachable: never emit.
- MUST NOT invent gain gate (no min-len-vs-cost reject). MUST NOT apply filter to reps.
- L1 MUSTs: rep0 2B-ldrh; fresh 6B-tst (mask 0xffffffffffff); take immediate; levels dispatch w5: 0->literal, 1->L1, 5->L5, 9->L9.

## 2. Static sites (sim 27.0 010fdddf…75ae3, _msh_encode_buffer @0x25d2a0edc)
L5 loop @0x25d2a1610:
- REP0: ldr 0x…161c b87c4a8a / ldr 0x…1620 b8684a8b / eor 0x…1624 4a0a016b / TST 0x25d2a1628 72003d7f (tst w11,#0xffff) / b.eq 0x…162c 54000300 -> ext mov w22,#2 @0x…1690 52800056, w21=0.
- REP1: ldr 0x…1638 / CMP 0x25d2a163c 6b0b015f (cmp w10,w11 = 4B) / b.ne 0x…1640 -> mov w22,#4 @0x…1648 52800096, w21=-1.
- REP2: CMP 0x25d2a16e0 6b0b015f / b.ne -> hash / mov w22,#4 @0x…16ec, w21=-2.
- REP3: no check in loop (grep 0xcc/0xd0 refs: only rep1/rep2 slots; sp+0xd4 never read in finder).
- H1: eor 0x…1840 ca08000d / TST 0x25d2a1844 f240ddbf (56b=7B) / b.eq -> mov w8,#7 @0x…1ac4 -> 0x…1b68 NO filter.
- H2: TST 0x25d2a1850 f2409d9f (40b=5B) / b.eq -> mov w8,#5 @0x…1b08 -> filter2.
- H3: eorw 0x…1858 4a080208 / TST 0x25d2a185c f2405d1f (24b=3B) / b.ne 0x…1860 -> NOMATCH 0x…1d2c / else mov w8,#3 @0x…1868 -> filter1.
- FILT1: cmp#6 0x25d2a18a4 7100191f / min / adrp+add#0x3a4 0x…18b0 f00002eb / 0x…18b4 910e916b / ldr 0x…18b8 b8695969 / CMP 0x25d2a1b60 6b0902bf / b.hs 0x…1b64 -> NOMATCH (reject iff dist>=limit, unsigned).
- TAKEJOIN: cbnz 0x25d2a1d28 35ffd088 -> 0x…1738 (w21 code, w22 len, x27 pos). w8>=3 always -> always taken.
- LAZY probes: +1rep0 ldrh-cmp 0x…1be8 / +1hash 7B-tst 0x…1c70 f240dd7f / +2rep0 3B-tst 0x…1c8c 72005d7f / len>39 cmp#0x27 0x…1ba8.
L1 loop @0x…1210: rep0 ldrh 0x…121c/1220 cmp 0x…1224 b.ne->hash, mov w19,#2 @0x…1230; fresh tst6B 0x…12d4 f240bd7f b.eq->mov w19,#6 @0x…12fc. No lazy/filter/rep1-3.
L9 loop @0x…2394: mirrors L5 (rep0 2B 0x…23ac / rep1 4B 0x…23c0 / rep2 4B 0x…2464 / H1 7B 0x…25c4 / H2 5B 0x…25d0 / H3 3B 0x…25dc / filt 0x…2624+ / take cbnz 0x…2c54). +1 = full 3-hash search + filter (0x…2a80/2a8c/2a98, filt 0x…2ae8/2bc8).
Filter-site census (encode_buffer): 6x add#0x3a4 (L5x2, L9x4 incl +1-search x2). Decoder refs to maxD/tst: 0. No cmp#2/#3/#4 gates anywhere (cmp#4 hits = level-dispatch + 0x4000 caps only).
Calls out of encode_buffer: bzero stub 0x25d377d7c, memcpy stub 0x25d377e54, MshEncoderFlush x2. No helper in take path.
Flush/AppendStream: no tst; sole cmp#4 = lane-index max(4,…) @0x25d2a355c (bit layout, excluded).
Msh symbols total 11; NO standalone MshFilterMatch/MshCopyFirst16 fns (inlined; tables only).

## 3. Static sites (host arm64e cache, second build; cache vaddrs; run = +0x4bbc000)
L5: REP0 0x191752de8 (7f3d0072) / REP1 0x191752dfc / REP2 0x191752ea0 / H1 0x191752ff8 (bfdd40f2) / H2 0x191753004 / H3 0x191753010 (1f5d40f2) / FILT 0x191753330 / TAKE 0x191752ef4 (cmp w21,#0; regs w21 code, w27 len, x26 pos) / NOMATCH 0x191753504. Bytes verified LIVE via lldb memory read (verify.lldb transcript).
L1: REP0 0x191754550 / H6 0x191754658 (5fbd40f2; Rd x10 vs sim x11, same mask) / TAKE 0x1917545a0 (w26 code, w21 len, w28 pos).
L9: REP0 0x191753b80 / REP1 0x191753b94 / REP2 0x191753c38 / H3 0x191753da4 / FILT 0x1917540c4 / TAKE 0x191753c8c (w26 code, w21 len, x27 pos).
Deltas sim->host: pacibsp prologue (+4B shift); x19->x21 scratch base; L5 MTF regs r26/r28 swapped; L1 loop placed after L9. Gate masks/regs otherwise identical.
Pal 26.5 (structure-only): same tst pattern (6B 0x1bf58; 2B 0x1c2b4; 7/5/3B 0x1c4c8/4d4/4e0; +1 7B 0x1c8fc; +2 3B 0x1c918; L9 mirrors).

## 4. maxDistance (3 builds, identical)
- sim27 @0x25d3003a4 fileoff 398244: 00..00 00100000 00000100 00001000 00000080 = [0,0,0,4096,65536,1048576,2147483648].
- host @0x1917acc24 (cache) = same (ipsw dump + LIVE lldb mem read run 0x196368c24).
- pal26.5 @0x7b4c0 fileoff 505024 = same. Stable across rename + builds.

## 5. Dynamic (own harness minlen_probe.c + lldb addr-bps; slide 0x4bbc000, stable 2/2 runs)
- T1/E05 fresh-L2: 151 pos, 0 takes. @80: REP0 low16=0x117c skip; REP1/2 4B differ; H1/H2/H3 masks nonzero (x8=0x24bed416 low24=0xbed416); NOMATCH. => L2 never. (trace_T1_E05.txt 1057 hits)
- T2/E05 fresh-L3: 1 take (80,3,60=0x3c NEW). @80: reps skip; H1/H2 skip; H3 x8=0x5e000000 low24=0 TAKE; H3MOV; FILT 60<4096 PASS; TAKE. => L3 take. (trace_T2_E05.txt)
- T3/E05 rep1-L3: takes (48,40,40) (140,40,44) (180,3,40 NEW). @180 (rep1=40): REP1 w10=0x1c48e289 vs w11=0xe348e289 (top byte differs) skip; H3 x8=0xff000000 low24=0 TAKE; FILT 40<4096; TAKE code=0x28 (positive=NEW, not -1). => L3 at rep1 dist goes NEW. (trace_T3_E05.txt)
- T4/E05 rep1-L4: takes (48,40,40) (140,40,44) (180,4,-1). @180: REP1 w10==w11==0xe348e289 TAKE; R1MOV; TAKE code=0xffffffff; NO H/FILT at 180 (short-circuit). => rep1 min L4 as REP. (trace_T4_E05.txt)
- T6/E05 rep0-L2: takes (48,40,40) (140,40,44) (190,2,0). @190: REP0 w11=0xbcff0000 low16=0 TAKE; R0MOV; TAKE code=0. => rep0 min L2. (trace_T6_E05.txt)
- T2/E01: 0 takes. @80: REP0 ldrh 0xbbaa vs 0xaad6 skip; H6 low48=0x9c062460d416 skip; NOMATCH. => E01 fresh min 6. (trace_T2_E01.txt)
- T2/E09: 1 take (80,3,60 NEW) via L9 H3+FILT (same x8=0x5e000000). => E09 = E05. (trace_T2_E09.txt)
- T7/E05 L3@4095: take (4108,3,4095); FILT 4095<4096 PASS. (trace_T7_E05.txt)
- T9/E05 L3@4096: H3 TAKE (x8=0xff000000) -> H3MOV -> FILT 4096>=4096 REJECT -> NOMATCH; 0 takes total. => strict <. (trace_T9_E05.txt)
- T8/E05 rep3-L4: takes (48,40,40) (140,40,44) (233,40,45) (326,40,46) => rep=[46,45,44,40]; probe (368,4,40 NEW, code positive). REP0/1/2 skip; H3 x8=0 TAKE; FILT 40<65536 (len4 limit live). => rep3 never as rep (emitted NEW). (trace_T8_E05.txt)
- T10/E05 L5: take (80,5,60) via H2 (x12 low40=0; H1 skip; no H3); FILT limit=1048576=maxD[5]. => H2 path live. (trace_T10_E05.txt)
- T11/E05 L6: take (80,6,60) via H2; FILT limit=2147483648=maxD[6]. (trace_T11_E05.txt)
- Filter curve live: len3->4096, len4->65536, len5->1048576, len6->2^31. All four limits observed in w9.
- NO-gain proof: shortest-possible takes all fire (fresh L3 T2/T7, rep L2 T6, rep1 L4 T4); reject sites are ONLY gate-fail + filter-hs; final cbnz never falls through with len>0 (all traces: every H-hit pos ends TAKE or NOMATCH; NOMATCH ⟺ all-fail/filter-reject).
- Skip-ahead (discovery, first T7 attempt): NOMATCH pos += 1+(litrun>>8); skipped literal-pos NOT hash-inserted (fill loop tracks w19); 4KB all-literal input visited 868/4118 pos, probe skipped. Harness MUST pin probes at visited pos / keep litrun<256. Evidence: trace_T7_E05.txt replaced by pinned rerun; visit analysis in session (last10 [...,4108], maxgap 16).
- Tail: visits end at n-9 (T1: last 151 = 160-9). Loop guard pos+9<=len live.

## 6. Triage (which site gates what)
- fresh-vs-rep decided by ORDER: reps first (2B/4B/4B), then H1/H2/H3 (7/5/3B). A 3B match at rep1/2 dist FAILS rep (needs 4B) and is (re)found by H3 as NEW (T3 live). A 2B match at rep1/2 dist is invisible to rep gates and has no hash: skipped (T1 analog; rep1/2 2B never observed taken in any trace: all rep1/2 takes len>=4).
- rep0 2B vs fresh 3B overlap: rep0 checked first; 2B-at-rep0-dist takes as rep even though no fresh gate could (T6).
- length class of a fresh take = argmax verify width passed (H1>H2>H3 priority by order, then extension; filter by final len).
- +1/+2 lazy probes are DEferral-only (2B/7B/3B, L9 +1 full-search+filter); they never REJECT (all join same take).

## 7. Unresolved
- U1: short-H1 (len 7-8) take path filter-skip observed only at len40 (x13=0); len7/8 same branch (b.eq->ext, direct b->lazy) static-only. Risk: nil (single branch).
- U2: lazy deferral tie-consts (+4/+8 penalties, 4x weighting, cost formula) NOT re-derived here (S5.8 territory); min-len verdict independent of them (deferral never rejects).
- U3: backward-ext cap (litrun-bounded? static shows min(sel,litrun)-ish clamp at 0x…1d04/0x…2b10) not probed; affects take POS/LEN, not min gates.
- U4: E00 path trivially literal-only (cbz->0x…15f4/0x…db8); not traced (no gates to fire). Risk: nil.
- U5: host ipsw --extract output corrupt on this cache (0 syms, __text past EOF; sha 1eb30353…5fc57 kept as evidence of failure); all host facts via cache-direct ipsw disass/dump + live lldb instead. No finding depends on the broken file.

## 8. Artifacts (all under tmp/minlensrc/)
TARGETS.md, STATIC.md, CHECKPOINT0.md, gate_bytes.txt (57 words), data-syms.txt, run_addrs.txt,
dis_msh_encode_buffer.txt (sim, 1983 lines), dis_host_msh_encode.txt (2010), dis_pal_encode.txt (1981), dis_flush_append.txt,
minlen_probe.c + minlen_probe (own harness), gen_lldb.py, parse_trace.py,
run_T{1,2,3,4,6,7,8,9,10,11}_E05.lldb + run_T2_E01.lldb + run_T2_E09.lldb + verify.lldb + slidecheck.lldb,
trace_T{1,2,3,4,6,7,8,9,10,11}_E05.txt + trace_T2_E01.txt + trace_T2_E09.txt,
libcompression-ios270-sim.dylib (own extract), libcompression-ios265-sim.dylib (own copy), host/libcompression.dylib (BROKEN extract, see U5).
Wall: LZMESH docs via explicit windows only (KICKOFF full; 03 full; 02 L1-1001; 10 L133-298 once); CONSISTENCY heads only; no other reads; no commits.

# writer-E6f90 — MINLENE clauses (staged, then appended to FINDINGS.md)
FIRST_CR=929 LAST_CR=934 (predicted; tail-observed max CR-928)
Wall: KICKOFF-full + 03-full + 02-L1-1001 + 10-L133-298-once + MINLENSRC.md + FINDINGS-tail60-only. No search/grep LZMESH docs. No commits.

### Minlen-gates evidence (MINLENE)
Source: tmp/minlensrc/MINLENSRC.md (E05/E09 L5/L9 loops, E01 L1, E00 L0; sim27 + host + pal26.5). Scope: min-length gates. Terse.

#### CR-929 — fresh gates: L3/d<4K, L4/d<64K, L5/d<1M, L6+/d<2^31; L2 impossible
- Fresh min L3. L2 impossible: no 2B hash; maxD[2]=0.
- L3 needs dist<4096; L4 dist<65536; L5 dist<1048576; L6+ unconstrained (dist<2^31).
- maxDistance[7]=[0,0,0,4096,65536,1048576,2147483648]; filter=dist<maxD[min(len,6)] STRICT (b.hs rejects).
- Filter ONLY H2/H3 takes; H1 len>=7 skips (maxD[6] passes all).
- Widths H1 7B / H2 5B / H3 3B; order H1->H2->H3 first-pass wins; ext-start lens 7/5/3.
- Live: T2/E05 L3 take (80,3,60 NEW); T7 L3@4095 take; T9 L3@4096 H3-hit then FILT reject->NOMATCH (strict <); T10 L5 via H2 limit=1048576; T11 L6 via H2 limit=2^31; T1/E05 fresh-L2 151 pos 0 takes.

#### CR-930 — rep gates: rep0 L2, rep1/2 L4, rep3 never
- rep0 min L2 any dist (no filter on rep path). rep1/rep2 min L4 any dist. rep3 NEVER as rep.
- Order rep0(2B tst)->rep1(4B cmp)->rep2(4B cmp)->hash; first hit short-circuits rest; rep-take immediate (no lazy/filter/backext).
- Take codes rep0=0, rep1=-1, rep2=-2, fresh=dist>0. sel3 unreachable: never emit.
- No-sel3 proof: no check in loop; 0xcc/0xd0 refs only rep1/2 slots; sp+0xd4 never read in finder; MTF supports sel3 but unreachable.
- Live: T6 rep0-L2 take (190,2,0); T4 rep1-L4 take (180,4,-1) short-circuit (no H/FILT); T3 rep1-dist L3 goes NEW (code 0x28); T8 rep3-dist L4 emitted NEW via H3+FILT.

#### CR-931 — no-gain-gate: lazy defers only, final take always
- NO gain gate: no length-vs-cost rejection anywhere.
- Lazy fresh-only: backward-ext -> len>39 take -> cost/defer -> final take. Defer targets +1rep0(2B), +1hash, +2rep0(3B). Defer never rejects; all join same take.
- Final cbnz always takes (len>0 guaranteed; w8>=3 always).
- Reject sites ONLY gate-fail + filter-hs. Every H-hit pos ends TAKE or NOMATCH; NOMATCH iff all-fail/filter-reject.
- Live: shortest takes all fire (fresh L3 T2/T7, rep L2 T6, rep1 L4 T4); no cmp#2/#3/#4 gates (cmp#4 hits = level-dispatch + 0x4000 caps only).

#### CR-932 — E01/E00 contrast
- L1 (E01): fresh min L6, rep0-only min L2, no rep1/2/3, no lazy, no filter.
- L1: rep0 2B-ldrh; fresh 6B-tst (mask 0xffffffffffff); take immediate.
- L0 (E00): no match finding at all. Lit-only. (cbz path; untraced, no gates to fire.)
- Levels dispatch w5: 0->literal, 1->L1, 5->L5, 9->L9.
- Live: T2/E01 0 takes (REP0 skip, H6 skip); T2/E09 1 take (80,3,60 NEW) via L9 H3+FILT => E09=E05.

#### CR-933 — addrs + lldb confirms
- Sim27 (_msh_encode_buffer @0x25d2a0edc): L5 loop @0x25d2a1610; REP0 TST @0x25d2a1628; REP1 CMP @0x25d2a163c; REP2 CMP @0x25d2a16e0; H1 TST @0x25d2a1844; H2 TST @0x25d2a1850; H3 TST @0x25d2a185c; FILT CMP @0x25d2a1b60 b.hs; TAKE cbnz @0x25d2a1d28; L1 loop @0x..1210; L9 loop @0x..2394. maxD @0x25d3003a4 fileoff 398244.
- Host cache vaddrs (run +0x4bbc000): L5 REP0 0x191752de8 / REP1 0x191752dfc / REP2 0x191752ea0 / H1 0x191752ff8 / H2 0x191753004 / H3 0x191753010 / FILT 0x191753330 / TAKE 0x191752ef4 / NOMATCH 0x191753504; L1 REP0 0x191754550 H6 0x191754658 TAKE 0x1917545a0; L9 FILT 0x1917540c4. Bytes verified LIVE via lldb mem read. maxD @0x1917acc24 (run 0x196368c24) same.
- Pal26.5 structure-only: same tst pattern. maxD @0x7b4c0 fileoff 505024 same. Stable 3 builds.
- lldb: own harness minlen_probe.c + addr-bps; slide 0x4bbc000 stable 2/2; filter curve live len3->4096 len4->65536 len5->1048576 len6->2^31 (all in w9); loop guard pos+9<=len live (visits end n-9); skip-ahead NOMATCH pos+=1+(litrun>>8), skipped pos NOT hash-inserted.

#### CR-934 — port-harness MUSTs
- MUST fresh-verify widths H1 7B / H2 5B / H3 3B, order H1->H2->H3 first-pass wins.
- MUST ext-start lens 7/5/3; rep ext-starts 2/4/4.
- MUST maxD[7]=[0,0,0,4096,65536,1048576,2147483648]; filter dist<maxD[min(len,6)] STRICT; ONLY H2/H3 takes.
- MUST rep order rep0->rep1->rep2->hash; first-hit short-circuit; rep-take immediate.
- MUST lazy fresh-only, defer targets +1rep0/+1hash/+2rep0; final take always; NO gain gate; NO filter on reps.
- MUST loop guard pos+9<=len; skip-ahead 1+(litrun>>8), skipped pos NOT inserted; probes at VISITED pos litrun<256.
- MUST take codes rep0=0 rep1=-1 rep2=-2 fresh=dist>0; never emit sel3.
- MUST L1 rep0 2B + fresh 6B immediate; dispatch w5 0/1/5/9.
- MUST oracle per-cell Apple-bytes compare; add L3@4095-TAKE / L3@4096-REJECT / rep0-L2 / rep1-L4 / rep3-NEW cells.

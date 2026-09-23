# PALPARITY — Pal (26.5) vs Msh (27.0) behavioral delta

Probes: `pal_probe.c` (corpus+selectors), `pal_err.c` (errors+reserved+wide sweep),
`walk.py` (framing parse). Raw numeric selectors only; `COMPRESSION_LZMESH` never referenced.

## Legs [MEASURED]

- 27.0 leg: macOS 27.0 host, build 26A428, `./pal_host` (host libcompression).
- 26.5 leg: iOS 26.5 sim runtime 23F77, dedicated device `palparity-265`
  `034C4C27-D475-475D-B1DC-B9CD0BE003DE` (created+booted this task, left booted),
  `pal_sim` via `simctl spawn`. Booted 27.0 device untouched. No Simulator.app.
- 26.5 binary [SYMBOL]: standalone dylib, 961088 B,
  sha256 `5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e`,
  `nm -a | wc -l` = 621, control `_compression_decode_buffer` = 1,
  `Pal|pal_` hits = 11 (7 funcs + `rep_distance`, `rep_distance4`,
  `rep_distance8`, `maxDistance`), `Msh|msh_` hits = 0.
  No dyld cache in 26.5 RuntimeRoot → spawn linked this exact file.
- 27.0 sim dylib: absent as standalone (dyld_sim_shared_cache only); not extracted —
  out of scope for this behavioral task.

## Acceptance verdict [MEASURED]

- 26.5 ACCEPTS raw 0xE05. No sweep fallback needed. Pal-accessible-black-box.
- Selector set identical: 0xE00/0xE01/0xE05/0xE09 accepted, 0xE02–0xE04/0xE06–0xE08/
  0xE0A–0xE0F rejected (enc=0, both scratch=0). 16/16 match.

## Delta table [MEASURED]

| # | Category | 27.0 host | 26.5 sim | Verdict |
|---|---|---|---|---|
| 1 | 0xE00–0xE0F accept set | E00,E01,E05,E09 | same | IDENTICAL 16/16 |
| 2 | enc_scratch E00/E01/E05/E09 | 323468/1372044/1388428/8728460 | same | IDENTICAL |
| 3 | dec_scratch all E-family | 65536 | 65536 | IDENTICAL |
| 4 | corpus encodes 0xE05 (23) | full hex | full hex | IDENTICAL 23/23 |
| 5 | LEVEL sweep c08 (16 sels) | E00=37716 E01=107 E05=E09=116 | same | IDENTICAL |
| 6 | block walk exact | 23/23, END-on-last | 23/23 | IDENTICAL |
| 7 | framing tags/u32/u16 | same bytes | same bytes | IDENTICAL |
| 8 | footers (flags+4 counts) | 16 comp blocks | same | IDENTICAL |
| 9 | multi-block (c21: 3blk mixed; c22: 19blk) | exact | exact | IDENTICAL |
| 10 | TRUNC 8 cuts | 0 ×8 | 0 ×8 | IDENTICAL |
| 11 | BADTAG 5 tags | 0 ×5 | 0 ×5 | IDENTICAL |
| 12 | SHORTCAP 6 caps | cap/cap/cap/cap/full/full, prefix ok | same | IDENTICAL |
| 13 | FOREIGN 8 dirs | 0 ×8 | 0 ×8 | IDENTICAL |
| 14 | CORRUPT 3 offs | 0 / 65536+54B prefix / 0 | same | IDENTICAL |
| 15 | FORGED u32 6 vals | 0,1,0,0,0,0 | same | IDENTICAL |
| 16 | RESFLAG hi bits (RAW/REPEAT blk) | ignored 5/5 (1024 ok) | same | IDENTICAL |
| 17 | RESMODE 3–7 × 4 slots | rejected 20/20 | same | IDENTICAL |
| 18 | RESBIT31 | rejected | rejected | IDENTICAL |
| 19 | RES2 (HUFFMAN blk: hi bits/mode5/tok0) | ignore/reject×4/reject | same | IDENTICAL |
| 20 | DECSEL E00/E01/E05/E09 decode E05 bytes | 65536 ok ×4; 0x100/0x0 → 0 | same | IDENTICAL |
| 21 | cross-decode 4 payloads | got+fnv | got+fnv equal | IDENTICAL 4/4 |
| 22 | determinism rerun | byte-identical | byte-identical | IDENTICAL |
| 23 | wide sweep other fams | — | — | 2 diffs, both out-of-codec (below) |
| D1 | zlib-fam dec_scratch (0x201–0x205,0x501) | 131072 | 131216 | DIFFER (+144, not target codec) |
| D2 | 0xD00/0xD01/0xD05/0xD09 | accepted (es=10907568 ds=35424 enc1k=148) | all-zero rejected | DIFFER (LZRAVEN absent 26.5) |

Pal/Msh codec delta: ZERO. Every in-codec behavior measured identical.

## Byte-identity table, 0xE05 [MEASURED]

in/enc/fnv64 identical both legs; ok=1 self-roundtrip both legs.

| corpus | in | enc | fnv16 | blocks |
|---|---:|---:|---|---|
| c00_empty | 0 | 1 | af64724c8602eb6e | END only |
| c01_oneA | 1 | 7 | 9bd200e1c951fd76 | 1 raw |
| c02_twoAB | 2 | 8 | 40b8ad1eba48fe97 | 1 raw |
| c03_run21 | 21 | 27 | bf58c6475a397e9e | 1 raw |
| c04_run22 | 22 | 23 | 325064fb929df477 | 1 comp |
| c05_run1k | 1024 | 27 | 6e49b9afca7f97fb | 1 comp |
| c06_run64k | 65536 | 27 | 687a321d61ae05f6 | 1 comp |
| c07_text_short | 68 | 74 | (fullhex) | 1 raw |
| c08_text_64k | 65536 | 116 | 171b1a758f602a2b | 1 comp f=0x0002 |
| c09_rand1k | 1024 | 1030 | (fullhex) | 1 raw |
| c10_rand64k | 65536 | 65542 | (fullhex) | 1 raw |
| c11_perAB_1k | 1024 | 29 | (fullhex) | 1 comp |
| c12_per4_4k | 4096 | 32 | (fullhex) | 1 comp |
| c13_zeros4k | 4096 | 27 | (fullhex) | 1 comp |
| c14_dupdist | 12288 | 8252 | (fullhex) | 1 comp f=0x0208 |
| c15_text_256k | 262144 | 116 | (fullhex) | 1 comp f=0x0002 |
| c16_rand4alpha16k | 16384 | 5264 | (fullhex) | 1 comp f=0x0412 |
| c17_per64_8k | 8192 | 160 | 0137f681d1d10025 | 1 comp |
| c18_run16M | 16777216 | 27 | de1bd876ae65ca09 | 1 comp |
| c19_text_1M | 1048576 | 116 | (fullhex) | 1 comp |
| c20_rand256k | 262144 | 262150 | (fullhex) | 1 raw |
| c21_mixed192k | 196608 | 65681 | (fullhex) | 3: comp+raw+comp |
| c22_matchfar1M | 1114112 | 1048704 | (fullhex) | 19: 18 raw + 1 comp |

IDENTICAL=23/23. Full-file diff host-vs-sim: 2920706 B each, zero content diff
outside PROBE/DONE tags (first capture also had one zlib CONTROL line; same class as D1).

Footer flag coverage across corpus: 0x0000 0x0002 0x0009 0x0049 0x0090 0x0200
0x0208 0x0412 — RAW/REPEAT/HUFFMAN mixes incl. triple-HUFFMAN (c16). All equal.

c18 = 27 B for 16 MiB run — matches 02 S3.13 27-byte shape class [MEASURED here;
consistency note, not a derivation claim].

## Reserved-bits behavior [MEASURED] (new, both builds agree)

- flags[15:12] = IGNORED: OR 0x1000/0x2000/0x4000/0x8000/0xF000 → full decode ok,
  on RAW/REPEAT block and (0x1000/0xF000) on HUFFMAN block.
- mode 3–7 in any slot → reject (0). 20/20 + 4/4 HUFFMAN.
- decoded_size bit31 → reject, raw and compressed blocks.
- token_count=0 → reject.

## Decode-selector behavior [MEASURED] (both agree)

- E05 payload decodes under E00/E01/E05/E09 (selector ignored inside family).
- Under 0x100/0x000 → 0. Matches "decode takes no selector" within E-family.

## Side observations (not Pal/Msh deltas)

1. S4.7.a zlib-false-accept NOT reproduced on c08 payload: zlib decodes E05 bytes
   → 0 on BOTH legs [MEASURED]. False-accept is payload-dependent, not universal.
2. LZ4 0x402 encode → 0 on both legs (needs flags or unsupported raw) [MEASURED].
3. lzma 0x501 behaves as zlib-family (same scratch incl. D1 delta) [MEASURED].

## Inference [INFERRED, strong]

Chain: (a) 26.5 exposes 11 Pal symbols, 0 Msh [SYMBOL]; (b) raw 0xE05 on 26.5
produces byte-identical streams to 27.0 0xE05 across 23 corpora incl. edge
thresholds (21/22), multi-block, 16 MiB run, and all error/reserved behaviors
[MEASURED]; (c) scratch sizes + selector set + level ratios identical [MEASURED].
→ Pal (26.5) and Msh/LZMESH (27.0) are the same codec, rename-only, no
bitstream change. Strength: strong; falsifier would be any input with differing
bytes — none found in ~2.9 MB of compared output + 100+ behavioral probes.

## Unresolved

1. Sim-27.0 leg not measured (booted 27.0 device untouchable per task; only ONE
   26.5 device permitted). Host-27.0 stands in for 27.0. Follow-up: spawn same
   `pal_sim`/`err_sim` on a 27.0 device, expect IDENTICAL.
2. 27.0 Msh-side symbol/table inventory not done here (27.0 sim ships cache-only;
   needs extraction tooling). Other track agent owns it.
3. `rep_distance*`/`maxDistance` byte comparison Pal-vs-Msh not done (static;
   out of behavioral scope).
4. Corpus has no >64 KiB single incompressible run forcing multi-raw-block-only
   stream beyond c22's 18 raw + c20's single 256 KiB raw; raw-split rule
   (16385/32768/62448 steps seen in c22) not systematically swept on either leg.
5. S4.7.a false-accept payload shape unidentified (which payload triggers it).
6. D1 root cause (+144 zlib dec_scratch) not investigated — out of scope.

## Evidence files (this dir)

- `pal_probe.c`, `pal_host`, `pal_sim` — corpus probe source + builds
- `pal_err.c`, `err_host`, `err_sim` — error/reserved probe source + builds
- `host27_full.txt` (2920706 B), `sim265_full.txt` (2920706 B) — full outputs
- `err_host.txt`, `err_sim.txt` — error-probe outputs
- `walk.py`, `walk_host.txt`, `walk_sim.txt` — framing parse + results

Device left booted for track-end agent: palparity-265
034C4C27-D475-475D-B1DC-B9CD0BE003DE (iOS 26.5).

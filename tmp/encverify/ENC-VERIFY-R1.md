# ENC-VERIFY-R1 — M38 enc-untouched verify + golden roundtrip + lane note

Role: compverify enc-check. Wall: sibling ONLY (portrepo M38 + M38-LOG +
IOS-PINSET-R1 + lane implenc). No commits. FORBIDDEN untouched
(LZMESH/, evidence, other lanes/rounds — none accessed).

## (1) SOURCE: M38 enc vs M36-freeze — IDENTICAL (untouched VERIFIED)

M38 portrepo enc (`tmp/portrepo/src/lzmesh_enc.c`):
- 5735 lines / 206343 B
- sha256 `c605ad416aee0503a3c08c3c2ecc1713111d7dc5fcb63986965aab5dc278eeaf`
- md5 `4a99a054003aae1103ddc8288214961c`

M36-freeze baseline (IOS-PINSET-R1 §E + brief): 5735 lines / 206343 B /
sha `c605ad41…` / md5 `4a99a054…` — ALL 4 MARKERS MATCH.

Corroboration:
- `lzmesh_enc.c` mtime 12:10:36, predates M38 dec merge (dec.c 15:02:14);
  M38-LOG records dec-only edit (H4 +49/-0 + pre-existing comment).
- `lzmesh_dec.c` still at M38 freeze: 1928 lines / 70901 B /
  sha `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`.
- `port_cli` binary 15:23:44 built after merge from current sources
  (.o 15:23:42–44); `port_cli.c` sha `c1d663cb…`, header `c5f46459…`.
- `ios_golden_cli` (golden minter) 15:02:52; enc source identical so
  golden provenance unaffected by build time.

Verdict (1): ENC-UNTOUCHED HOLDS — diff empty, sizes/sha/md5 exact.

## (2) GOLDENS: 18/18 enc-match + 18/18 roundtrip on M38 CLI — GREEN

Tool: `tmp/portrepo/port_cli` (M38 build, 15:23:44). Vectors:
`tmp/testlane/vec-iosr1/enc/` (6 raw × 3 sels). Script:
`tmp/encverify/r1_goldens.sh`, outs `tmp/encverify/r1out/`.
- enc: `port_cli enc <e01|e05|e09> < raw` → cmp staged golden:
  18/18 byte-exact, rc=0, stderr silent.
- dec: `port_cli dec <sel> < golden` → cmp raw: 18/18 roundtrip-exact,
  rc=0, stderr silent.
- Staged golden shas (e05) re-verified vs IOS-PINSET-R1 table E:
  flip `e6eeb6dd…`, u19 `3f83cac2…`, n44 `aa2a3c8c…`,
  run100 `6f123198…`, zero64 `eb6f4405…`, abc100 `1a650631…` — 6/6 match.

Verdict (2): M38 CLI reproduces all 18 port-enc goldens + decodes them
roundtrip-exact. No enc drift M36→M38 (expected: identical source).

## (3) SEL-SPOT: e00/e01/e05/e09 M38 vs golden-CLI — 24/24 IDENT

M36 side = `tmp/testlane/ios_golden_cli` (golden minter, enc-identical
source); M38 side = `tmp/portrepo/port_cli`. 6 raws × 4 sels, outs
`tmp/encverify/r1out/sel-*`:
- M38-vs-minter enc bytes: 24/24 IDENT, rc equal (0), stderr silent both.
- e00 (unstaged sel) M38 shas16: flip `8fa979e3b2d0260e`,
  u19 `95c8d4fe584550f9`, n44 `b857d7ca231c1c8f`,
  run100 `b6c7cd8dfd6a8321`, zero64 `b36e4c6d2eeb4cb7`,
  abc100 `cf2bdf57d9099a26`.
- e00-vs-e05 (M38): 6/6 DIF (e00 distinct shape; e01/e05/e09 remain
  sel-identical per §2 goldens).
- e00 self-roundtrip (`dec e00`): 6/6 exact vs raw.

Verdict (3): zero M38-vs-M36 enc-byte delta on all probed sels.

## (4) LANE-NOTE: port-enc vs lane-pack6f on 3 goldens — 3/3 DIF (record only)

Scope fact (GAPLOG-pack6f FLUSH4 + gap 4): lane pack6f emission =
solver + lit-header seam ONLY; full payload/block emission rides
parse (not yet built). No lane full-block bytes exist to compare
against port-enc goldens. Probe below exercises the header seam only.

Method (own tools, lane sources read-only; lane tree unwritten):
- Built `tmp/implenc/lzmesh_enc.c` + `run_pack6f_c.c` → own
  `tmp/encverify/lane_pack6f_c` (zero warnings): SELFTEST 0, H6
  cost=279, U44 cost=2684, META exact, HDR ok=1, LANE0 74b
  `020005007e000000c203` — matches pack6f record (re-green live).
- Own `tmp/encverify/lane_probe.c`: byte-freqs of golden raw →
  `lzmesh_pack1_lengths` + `lzmesh_pack1_header` → concatenated
  lane bytes, cmp vs e05 golden. (Their emit script NOT run: it
  reads out-of-wall Q11 — forbidden here. C runner alone: in-wall.)

| input | lane hdr bytes | golden bytes | cmp |
| flip (31B raw) | 16 (`d904…0000`) | 31 (`011f…`) | DIF |
| u19 (24B raw) | 16 (`0900…0000`) | 25 (`0118…`) | DIF |
| n44 (44B raw) | 16 (`d904…0000`) | 32 (`012c…`) | DIF |

Note: flip/n44 lane frags identical (same raw alphabet shape).
Port goldens are full blocks (tag/len/parse/payload); lane frags
are header-lane fragments — different objects, DIF expected.
NO VERDICT on lane (as briefed).

## Gaps
- No byte-diff M38-vs-M36 enc source file: no M36 enc file in-wall;
  equality established via 4 freeze markers (lines/bytes/sha/md5)
  + 18 golden reproductions + 24 sel-spot IDENTs. Markers exact.
- M38-LOG's enc-untouched claim is implicit (dec-only merge record);
  verified via mtime (enc 12:10 predates merge 15:02) + markers.
- Lane cmp is seam-vs-block by construction (lane gap 4); a true
  enc-bytes lane-vs-port check awaits lane payload emission.
- u32-fire caveat on ENC inputs carries from IOS-PINSET-R1 (trigger
  doc out-of-wall); pins stay enc-byte goldens, not u32-shape proofs.
- Forbidden areas untouched throughout: LZMESH/, evidence, other
  lanes/rounds/pins, Q11/Q13, queryprobe. No commits.

## VERDICT (ENC-VERIFY-R1)
ENC-UNTOUCHED-VERIFY: PASS. Source markers 4/4 exact, goldens
18/18 enc + 18/18 roundtrip, sel-spot 24/24 IDENT, lane-note 3/3
DIF recorded without verdict.

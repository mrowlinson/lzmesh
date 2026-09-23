# DOCFACTS — Apple-doc capture verification (OPEN-006 ground)

Fetch window: 2026-09-16T16:47Z–16:51Z. Method: curl, no-follow first, same-host hops
followed manually, off-host (github) never followed. UA Mozilla/5.0, timeout 20s.
Hosts: developer.apple.com + opensource.apple.com only. Raw bodies + headers kept in
bodies/ + headers/ beside this file. Sibling byte counts below = exact raw-body match.

## A. NOTES.md re-fetch (17 URLs + same-host follow-ups)

| id | URL | date | status | size | verdict |
|----|-----|------|--------|------|---------|
| n01 | /documentation/compression | 16:47Z | 200 | 18250B | match sibling 18250B; JS shell, title-only |
| n02 | /documentation/compression/compression_algorithm | 16:47Z | 200 | 18585B | match 18585B; JS shell |
| n03 | .../compression_algorithm/compression_lzfse | 16:47Z | 301 | 279B | sibling "200 (normalizes…)": confirmed via follow; Loc → /compression_lzfse |
| n03f | /documentation/compression/compression_lzfse | 16:48Z | 200 | 18577B | match 18577B; title Q2 byte-match |
| n04 | /documentation/compression/compression_lzmesh | 16:47Z | 200 | 18687B | match 18687B; title Q1 byte-match; page EXISTS, body JS-gated |
| n05 | .../compression_lzmesh.json | 16:47Z | 404 | 15658B | match 404; 404-class-A (title "Apple Developer Documentation") |
| n06 | /library/archive/.../Performance/.../Compression/index.html | 16:47Z | 301* | 282B | *initial 301; 3 same-host hops → n06f3 404/15658B. Sibling "404" = FINAL status, confirmed |
| n07 | /library/content/.../Compression/index.html | 16:48Z | 301* | 282B | *same Loc as n06 → same chain → 404 final. Confirmed, no separate fetch |
| n08 | /library/archive/.../man3/compression_encode_buffer.3.html | 16:48Z | 404 | 83391B | match 404 (old-site 404 template, title "Page Not Found - Apple Developer") |
| n09 | /videos/play/wwdc2015/711/ | 16:48Z | 302* | 0B | *2 same-host hops → n09f2 200/136272B. match sibling 136272B; 0 grep hits compress/lzfse/lzmesh/711/low energy/entropy |
| n10 | opensource / | 16:48Z | 200 | 10848B | 0 hits lzfse/lzmesh/compress. match "no mention" |
| n11 | opensource /releases/ | 16:48Z | 200 | 8017B | "Loading Releases.." byte-match (Q3); releases sentence Q6 verbatim |
| n12 | opensource /projects/ | 16:48Z | 200 | 39576B | 0 hits lzfse/lzmesh/compress. match NOTES; 39576B = HOUSESTYLE figure |
| n13 | opensource /sitemap | 16:48Z | 302* | 333B | *→ /sitemap/ → n13f 200/11058B. 0 hits compress; DRIFT D1 on Apple-project count |
| n14 | opensource /source/LZFSE/ | 16:48Z | 404 | 6176B | match 404; 404-class-B shell (title "Apple Open Source") |
| n15 | opensource /source/xnu/ | 16:48Z | 404 | 6176B | match 404; control holds: /source/ dead site-wide |
| n16 | opensource /tarballs/LZFSE/ | 16:48Z | 302 | 257B | Loc → github apple-oss-distributions/LZFSE/tags. match NOTES; CONTRADICTS HOUSESTYLE 404/9B (D2) |
| n17 | opensource /tarballs/libcompression/ | 16:48Z | 302 | 257B | Loc → github .../libcompression/tags. match NOTES |

## B. HOUSESTYLE .md re-fetch (10 URLs)

| id | URL suffix (/documentation/...) | date | status | size | verdict |
|----|----------------------------------|------|--------|------|---------|
| u1 | compression.md | 16:49Z | 200 | 6744B | match 6744B; framework overview (Q12) |
| u2 | compression/compression_lzfse.md | 16:49Z | 200 | 3280B | match 3280B; Q7 byte-match |
| u3 | compression/compression_algorithm.md | 16:49Z | 200 | 5013B | match 5013B; Q11 byte-match |
| u4 | compression/COMPRESSION_LZMESH.md | 16:49Z | 200 | 2851B | match 2851B; Q8 byte-match; PRIMARY for KICKOFF:69-74 claims |
| u5 | compression/COMPRESSION_LZMA.md | 16:49Z | 200 | 3127B | match 3127B; Q9 byte-match |
| u6 | compression/compression_encode_buffer(_:_:_:_:_:_:).md | 16:49Z | 200 | 2403B | match 2403B; Q10 byte-match |
| u7 | compression/compression_decode_scratch_buffer_size(_:).md | 16:49Z | 200 | 1481B | match 1481B; scratch-query (Q13) |
| u8 | compression/data_compression_algorithm.md | 16:49Z | 404 | 15658B | match 404-class-A; bad guess confirmed |
| u8b | compression/compression_encode_buffer.md | 16:49Z | 404 | 15658B | match 404-class-A; paren-less guess dead |
| u8c | compression/compression_decode_scratch_buffer_size.md | 16:49Z | 404 | 15658B | match 404-class-A; paren-less guess dead |

## C. HOUSESTYLE §0 re-fetch (10 probes, sibling-tried class)

| id | URL (opensource) | date | status | size | verdict |
|----|------------------|------|--------|------|---------|
| s1 | /api/releases | 16:50Z | 404 | 6176B | match 404 shell |
| s2 | /data/releases.json | 16:50Z | 404 | 6176B | match |
| s3 | /releases/macos | 16:50Z | 404 | 6176B | match |
| s4 | http://.../tarballs/LZFSE/ | 16:50Z | 302 | 257B | Loc → https same path (http→https upgrade). 2nd hop = n16 302 github, NOT 404 (D2c) |
| s5 | /source/libcompression/ | 16:51Z | 404 | 6176B | match |
| s6 | /source/lzfse/ | 16:51Z | 404 | 6176B | match |
| s7 | /source/LibCompression/ | 16:51Z | 404 | 6176B | match |
| s8a | /tarballs/LZFSE/LZFSE-202.1.2.tar.gz | 16:51Z | 302 | 257B | Loc → github .../LZFSE/archive/refs/tags/LZFSE-202.1.2.tar.gz. CONTRADICTS "41× 404 9B" (D2b) |
| s8b | /tarballs/LZFSE/LZFSE-1.tar.gz | 16:51Z | 302 | 257B | Loc → github .../archive/refs/tags/LZFSE-1.tar.gz. same contradiction |
| s8c | /source/LZFSE/LZFSE-202.1.2/ | 16:51Z | 404 | 6176B | match 404 shell |

## D. 15 NEW opensource probes (neither sibling tried; cap reached, no more)

| id | URL (opensource) | date | status | size | verdict |
|----|------------------|------|--------|------|---------|
| p01 | /tarballs/ | 16:51Z | 302 | 257B | → github apple-oss-distributions/ (index also off-host) |
| p02 | /tarballs/LZFSE (no slash) | 16:51Z | 302 | 257B | → github .../LZFSE/tags (same as slashed) |
| p03 | /tarballs/lzfse/ (lowercase) | 16:51Z | 302 | 257B | → github .../lzfse/tags (case-preserving dumb rewrite) |
| p04 | /tarballs/LibCompression/ | 16:51Z | 302 | 257B | → github .../LibCompression/tags |
| p05 | /tarballs/xnu/ (control) | 16:51Z | 302 | 257B | → github .../xnu/tags — rule is prefix-wide, not LZFSE-specific |
| p06 | /source/LZFSE (no slash) | 16:51Z | 404 | 6176B | shell |
| p07 | /source/ (index) | 16:51Z | 404 | 6176B | shell, no listing |
| p08 | /releases/ios/ | 16:51Z | 404 | 6176B | shell |
| p09 | /sitemap.xml | 16:51Z | 404 | 6176B | only /sitemap/ HTML exists |
| p10 | /robots.txt | 16:51Z | 404 | 6176B | no robots file |
| p11 | /tarballs/LZFSE/index.html | 16:51Z | 302 | 257B | → github .../LZFSE/archive/refs/tags/index.html (file-shape rewrite) |
| p12 | /projects/lzfse/ | 16:51Z | 404 | 6176B | no project page |
| p13 | /releases/macos/ (slashed) | 16:51Z | 404 | 6176B | shell (same as unslashed s3) |
| p14 | /tarballs/LZFSE?C=M;O=D | 16:51Z | 302 | 257B | → github .../LZFSE?C=M;O=D/tags (query mangled into path: dumb prefix rule) |
| p15 | /data/sources.json | 16:51Z | 404 | 6176B | shell |

Rule inferred: /tarballs/<proj>/ → github/<proj>/tags; /tarballs/<proj>/<file> →
github/<proj>/archive/refs/tags/<file>. 8 redirect observations, zero exceptions.

## E. Verified quote table (13/13)

| # | fact | exact quote (byte-verbatim from fetched body/header) | URL | date | status |
|---|------|------|-----|------|--------|
| Q1 | LZMESH doc page exists | `COMPRESSION_LZMESH \| Apple Developer Documentation` (HTML title) | dev n04 | 16:47Z | 200 |
| Q2 | LZFSE doc page exists | `COMPRESSION_LZFSE \| Apple Developer Documentation` (HTML title) | dev n03f | 16:48Z | 200 |
| Q3 | releases list JS-gated | `Loading Releases..` | os n11 | 16:48Z | 200 |
| Q4a | LZFSE tarballs off-host | Loc: `https://github.com/apple-oss-distributions/LZFSE/tags` | os n16 | 16:48Z | 302 |
| Q4b | libcompression tarballs off-host | Loc: `https://github.com/apple-oss-distributions/libcompression/tags` | os n17 | 16:48Z | 302 |
| Q5 | 404-shell wording | rendered `The page you're looking for can't be found.` (raw bytes entity-encoded `&#39;`) | os s1 | 16:50Z | 404 |
| Q6 | source moved to GitHub | `You can download the open source code for our operating systems and developer tools from their respective GitHub pages. Select the release you’d like below.` | os n11 | 16:48Z | 200 |
| Q7 | LZFSE = LZ77+FSE, zlib-5 ratio, 2-3x, energy, buffer+stream | `It pairs an LZ77-style match finder with Finite State Entropy (FSE, a variant of tabled Asymmetric Numeral Systems) to encode literals and match metadata, which lets it match the compression ratio of COMPRESSION_ZLIB (zlib level 5) while running 2x to 3x faster for both encoding and decoding. LZFSE is also substantially more energy-efficient than COMPRESSION_ZLIB` + `LZFSE is supported by both the buffer API ... and the streaming API` (u2 Discussion; links stripped) | dev u2 | 16:49Z | 200 |
| Q8 | LZMESH: replace LZFSE+zlib; LZ77+Huffman+lazy; blocks; footer; reserved bits; buffer-only; 64KB | `It combines LZ77 with length-limited Huffman coding and a lazy match parser` + `An LZMESH-encoded buffer is a sequence of blocks terminated by an end-of-stream marker.` + `Raw block: ... / Compressed block: ... up to 4 GB ... / End-of-stream block: A single-byte marker` + `Each compressed block includes a footer that records block encoding parameters. Both headers and footers reserve flag bits for future format extensions.` + `LZMESH is available through the buffer API only` + `The decoder requires only 64 KB of scratch memory` (u4 Discussion) | dev u4 | 16:49Z | 200 |
| Q9 | LZMA level-6 encode / any-level decode | `The Compression library implements the LZMA encoder at level 6 only... The decoder accepts data compressed at any level` (u5 Discussion) | dev u5 | 16:49Z | 200 |
| Q10 | encode_buffer 6-arg + scratch + 0-on-error | sig `(dst_buffer, dst_size, src_buffer, src_size, scratch_buffer, algorithm)` + `If scratch_buffer is nil, the function creates and manages its own scratch space, but with a possible performance hit.` + `If the funtion can’t compress the entire input to fit into the provided destination buffer, or an error occurs, 0 is returned.` (sic "funtion", u6) | dev u6 | 16:49Z | 200 |
| Q11 | algorithm-selection hierarchy | `If speed and compression ratio are important, use COMPRESSION_LZMESH.` + LZRAVEN `an order of magnitude slower` + `COMPRESSION_LZBITMAP provides a compression-ratio that’s between COMPRESSION_LZ4 and COMPRESSION_LZMESH` (u3 Overview) | dev u3 | 16:49Z | 200 |
| Q12 | framework overview (buffer<8MB / stream) | `Buffer compression uses a single-step method... under 8 MB, or compressed files under 1 MB.` + Topics list incl. `compression_encode_buffer`, `compression_decode_buffer`, stream init/process/destroy (u1) | dev u1 | 16:49Z | 200 |
| Q13 | per-algorithm decode scratch query | `Returns the required decompression scratch buffer size for the selected algorithm.` (u7) | dev u7 | 16:49Z | 200 |

## F. Drift flags (3)

- D1 NOTES.md §2 probe 13: "15 Apple + 13 community projects". Observed (n13f link
  parse): Apple 14 (Swift, MLX, Container, Webkit, CoreAI, FoundationDB, Pkl,
  ResearchKit, CareKit, Password Manager Resources, ServiceTalk, Core ML Tools,
  SwiftNIO, Containerization), community 13 (match). Apple count off by one.
- D2 HOUSESTYLE §0 tarball claims, all contradicted (NOTES + this verify agree):
  (a) bare `/tarballs/LZFSE/` claimed `404 "Not Found" (9 B)` → observed 302 github
  (n16, 257B "Document Has Moved" shell); (b) `41× versioned tarballs → all 404, 9 B`
  → sampled canonical shape 302s to github archive URLs (s8a, s8b); (c) http variant
  2nd hop claimed `https 404` → observed https 302 github (s4+n16). No ≤12B body seen
  on any of 59 fetches; the 9-byte "Not Found" class appears absent from this host.
  Hypothesis (unprobed, at 15-probe cap): sibling may have used a non-canonical
  versioned shape (e.g. `/tarballs/LZFSE-<v>.tar.gz` without project subdir).
- D3 NON-drift note: n06/n07 initial 301 vs sibling "404". Sibling followed the chain
  (301→301→301→404/15658B, final `/documentation/compression/data_compression`);
  verdict "no static mirror" CONFIRMED at chain end. No action.

## G. LZFSE verdict: NO — exhausted on allowed hosts

Source obtained: N. 15/15 new probes + 27 verification fetches: every
opensource.apple.com /tarballs/* path 302-redirects to github.com
apple-oss-distributions (forbidden, never followed); every /source/*, /api/*,
/data/*, /releases/*, /projects/lzfse/, /robots.txt, /sitemap.xml returns the
6176B SPA shell 404; homepage/releases/projects/sitemap carry zero LZFSE strings.
No file paths, no block-layout/stream-split/scratch/table-build material
obtainable from developer.apple.com + opensource.apple.com. U2 (.md) prose is the
only on-host LZFSE substance (structure-level, no code).

## H. NOTES.md unresolved — disposition

- U1 (doc prose topics): RESOLVED — .md static rendering exists (u1–u7 all 200);
  NOTES probe 5 tried .json, missed .md. U4 is the primary for every KICKOFF:69-74
  clause (Q8). U3/U2/U5/U6/U7/U1 cover selectors/positioning/API-contracts.
- U2 (LZFSE paths + house-style): EXHAUSTED — see §G. Needs wall exception or local copy.
- U3 (static non-JS rendering): RESOLVED — append `.md` to any /documentation/... URL.

## I. Unresolved (this verify)

- V1: HOUSESTYLE H1 (SDK compression.h enum values / LZ4 frame doc / API contracts):
  local file, outside web-only charter + outside delegated read-allow; NOT re-verified.
- V2: non-canonical versioned-tarball shape (`/tarballs/LZFSE-<v>[.tar.gz]`, no subdir):
  unprobed (cap); prefix-rule evidence says it 302s too, but unconfirmed.
- V3: In-binary anchors (§1c/P-symbols) + §1d items: binary charter, untouched here.
- V4: n07 chain assumed identical to n06 (identical 301 Location); final 404 not
  re-fetched separately. Trivial; flag for completeness.

Counts: fetches 59 (17 NOTES + 7 same-host follows + 10 .md + 10 §0 + 15 new;
2 zero-byte 302 bodies). Byte counts match sibling figures everywhere both recorded
one (16 direct: n01,n02,n03f,n04,n09f2,n12,u1-u8,u8b,u8c). Quotes verified: 13/13.
404 classes: dev 15658B ("Apple Developer Documentation") + old-site 83391B;
os 6176B shell + 257B redirect shell.

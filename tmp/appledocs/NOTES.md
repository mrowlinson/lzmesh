# Apple published-documentation harvest — LZMESH / libcompression / LZFSE

Fetch date (all probes): 2026-09-16T15:27Z–15:30Z. Method: web_fetch only.
Hosts touched: developer.apple.com, opensource.apple.com. No other hosts. No code copied.
Tags: APPLE-DOC where quoted; everything else is negative/absence evidence from probe metadata.

## 1. developer.apple.com — COMPRESSION_LZMESH / compression.h / libcompression

9 probes. 0 quotable prose sentences. 2 page-title existence signals.

| # | URL | status | fetched | processed | verdict |
|---|-----|--------|---------|-----------|---------|
| 1 | https://developer.apple.com/documentation/compression | 200 | 18250 B | 43 chars, title only | JS shell, prose ungated-NOT-retrievable |
| 2 | https://developer.apple.com/documentation/compression/compression_algorithm | 200 | 18585 B | 54 chars, title only | JS shell |
| 3 | https://developer.apple.com/documentation/compression/compression_algorithm/compression_lzfse | 200 (normalizes to /documentation/compression/compression_lzfse) | 18577 B | 50 chars | APPLE-DOC title: "COMPRESSION_LZFSE \| Apple Developer Documentation" |
| 4 | https://developer.apple.com/documentation/compression/compression_lzmesh | 200 | 18687 B | 51 chars | APPLE-DOC title: "COMPRESSION_LZMESH \| Apple Developer Documentation" — page EXISTS, body JS-gated |
| 5 | https://developer.apple.com/documentation/compression/compression_lzmesh.json | 404 | — | — | no static JSON endpoint at this path |
| 6 | https://developer.apple.com/library/archive/documentation/Performance/Reference/Compression/index.html | 404 | — | — | no archive-library mirror |
| 7 | https://developer.apple.com/library/content/documentation/Performance/Reference/Compression/index.html | 404 | — | — | no /library/content/ mirror |
| 8 | https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/compression_encode_buffer.3.html | 404 | — | — | no static man-page mirror |
| 9 | https://developer.apple.com/videos/play/wwdc2015/711/ | 200 (normalizes to /videos/wwdc2015/ index) | 136272 B | 10455 chars | full text grepped: 0 matches for compress/lzfse/lzmesh/711/low energy/entropy — session list JS-loaded |

Exact quotes retrieved (titles only, APPLE-DOC):
- "COMPRESSION_LZMESH | Apple Developer Documentation" — https://developer.apple.com/documentation/compression/compression_lzmesh
- "COMPRESSION_LZFSE | Apple Developer Documentation" — https://developer.apple.com/documentation/compression/compression_lzfse

Requested topics, all UNRESOLVED via web_fetch (no quotable prose on any allowed page):
LZ77 + length-limited Huffman + lazy parser; block types; footer params; reserved flag bits;
64KB scratch; buffer-API-only; replacement-for-zlib positioning; selectors/levels.
Pointer (not evidence): KICKOFF-CLEANROOM.md:69-74 asserts these doc claims; primary Apple URL
unrecoverable through this channel. Modern /documentation/* bodies are JS-rendered; web_fetch
receives the app shell only (43–54 chars). No static mirror found (probes 5–8 all 404).

## 2. R3.40 — Apple open-source LZFSE on opensource.apple.com

7 probes. LZFSE file paths listable on-host: NONE. House-style notes: NONE (no code on-host to inspect).

| # | URL | status | verdict |
|---|-----|--------|---------|
| 10 | https://opensource.apple.com/ | 200, 2186 chars | homepage only; no LZFSE/compression mention |
| 11 | https://opensource.apple.com/releases/ | 200, 1007 chars, body "Loading Releases.." | JS shell; release list unretrievable |
| 12 | https://opensource.apple.com/projects/ | 200, 10018 chars full text | grepped full text: 0 matches for lzfse/lzmesh/compress |
| 13 | https://opensource.apple.com/sitemap | 200, 2251 chars | 15 Apple + 13 community projects; zero LZFSE/libcompression/compression entries |
| 14 | https://opensource.apple.com/source/LZFSE/ | 404 | legacy /source/ dead |
| 15 | https://opensource.apple.com/source/xnu/ | 404 | control: /source/ dead site-wide, not LZFSE-specific |
| 16 | https://opensource.apple.com/tarballs/LZFSE/ | redirect → https://github.com/apple-oss-distributions/LZFSE/tags | NOT followed (forbidden host); location recorded only |
| 17 | https://opensource.apple.com/tarballs/libcompression/ | redirect → https://github.com/apple-oss-distributions/libcompression/tags | NOT followed (forbidden host); location recorded only |

R3.40 outcome: LZFSE open-source project has migrated off opensource.apple.com to a forbidden
host; no file paths, no block-layout/stream-split/scratch/table-build house-style material
obtainable from allowed hosts. Nothing copied (nothing copyable).

## 3. Unresolved (all)

- U1: every item-1 prose topic (see list above) — no quotable sentence from allowed hosts.
- U2: LZFSE file-path listing + house-style structures — project off-host behind forbidden redirect.
- U3: whether a static (non-JS) Apple rendering of /documentation/compression/* exists at an
  unguessed path — 5 static-path guesses tried (probes 5–8 + .json), all 404.
- Handoff note (not actioned, web-only brief): SDK header doc comments / shipped-binary strings
  are the likely primary source of the KICKOFF:69-74 doc claims; belongs to a binary/header-scope
  sibling, not this web harvest.

#!/bin/bash
# docverify fetch round 4: 15 NEW opensource probes (paths neither sibling tried)
OUT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/docverify
UA="Mozilla/5.0"
fetch() {
  id="$1"; url="$2"
  d=$(date -u +%Y-%m-%dT%H:%MZ)
  code=$(curl -s -m 20 -A "$UA" -D "$OUT/headers/$id.hdr" -o "$OUT/bodies/$id.body" -w "%{http_code}" "$url")
  size=$(wc -c < "$OUT/bodies/$id.body" | tr -d ' ')
  loc=$(grep -i '^location:' "$OUT/headers/$id.hdr" | tr -d '\r' | head -1)
  echo "$id | $d | $code | ${size}B | $url | $loc"
}
fetch p01 'https://opensource.apple.com/tarballs/'
fetch p02 'https://opensource.apple.com/tarballs/LZFSE'
fetch p03 'https://opensource.apple.com/tarballs/lzfse/'
fetch p04 'https://opensource.apple.com/tarballs/LibCompression/'
fetch p05 'https://opensource.apple.com/tarballs/xnu/'
fetch p06 'https://opensource.apple.com/source/LZFSE'
fetch p07 'https://opensource.apple.com/source/'
fetch p08 'https://opensource.apple.com/releases/ios/'
fetch p09 'https://opensource.apple.com/sitemap.xml'
fetch p10 'https://opensource.apple.com/robots.txt'
fetch p11 'https://opensource.apple.com/tarballs/LZFSE/index.html'
fetch p12 'https://opensource.apple.com/projects/lzfse/'
fetch p13 'https://opensource.apple.com/releases/macos/'
fetch p14 'https://opensource.apple.com/tarballs/LZFSE?C=M;O=D'
fetch p15 'https://opensource.apple.com/data/sources.json'

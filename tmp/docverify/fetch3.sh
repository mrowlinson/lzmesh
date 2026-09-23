#!/bin/bash
# docverify fetch round 3: HOUSESTYLE section 0 re-verification (sibling-tried paths)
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
fetch s1 'https://opensource.apple.com/api/releases'
fetch s2 'https://opensource.apple.com/data/releases.json'
fetch s3 'https://opensource.apple.com/releases/macos'
fetch s4 'http://opensource.apple.com/tarballs/LZFSE/'
fetch s5 'https://opensource.apple.com/source/libcompression/'
fetch s6 'https://opensource.apple.com/source/lzfse/'
fetch s7 'https://opensource.apple.com/source/LibCompression/'
fetch s8a 'https://opensource.apple.com/tarballs/LZFSE/LZFSE-202.1.2.tar.gz'
fetch s8b 'https://opensource.apple.com/tarballs/LZFSE/LZFSE-1.tar.gz'
fetch s8c 'https://opensource.apple.com/source/LZFSE/LZFSE-202.1.2/'

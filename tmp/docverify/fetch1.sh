#!/bin/bash
# docverify fetch round 1: NOTES.md URLs #1-17, no-follow (record Location)
OUT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/docverify
mkdir -p "$OUT/bodies" "$OUT/headers"
UA="Mozilla/5.0"
i=0
fetch() {
  id="$1"; url="$2"
  i=$((i+1))
  d=$(date -u +%Y-%m-%dT%H:%MZ)
  code=$(curl -s -m 20 -A "$UA" -D "$OUT/headers/$id.hdr" -o "$OUT/bodies/$id.body" -w "%{http_code}" "$url")
  size=$(wc -c < "$OUT/bodies/$id.body" | tr -d ' ')
  loc=$(grep -i '^location:' "$OUT/headers/$id.hdr" | tr -d '\r' | head -1)
  echo "$id | $d | $code | ${size}B | $url | $loc"
}
fetch n01 'https://developer.apple.com/documentation/compression'
fetch n02 'https://developer.apple.com/documentation/compression/compression_algorithm'
fetch n03 'https://developer.apple.com/documentation/compression/compression_algorithm/compression_lzfse'
fetch n04 'https://developer.apple.com/documentation/compression/compression_lzmesh'
fetch n05 'https://developer.apple.com/documentation/compression/compression_lzmesh.json'
fetch n06 'https://developer.apple.com/library/archive/documentation/Performance/Reference/Compression/index.html'
fetch n07 'https://developer.apple.com/library/content/documentation/Performance/Reference/Compression/index.html'
fetch n08 'https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/compression_encode_buffer.3.html'
fetch n09 'https://developer.apple.com/videos/play/wwdc2015/711/'
fetch n10 'https://opensource.apple.com/'
fetch n11 'https://opensource.apple.com/releases/'
fetch n12 'https://opensource.apple.com/projects/'
fetch n13 'https://opensource.apple.com/sitemap'
fetch n14 'https://opensource.apple.com/source/LZFSE/'
fetch n15 'https://opensource.apple.com/source/xnu/'
fetch n16 'https://opensource.apple.com/tarballs/LZFSE/'
fetch n17 'https://opensource.apple.com/tarballs/libcompression/'

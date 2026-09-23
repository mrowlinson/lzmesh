#!/bin/bash
# docverify fetch round 2: HOUSESTYLE .md endpoints, no-follow
OUT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/docverify
UA="Mozilla/5.0"
fetch() {
  id="$1"; url="$2"
  d=$(date -u +%Y-%m-%dT%H:%MZ)
  code=$(curl -s -g -m 20 -A "$UA" -D "$OUT/headers/$id.hdr" -o "$OUT/bodies/$id.body" -w "%{http_code}" "$url")
  size=$(wc -c < "$OUT/bodies/$id.body" | tr -d ' ')
  loc=$(grep -i '^location:' "$OUT/headers/$id.hdr" | tr -d '\r' | head -1)
  echo "$id | $d | $code | ${size}B | $url | $loc"
}
fetch u1 'https://developer.apple.com/documentation/compression.md'
fetch u2 'https://developer.apple.com/documentation/compression/compression_lzfse.md'
fetch u3 'https://developer.apple.com/documentation/compression/compression_algorithm.md'
fetch u4 'https://developer.apple.com/documentation/compression/COMPRESSION_LZMESH.md'
fetch u5 'https://developer.apple.com/documentation/compression/COMPRESSION_LZMA.md'
fetch u6 'https://developer.apple.com/documentation/compression/compression_encode_buffer(_:_:_:_:_:_:).md'
fetch u7 'https://developer.apple.com/documentation/compression/compression_decode_scratch_buffer_size(_:).md'
fetch u8 'https://developer.apple.com/documentation/compression/data_compression_algorithm.md'
fetch u8b 'https://developer.apple.com/documentation/compression/compression_encode_buffer.md'
fetch u8c 'https://developer.apple.com/documentation/compression/compression_decode_scratch_buffer_size.md'

# CKPT-02 — h1 linkcheck GREEN

Host: Darwin 27.0.0 arm64 (h1.log).
/usr/lib/libcompression.dylib: absent on disk. nm/otool on path: dead (ENOENT, transcripts kept).
dlopen(same path): OK via shared cache, handle 0x3642cd048.
dlsym: encode_buffer 0x1963549d8, decode_buffer 0x1963095a4,
 enc_scratch_size 0x1963547b4, dec_scratch_size 0x1963093d0.
enc_scratch(E05)=1388428, dec_scratch(E05)=65536. Matches 03 appendix. Signature hypothesis holds.
64xA -> 23B tag 01, round-trip match=1.
Next: lldb image census (substitute for nm).

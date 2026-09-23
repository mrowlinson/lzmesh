# CKPT-03 — export census CLOSED

Method: lldb symtab of loaded /usr/lib/libcompression.dylib (nm/otool dead, ENOENT).
740 rows: 54 true exports (flags 0x000f0000, X-marked, 0 Undefined) + named locals + imports.
54 = compression_* 14 (4 buffer + 10 stream) + cosl_* 10 + cosmix_* 10
 + touchpad* 5 + yzip_* 13 + zero_coder_* 2.
No compression_stream_finish/end. No msh_stream_*/rav_stream_init (0 hits, verify next).
Msh set: 11 rows, all local (4 msh_* Code + 3 Msh* Code + 4 Data tables).
rep_distance sizes: 16/16/72B; maxDistance 28B. 4th rep_distance = RavCopyMatchUndo sibling.
Pal/pal_: 0. mesh/MESH/LZMESH symbols: 0 (log-path noise only).
rav_*: 6 (buffer+scratch+cost_lut+identify). lzbitmap: 22 locals. cosmix/cosl present.
Per-codec stream trios (init/process/end/identify/state) exist for lz4/lzfse/lzma/lzvn/zlib/brotli
only. LZMESH/LZRAVEN/LZBITMAP: buffer + identify-hook, no stream trio.
dlsym cross-check next (h2): 54 must resolve, locals must not.

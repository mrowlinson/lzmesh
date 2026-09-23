// s1_dlsym.c — export census, own dlopen. no compression.h.
#include <stdio.h>
#include <dlfcn.h>
int main(void) {
  const char *paths[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", NULL};
  void *h = 0; const char *used = 0;
  for (int i = 0; paths[i]; i++) {
    h = dlopen(paths[i], RTLD_NOW);
    if (h) { used = paths[i]; break; }
    fprintf(stderr, "dlopen %s fail: %s\n", paths[i], dlerror());
  }
  if (!h) { printf("FATAL no-handle\n"); return 2; }
  printf("handle %s %p\n", used, h);
  const char *c14[] = {
    "compression_encode_buffer", "compression_decode_buffer",
    "compression_encode_scratch_buffer_size", "compression_decode_scratch_buffer_size",
    "compression_stream_init", "compression_stream_process", "compression_stream_destroy",
    "compression_stream_reinit", "compression_stream_init_with_state_buffer",
    "compression_stream_get_state_size", "compression_stream_get_encode_state_size",
    "compression_stream_get_decode_state_size", "compression_stream_identify_algorithm",
    "compression_stream_is_state_valid", NULL};
  int ok14 = 0;
  for (int i = 0; c14[i]; i++) {
    void *p = dlsym(h, c14[i]);
    printf("export %s %p\n", c14[i], p);
    if (p) ok14++;
  }
  printf("c14_resolve %d/14\n", ok14);
  const char *neg[] = {
    "msh_decode_buffer", "msh_encode_buffer", "msh_decode_scratch_size", "msh_encode_scratch_size",
    "MshDecoderFetchStream", "MshEncoderAppendStream", "MshEncoderFlush",
    "msh_stream_init", "msh_stream_process", "MshStreamInit",
    "pal_decode_buffer", "pal_encode_buffer", "PalDecoderFetchStream",
    "mesh_decode_buffer", "lzmesh_decode_buffer", NULL};
  int nulls = 0, total = 0;
  for (int i = 0; neg[i]; i++) {
    void *p = dlsym(h, neg[i]); total++;
    printf("neg %s %p\n", neg[i], p);
    if (!p) nulls++;
  }
  printf("neg_null %d/%d\n", nulls, total);
  const char *spot[] = {"cosl_codec_decode", "cosmix_codec_decode", "touchpadCodecCreate",
    "yzip_codec_create", "zero_coder_decode", NULL};
  for (int i = 0; spot[i]; i++) {
    void *p = dlsym(h, spot[i]);
    printf("spot %s %p\n", spot[i], p);
  }
  // no-finish check
  const char *fin[] = {"compression_stream_finish", "compression_stream_end",
    "compression_stream_flush", NULL};
  for (int i = 0; fin[i]; i++) {
    void *p = dlsym(h, fin[i]);
    printf("nofinish %s %p\n", fin[i], p);
  }
  return (ok14 == 14 && nulls == total) ? 0 : 1;
}

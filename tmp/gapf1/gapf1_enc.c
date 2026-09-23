/* gapf1 enc/dec harness. build: xcrun clang -g -O0 -o gapf1_enc gapf1_enc.c -lcompression
 * usage: gapf1_enc <selector-hex> <infile> <encfile> <decfile>
 * prints: in_len enc_len dec_len mok enc_scratch dec_scratch
 * own code, Apple libcompression black-box only.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *xmalloc(size_t n) { void *p = malloc(n ? n : 1); if (!p) { fprintf(stderr, "oom\n"); exit(2); } return p; }
static size_t readfile(const char *path, uint8_t **out) {
  FILE *f = fopen(path, "rb"); if (!f) { perror(path); exit(2); }
  fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
  uint8_t *b = xmalloc((size_t)n);
  if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(2); }
  fclose(f); *out = b; return (size_t)n;
}
static void writefile(const char *path, uint8_t *b, size_t n) {
  FILE *f = fopen(path, "wb"); if (!f) { perror(path); exit(2); }
  if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(2); }
  fclose(f);
}
int main(int argc, char **argv) {
  if (argc != 5) { fprintf(stderr, "usage: %s <selhex> <in> <enc> <dec>\n", argv[0]); return 2; }
  unsigned sel = 0; if (sscanf(argv[1], "%x", &sel) != 1) return 2;
  compression_algorithm algo = (compression_algorithm)sel;
  uint8_t *in = NULL; size_t in_n = readfile(argv[2], &in);
  size_t enc_cap = in_n + 1024 + 64; if (enc_cap < 1024) enc_cap = 1024;
  size_t dec_cap = in_n + 64;
  uint8_t *enc = xmalloc(enc_cap), *dec = xmalloc(dec_cap ? dec_cap : 1);
  memset(enc, 0xA5, enc_cap); if (dec_cap) memset(dec, 0x5A, dec_cap);
  size_t e = compression_encode_buffer(enc, enc_cap, in, in_n, NULL, algo);
  size_t d = 0; int mok = 0;
  if (e > 0 && e <= enc_cap) {
    d = compression_decode_buffer(dec, dec_cap, enc, e, NULL, algo);
    mok = (d == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0)) ? 1 : 0;
  }
  writefile(argv[3], enc, e <= enc_cap ? e : 0);
  writefile(argv[4], dec, d <= dec_cap ? d : 0);
  printf("in=%zu enc=%zu dec=%zu mok=%d enc_scratch=%zu dec_scratch=%zu\n",
         in_n, e, d, mok,
         compression_encode_scratch_buffer_size(algo),
         compression_decode_scratch_buffer_size(algo));
  free(in); free(enc); free(dec);
  return 0;
}

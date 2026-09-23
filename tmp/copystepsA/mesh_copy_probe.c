/* mesh_copy_probe.c — cleanroom copysteps-A black-box harness.
 * dlopen Apple libcompression, call compression_decode_buffer with 0xE05.
 * No Apple headers included; signature declared manually.
 * Build: clang -O2 -o mesh_copy_probe mesh_copy_probe.c -ldl
 * Usage: ./mesh_copy_probe <enc.bin> <decoded_size> <out.bin> [dylib_path]
 * stdout: RET=<n> EXP=<m> DL=<dylib>
 * exit 0 on decode attempted (even ret=0); exit 2 on harness failure.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*decode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <enc.bin> <decoded_size> <out.bin> [dylib]\n", argv[0]);
        return 2;
    }
    const char *enc_path = argv[1];
    long exp_l = atol(argv[2]);
    const char *out_path = argv[3];
    const char *dylib = (argc >= 5) ? argv[4] : "/usr/lib/libcompression.dylib";
    const char *env_dl = getenv("TARGET_DYLIB");
    if (env_dl && env_dl[0] && argc < 5) dylib = env_dl;
    if (exp_l <= 0 || exp_l > 2000000000L) {
        fprintf(stderr, "bad decoded_size %ld\n", exp_l);
        return 2;
    }
    size_t exp_size = (size_t)exp_l;

    FILE *f = fopen(enc_path, "rb");
    if (!f) { perror("fopen enc"); return 2; }
    fseek(f, 0, SEEK_END);
    long enc_len = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (enc_len <= 0 || enc_len > 8000000L) {
        fprintf(stderr, "bad enc_len %ld\n", enc_len);
        fclose(f);
        return 2;
    }
    uint8_t *enc = (uint8_t *)malloc((size_t)enc_len);
    if (!enc) { fclose(f); return 2; }
    if (fread(enc, 1, (size_t)enc_len, f) != (size_t)enc_len) {
        perror("fread enc");
        fclose(f);
        free(enc);
        return 2;
    }
    fclose(f);

    uint8_t *dst = (uint8_t *)malloc(exp_size);
    if (!dst) { free(enc); return 2; }
    memset(dst, 0xCC, exp_size); /* sentinel: catches bulk-copy reads of unwritten tail */

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) {
        fprintf(stderr, "dlopen %s failed: %s\n", dylib, dlerror());
        free(enc);
        free(dst);
        return 2;
    }
    dlerror();
    decode_fn dec = (decode_fn)dlsym(h, "compression_decode_buffer");
    const char *e = dlerror();
    if (!dec || e) {
        fprintf(stderr, "dlsym compression_decode_buffer failed: %s\n", e ? e : "?");
        dlclose(h);
        free(enc);
        free(dst);
        return 2;
    }
    size_t ret = dec(dst, exp_size, enc, (size_t)enc_len, NULL, 0xE05);

    FILE *o = fopen(out_path, "wb");
    if (!o) { perror("fopen out"); dlclose(h); free(enc); free(dst); return 2; }
    /* write full dst buffer (sentinel-filled tail reveals short writes) */
    size_t wret = fwrite(dst, 1, exp_size, o);
    (void)wret;
    fclose(o);

    printf("RET=%zu EXP=%zu DL=%s ENC=%ld\n", ret, exp_size, dylib, enc_len);
    fflush(stdout);
    dlclose(h);
    free(enc);
    free(dst);
    return 0;
}

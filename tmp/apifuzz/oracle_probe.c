/* oracle_probe.c — check Apple LZMESH oracle availability via dlopen.
 * Uses only Apple PUBLIC compression buffer API names (mirrored in
 * portrepo/include/lzmesh.h comment). No private symbols. */
#include <dlfcn.h>
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <compression.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, compression_algorithm);
typedef size_t (*ssz_fn)(compression_algorithm);

int main(void) {
#ifdef COMPRESSION_LZMESH
    printf("COMPRESSION_LZMESH defined: 0x%x (%u)\n",
           (unsigned)COMPRESSION_LZMESH, (unsigned)COMPRESSION_LZMESH);
#else
    printf("COMPRESSION_LZMESH NOT defined\n");
    return 2;
#endif
    const char *paths[] = {"/usr/lib/libcompression.dylib",
                           "libcompression.dylib", NULL};
    void *h = NULL;
    for (int i = 0; paths[i] && !h; i++) {
        h = dlopen(paths[i], RTLD_NOW);
        printf("dlopen(%s) = %p %s\n", paths[i], h,
               h ? "OK" : dlerror());
    }
    if (!h) return 3;
    enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn EE = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ssz_fn DD = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    printf("encode=%p decode=%p enc_sz=%p dec_sz=%p\n",
           (void *)E, (void *)D, (void *)EE, (void *)DD);
    if (!E || !D || !EE || !DD) return 4;
    printf("apple enc_scratch(lzmesh)=%zu\n", EE(COMPRESSION_LZMESH));
    printf("apple dec_scratch(lzmesh)=%zu\n", DD(COMPRESSION_LZMESH));
    /* round-trip smoke: encode empty + decode it back */
    static uint8_t dst[1024], back[1024], enc_s[1 << 20], dec_s[1 << 20];
    static uint8_t hello[32] = "hello lzmesh oracle smoke 12345";
    size_t n = E(dst, sizeof dst, hello, 32, enc_s, COMPRESSION_LZMESH);
    printf("apple enc(32B)=%zu first=%02x\n", n, n ? dst[0] : 0);
    size_t m = n ? D(back, sizeof back, dst, n, dec_s, COMPRESSION_LZMESH)
                 : 0;
    printf("apple dec=%zu\n", m);
    size_t e0 = E(dst, sizeof dst, hello, 0, enc_s, COMPRESSION_LZMESH);
    printf("apple enc(len0)=%zu bytes:", e0);
    for (size_t i = 0; i < e0 && i < 8; i++) printf(" %02x", dst[i]);
    printf("\n");
    return 0;
}

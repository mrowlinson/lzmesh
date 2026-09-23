// probe_oracle.c — Apple oracle surface probe (our file, perfbench lane).
// Prints COMPRESSION_LZMESH constant (if public) + default roundtrip sanity.
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
#ifdef COMPRESSION_LZMESH
    printf("COMPRESSION_LZMESH=0x%x (%d)\n", COMPRESSION_LZMESH, COMPRESSION_LZMESH);
#else
    printf("COMPRESSION_LZMESH undefined\n");
#endif
    void *h = dlopen("libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    printf("dlopen=%p err=%s\n", h, h ? "none" : dlerror());
    if (!h) return 2;
    size_t (*enc)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm) =
        dlsym(h, "compression_encode_buffer");
    size_t (*dec)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm) =
        dlsym(h, "compression_decode_buffer");
    size_t (*esz)(compression_algorithm) = dlsym(h, "compression_encode_scratch_buffer_size");
    size_t (*dsz)(compression_algorithm) = dlsym(h, "compression_decode_scratch_buffer_size");
    printf("syms enc=%p dec=%p esz=%p dsz=%p\n", (void *)enc, (void *)dec, (void *)esz, (void *)dsz);
#ifdef COMPRESSION_LZMESH
    if (enc && dec) {
        const char *msg = "hello lzmesh oracle hello lzmesh oracle hello lzmesh oracle ........";
        size_t slen = strlen(msg);
        size_t es = esz ? esz(COMPRESSION_LZMESH) : 0;
        size_t ds = dsz ? dsz(COMPRESSION_LZMESH) : 0;
        printf("scratch enc=%zu dec=%zu\n", es, ds);
        uint8_t *dst = malloc(slen + 256), *back = malloc(slen + 256);
        void *se = es ? malloc(es) : NULL, *sd = ds ? malloc(ds) : NULL;
        size_t n = enc(dst, slen + 256, (const uint8_t *)msg, slen, se, COMPRESSION_LZMESH);
        printf("default-encode %zu -> %zu first-bytes:", slen, n);
        for (size_t i = 0; i < n && i < 12; i++) printf(" %02x", dst[i]);
        printf("\n");
        size_t m = n ? dec(back, slen + 256, dst, n, sd, COMPRESSION_LZMESH) : 0;
        printf("decode -> %zu roundtrip=%s\n", m,
               (m == slen && memcmp(back, msg, slen) == 0) ? "OK" : "MISMATCH");
        // NULL-scratch equivalence
        size_t n2 = enc(dst, slen + 256, (const uint8_t *)msg, slen, NULL, COMPRESSION_LZMESH);
        printf("null-scratch-encode=%zu same=%s\n", n2, n2 == n ? "yes" : "NO");
    }
#endif
    return 0;
}

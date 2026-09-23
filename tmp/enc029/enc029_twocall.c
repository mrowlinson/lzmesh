// enc029_twocall.c — two-call pattern: small dst then adequate dst, same process/src.
// Usage: enc029_twocall <algo_hex> <input_path|@empty> <small_dst> <adequate_dst>
// Reports ret1, ret2, hash2 vs one-shot expectation (caller compares).
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
static unsigned long long fnv(const uint8_t* p, size_t n) {
    unsigned long long h = 1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}
int main(int argc, char** argv) {
    if (argc != 5) { fprintf(stderr, "usage: %s <algo> <in|@empty> <small> <adequate>\n", argv[0]); return 2; }
    unsigned algo = (unsigned)strtoul(argv[1], NULL, 0);
    const char* inpath = argv[2];
    size_t small = (size_t)strtoull(argv[3], NULL, 0);
    size_t adeq = (size_t)strtoull(argv[4], NULL, 0);
    const char* env = getenv("TARGET_DYLIB");
    void* h = dlopen(env && env[0] ? env : "/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    if (!enc) return 2;
    uint8_t* src = NULL; size_t slen = 0;
    if (strcmp(inpath, "@empty") == 0) { src = (uint8_t*)""; slen = 0; }
    else {
        FILE* f = fopen(inpath, "rb"); if (!f) return 2;
        fseek(f, 0, SEEK_END); long L = ftell(f); fseek(f, 0, SEEK_SET);
        slen = L > 0 ? (size_t)L : 0; src = malloc(slen ? slen : 1);
        if (slen) fread(src, 1, slen, f); fclose(f);
    }
    uint8_t* d1 = malloc(small ? small : 1); memset(d1, 0xA5, small ? small : 1);
    uint8_t* d2 = malloc(adeq ? adeq : 1); memset(d2, 0xA5, adeq ? adeq : 1);
    size_t r1 = enc(d1, small, slen ? src : (uint8_t*)"", slen, NULL, (compression_algorithm)algo);
    size_t t1 = 0; for (size_t i = 0; i < small; i++) if (d1[i] != 0xA5) t1++;
    unsigned long long h1 = r1 && r1 <= small ? fnv(d1, r1) : (t1 ? fnv(d1, small) : 0);
    size_t r2 = enc(d2, adeq, slen ? src : (uint8_t*)"", slen, NULL, (compression_algorithm)algo);
    size_t t2 = 0; for (size_t i = 0; i < adeq; i++) if (d2[i] != 0xA5) t2++;
    unsigned long long h2 = r2 && r2 <= adeq ? fnv(d2, r2) : 0;
    printf("r1=%zu t1=%zu h1=%016llx r2=%zu t2=%zu h2=%016llx slen=%zu small=%zu adeq=%zu algo=0x%x\n",
        r1, t1, h1, r2, t2, h2, slen, small, adeq, algo);
    // dump d2 for byte-compare
    char path[256]; snprintf(path, sizeof path, "twocall_0x%x_%zu.dump", algo, slen);
    if (r2 && r2 <= adeq) { FILE* f = fopen(path, "wb"); if (f) { fwrite(d2, 1, r2, f); fclose(f); printf("dump=%s\n", path); } }
    return 0;
}

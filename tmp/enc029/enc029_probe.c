// enc029_probe.c — black-box dst-fit cliff probe for COMPRESSION_LZMESH.
// Builds locally in tmp/enc029/. Uses dlopen on Apple libcompression only.
// No LZMESH source, no third-party code consulted.
//
// CLI:
//   enc029_probe <algo_hex> <input_path> <dst_size> [--null-dst] [--canary] [--decode-check]
//   --dst-huge N : allocate N bytes (for huge test)
//   --try-dlopen-only : just report dlopen candidates
//
// Output (single line, machine-parseable):
//   ret=<n> dst_size=<n> wrote_hash=<xxh?> first16=<hex> canary_intact=<0/1> decode=<d|skip|fail>
//
// Exit 0 always unless harness error (exit 2).
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*scratch_fn)(compression_algorithm);

static const char* candidates[] = {
    "/usr/lib/libcompression.dylib",
    "libcompression.dylib",
    "/System/Library/Frameworks/Compression.framework/Compression",
    NULL
};

static void hex16(const uint8_t* p, size_t n, char* out) {
    size_t m = n < 16 ? n : 16;
    for (size_t i = 0; i < m; i++) sprintf(out + 2*i, "%02x", p[i]);
    out[2*m] = 0;
}

// FNV-1a 64 for content hash (harness-local, not codec logic)
static unsigned long long fnv(const uint8_t* p, size_t n) {
    unsigned long long h = 1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char** argv) {
    if (argc >= 2 && strcmp(argv[1], "--try-dlopen-only") == 0) {
        for (int i = 0; candidates[i]; i++) {
            void* h = dlopen(candidates[i], RTLD_NOW);
            printf("candidate[%d] %s -> %s\n", i, candidates[i], h ? "OK" : dlerror());
            if (h) {
                void* s = dlsym(h, "compression_encode_buffer");
                printf("  compression_encode_buffer: %s\n", s ? "found" : "missing");
                dlclose(h);
            }
        }
        // also try RTLD_DEFAULT (linked)
        void* s = dlsym(RTLD_DEFAULT, "compression_encode_buffer");
        printf("RTLD_DEFAULT compression_encode_buffer: %s\n", s ? "found" : "missing");
        return 0;
    }
    if (argc < 4) {
        fprintf(stderr, "usage: %s <algo_hex> <input_path|@empty> <dst_size> [--null-dst] [--decode-check]\n", argv[0]);
        return 2;
    }
    unsigned algo = (unsigned)strtoul(argv[1], NULL, 0);
    const char* inpath = argv[2];
    size_t dst_size = (size_t)strtoull(argv[3], NULL, 0);
    int null_dst = 0, decode_check = 0;
    const char* dump_path = NULL;
    unsigned canary = 0xA5;
    for (int i = 4; i < argc; i++) {
        if (strcmp(argv[i], "--null-dst") == 0) null_dst = 1;
        else if (strcmp(argv[i], "--decode-check") == 0) decode_check = 1;
        else if (strncmp(argv[i], "--dump=", 7) == 0) dump_path = argv[i] + 7;
        else if (strncmp(argv[i], "--canary=", 9) == 0) canary = (unsigned)strtoul(argv[i] + 9, NULL, 0) & 0xFF;
    }

    // dlopen
    void* handle = NULL;
    const char* used = NULL;
    // allow env override
    const char* env = getenv("TARGET_DYLIB");
    if (env && env[0]) {
        handle = dlopen(env, RTLD_NOW);
        if (handle) used = env;
        else { fprintf(stderr, "dlopen TARGET_DYLIB=%s failed: %s\n", env, dlerror()); return 2; }
    } else {
        for (int i = 0; candidates[i] && !handle; i++) {
            handle = dlopen(candidates[i], RTLD_NOW);
            if (handle) used = candidates[i];
        }
        if (!handle) { fprintf(stderr, "all dlopen candidates failed: %s\n", dlerror()); return 2; }
    }
    enc_fn enc = (enc_fn)dlsym(handle, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(handle, "compression_decode_buffer");
    scratch_fn enc_sz = (scratch_fn)dlsym(handle, "compression_encode_scratch_buffer_size");
    scratch_fn dec_sz = (scratch_fn)dlsym(handle, "compression_decode_scratch_buffer_size");
    if (!enc) { fprintf(stderr, "dlsym encode failed\n"); return 2; }

    // load input
    uint8_t* src = NULL; size_t src_len = 0;
    if (strcmp(inpath, "@empty") == 0) {
        src_len = 0; src = (uint8_t*)""; // non-null, len 0
    } else {
        FILE* f = fopen(inpath, "rb");
        if (!f) { perror("fopen input"); return 2; }
        fseek(f, 0, SEEK_END); long L = ftell(f); fseek(f, 0, SEEK_SET);
        if (L < 0) L = 0; src_len = (size_t)L;
        src = (uint8_t*)malloc(src_len ? src_len : 1);
        if (src_len && fread(src, 1, src_len, f) != src_len) { perror("fread"); return 2; }
        fclose(f);
    }

    uint8_t* dst = NULL;
    size_t alloc = dst_size;
    const size_t GUARD = 64;
    if (!null_dst) {
        alloc = dst_size + GUARD;
        dst = (uint8_t*)malloc(alloc ? alloc : 1);
        if (!dst) { perror("malloc dst"); return 2; }
        memset(dst, (int)canary, alloc);
    }

    size_t ret = enc(null_dst ? NULL : dst, dst_size, src_len ? src : (const uint8_t*)"", src_len, NULL, (compression_algorithm)algo);

    // canary check: bytes [ret, dst_size) should be untouched? Actually Apple may write partial?
    // We check guard zone beyond dst_size untouched.
    int guard_intact = 1;
    if (!null_dst) {
        for (size_t i = 0; i < GUARD; i++) if (dst[dst_size + i] != (uint8_t)canary) { guard_intact = 0; break; }
    }
    char h16[33] = {0};
    unsigned long long hh = 0;
    size_t touched = 0;
    if (!null_dst) {
        for (size_t i = 0; i < dst_size; i++) if (dst[i] != (uint8_t)canary) touched++;
        if (ret > 0 && ret <= dst_size) { hex16(dst, ret, h16); hh = fnv(dst, ret); }
        else if (ret > dst_size) { hex16(dst, dst_size, h16); hh = fnv(dst, dst_size); }
        else if (touched > 0) { hex16(dst, dst_size, h16); hh = fnv(dst, dst_size); }
    }
    if (dump_path && !null_dst && ret > 0 && ret <= dst_size) {
        FILE* df = fopen(dump_path, "wb");
        if (df) { fwrite(dst, 1, ret, df); fclose(df); }
    }
    const char* rawdump = NULL;
    for (int i = 4; i < argc; i++) if (strncmp(argv[i], "--rawdump=", 10) == 0) rawdump = argv[i] + 10;
    if (rawdump && !null_dst) {
        FILE* df = fopen(rawdump, "wb");
        if (df) { if (dst_size) fwrite(dst, 1, dst_size, df); fclose(df); }
    }

    // decode check: decode what we got (if ret>0 and ret<=dst_size) back, compare to src
    char decbuf[64]; snprintf(decbuf, sizeof decbuf, "skip");
    size_t dret = 0;
    if (decode_check && !null_dst && ret > 0 && ret <= dst_size && dec) {
        uint8_t* out = (uint8_t*)malloc(src_len ? src_len : 1);
        memset(out, 0x5A, src_len ? src_len : 1);
        dret = dec(out, src_len, dst, ret, NULL, (compression_algorithm)algo);
        if (dret == src_len && (src_len == 0 || memcmp(out, src, src_len) == 0)) snprintf(decbuf, sizeof decbuf, "ok:%zu", dret);
        else snprintf(decbuf, sizeof decbuf, "MISMATCH:dret=%zu", dret);
        free(out);
    }

    size_t es = enc_sz ? enc_sz((compression_algorithm)algo) : 0;
    size_t ds = dec_sz ? dec_sz((compression_algorithm)algo) : 0;
    printf("ret=%zu dst_size=%zu src_len=%zu algo=0x%x dylib=%s hash=%016llx first16=%s touched=%zu guard=%d decode=%s enc_scratch=%zu dec_scratch=%zu\n",
        ret, dst_size, src_len, algo, used, hh, h16, touched, guard_intact, decbuf, es, ds);
    fflush(stdout);
    return 0;
}

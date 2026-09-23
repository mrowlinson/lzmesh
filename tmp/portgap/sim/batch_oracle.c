/* batch_oracle — persistent framed CLI over libcompression (gap4 sim scans).
 *
 * One-shot sim processes cost 0.3-2.45s launch each (DYLD_ROOT_PATH);
 * fine-grained scans need thousands of ops. This driver loads the codec
 * once and serves framed ops on stdin/stdout until EOF. Pure API
 * plumbing (dlopen+dlsym+buffer calls), no codec logic — same contract
 * shapes as oracle_probe.c (exit 0 + bytes / clean refusal).
 *
 * Request:  u8 op (0=enc,1=dec) + u32be algo + u32be in_len + in_bytes
 *           + u32be dec_size (dec only)
 * Response: u8 status (0=ok,1=refused) + u32be out_len + out_bytes
 * EOF on stdin -> exit 0. Any framing/alloc error -> exit 2.
 *
 * Build (example): xcrun --sdk iphonesimulator clang
 *   -target arm64-apple-ios14.0-simulator -O2 -o batch_oracle_sim
 *   batch_oracle.c
 * Run: DYLD_ROOT_PATH=<sim RuntimeRoot> ./batch_oracle_sim
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*encode_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                            void *, int);
typedef size_t (*decode_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                            void *, int);
typedef size_t (*scratch_fn)(int);

static int read_exact(uint8_t *b, size_t n) {
    size_t got = 0;
    while (got < n) {
        size_t r = fread(b + got, 1, n - got, stdin);
        if (r == 0) return -1;
        got += r;
    }
    return 0;
}

static uint32_t rd32(const uint8_t *b) {
    return ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16) |
           ((uint32_t)b[2] << 8) | (uint32_t)b[3];
}

static void wr32(uint8_t *b, uint32_t v) {
    b[0] = (v >> 24) & 0xff; b[1] = (v >> 16) & 0xff;
    b[2] = (v >> 8) & 0xff; b[3] = v & 0xff;
}

int main(void) {
    const char *lib = getenv("ORACLE_LIB");
    if (!lib) lib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(lib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s failed\n", lib); return 2; }
    encode_fn enc = (encode_fn)dlsym(h, "compression_encode_buffer");
    decode_fn dec = (decode_fn)dlsym(h, "compression_decode_buffer");
    scratch_fn senc = (scratch_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    scratch_fn sdec = (scratch_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !senc || !sdec) return 2;

    setvbuf(stdout, NULL, _IONBF, 0);
    for (;;) {
        uint8_t hdr[9];
        size_t r = fread(hdr, 1, 1, stdin);
        if (r == 0) return 0; /* clean EOF */
        if (read_exact(hdr + 1, 8) != 0) return 2;
        int is_dec = hdr[0] == 1;
        if (hdr[0] > 1) return 2;
        int algo = (int)rd32(hdr + 1);
        uint32_t in_len = rd32(hdr + 5);
        if (in_len > (64u << 20)) return 2;
        uint8_t *in = malloc(in_len ? in_len : 1);
        if (!in) return 2;
        if (in_len && read_exact(in, in_len) != 0) return 2;
        uint32_t dec_size = 0;
        if (is_dec) {
            uint8_t db[4];
            if (read_exact(db, 4) != 0) return 2;
            dec_size = rd32(db);
            if (dec_size > (64u << 20)) return 2;
        }
        size_t out_cap = is_dec ? (dec_size ? dec_size : 1) : (size_t)in_len + 64;
        if (out_cap < 64 && !is_dec) out_cap = 64;
        uint8_t *out = malloc(out_cap ? out_cap : 1);
        if (!out) return 2;
        size_t got = 0;
        if (!is_dec) {
            size_t ss = senc(algo);
            void *scratch = ss ? malloc(ss) : NULL;
            if (ss && !scratch) return 2;
            got = enc(out, out_cap, in, in_len, scratch, algo);
            free(scratch);
        } else {
            size_t ss = sdec(algo);
            void *scratch = ss ? malloc(ss) : NULL;
            if (ss && !scratch) return 2;
            got = dec(out, out_cap, in, in_len, scratch, algo);
            free(scratch);
        }
        free(in);
        /* Same rule as oracle_probe: got==0 reads as refusal on both sides. */
        uint8_t resp[5];
        if (got == 0) {
            resp[0] = 1; wr32(resp + 1, 0);
            if (fwrite(resp, 1, 5, stdout) != 5) return 2;
        } else {
            if (got > 0xffffffffu) return 2;
            resp[0] = 0; wr32(resp + 1, (uint32_t)got);
            if (fwrite(resp, 1, 5, stdout) != 5) return 2;
            if (fwrite(out, 1, got, stdout) != got) return 2;
        }
        free(out);
    }
}

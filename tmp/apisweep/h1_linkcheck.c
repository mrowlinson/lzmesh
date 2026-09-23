/* apisweep v1 — link check. No compression.h. Signatures per 03 7.3/7.4. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/utsname.h>

typedef unsigned long csz_t;
typedef csz_t (*enc_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*dec_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*ssz_fn)(int);

int main(void) {
    struct utsname u;
    uname(&u);
    printf("sysname=%s release=%s machine=%s\n", u.sysname, u.release, u.machine);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    printf("dlopen rc=%p err=%s\n", h, h ? "-" : dlerror());
    if (!h) return 2;
    const char *names[] = {
        "compression_encode_buffer", "compression_decode_buffer",
        "compression_encode_scratch_buffer_size",
        "compression_decode_scratch_buffer_size",
    };
    void *sym[4];
    for (int i = 0; i < 4; i++) {
        sym[i] = dlsym(h, names[i]);
        printf("dlsym %s = %p\n", names[i], sym[i]);
    }
    if (!sym[0] || !sym[1] || !sym[2] || !sym[3]) return 3;
    ssz_fn ess = (ssz_fn)sym[2], dss = (ssz_fn)sym[3];
    printf("enc_scratch(0xE05)=%lu dec_scratch(0xE05)=%lu\n",
           (unsigned long)ess(0xE05), (unsigned long)dss(0xE05));
    static uint8_t in[64], enc[4096], dec[64];
    memset(in, 'A', sizeof in);
    enc_fn E = (enc_fn)sym[0];
    dec_fn D = (dec_fn)sym[1];
    csz_t e = E(enc, sizeof enc, in, sizeof in, 0, 0xE05);
    csz_t d = e ? D(dec, sizeof dec, enc, e, 0, 0xE05) : 0;
    printf("enc64=%lu dec64=%lu match=%d enc0=%02x\n", (unsigned long)e,
           (unsigned long)d, (d == sizeof in && !memcmp(in, dec, d)),
           e ? enc[0] : 0);
    return 0;
}

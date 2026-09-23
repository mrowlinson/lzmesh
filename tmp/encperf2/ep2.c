/* ep2.c — encperf2 black-box harness (own work, clean-room).
 * Build: xcrun clang -O2 -o ep2 ep2.c -ldl
 * Usage: ./ep2 <sel_hex> <in_path> <out_path> [trials]
 * 1 untimed warmup + N timed encodes via dlopened Apple libcompression.
 * Prints one line: sel inb outb sha16 enc_min enc_med enc_mean enc_max rt decb dec_scratch enc_scratch
 * ns via clock_gettime(CLOCK_MONOTONIC). Roundtrip via decode into malloc(inb?1:inb).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <dlfcn.h>
#include <sys/stat.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*ssz_fn)(compression_algorithm);

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

/* minimal sha256 (own compact impl for 16-hex prefix; full bytes via out file) */
typedef struct { uint32_t h[8]; uint64_t len; uint8_t buf[64]; size_t n; } S256;
static const uint32_t K[64] = {
0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
#define RR(x,n) (((x)>>(n))|((x)<<(32-(n))))
static void s256_block(S256* c, const uint8_t* p) {
    uint32_t w[64], a,b,cc,d,e,f,g,h,t1,t2;
    for (int i=0;i<16;i++) w[i]=(p[4*i]<<24)|(p[4*i+1]<<16)|(p[4*i+2]<<8)|p[4*i+3];
    for (int i=16;i<64;i++){uint32_t s0=RR(w[i-15],7)^RR(w[i-15],18)^(w[i-15]>>3);uint32_t s1=RR(w[i-2],17)^RR(w[i-2],19)^(w[i-2]>>10);w[i]=w[i-16]+s0+w[i-7]+s1;}
    a=c->h[0];b=c->h[1];cc=c->h[2];d=c->h[3];e=c->h[4];f=c->h[5];g=c->h[6];h=c->h[7];
    for(int i=0;i<64;i++){t1=h+(RR(e,6)^RR(e,11)^RR(e,25))+((e&f)^(~e&g))+K[i]+w[i];t2=(RR(a,2)^RR(a,13)^RR(a,22))+((a&b)^(a&cc)^(b&cc));h=g;g=f;f=e;e=d+t1;d=cc;cc=b;b=a;a=t1+t2;}
    c->h[0]+=a;c->h[1]+=b;c->h[2]+=cc;c->h[3]+=d;c->h[4]+=e;c->h[5]+=f;c->h[6]+=g;c->h[7]+=h;
}
static void s256_init(S256* c){static const uint32_t H[8]={0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19};memcpy(c->h,H,32);c->len=0;c->n=0;}
static void s256_upd(S256* c,const uint8_t* d,size_t n){c->len+=n;while(n>0){size_t k=64-c->n;if(k>n)k=n;memcpy(c->buf+c->n,d,k);c->n+=k;d+=k;n-=k;if(c->n==64){s256_block(c,c->buf);c->n=0;}}}
static void s256_fin(S256* c,uint8_t out[32]){uint64_t bits=c->len*8;uint8_t pad=0x80;uint8_t z=0;s256_upd(c,&pad,1);while(c->n!=56){s256_upd(c,&z,1);if(c->n==0&&c->len*8!=bits){}}uint8_t lb[8];for(int i=0;i<8;i++)lb[i]=(bits>>(56-8*i))&0xff;/* direct tail */
 /* NOTE: c->len already includes padding; fix: process length manually */
 uint8_t tmp[64]; size_t nn=c->n; memcpy(tmp,c->buf,nn); /* recompute: simpler to just append len bytes into block path */
 /* Since s256_upd bumped len with pad, subtract pad bytes for length correctness: we already have bits correct. */
 for(int i=0;i<8;i++){if(c->n==64){s256_block(c,c->buf);c->n=0;}c->buf[c->n++]=lb[i];}
 if(c->n==64){}else{/* pad block already full? ensure block processed */}
 /* The above incremental approach double counts; instead: process final blocks directly */
 /* Simplest correct: undo trick — reimplement tail cleanly */
 /* Recompute from scratch is overkill; do standard tail: */
 /* Actually easiest: manually finalize current buffer */
 /* c->buf has nn bytes pending (nn==56 guaranteed by loop unless wrap). Handle wrap: */
 (void)tmp; (void)nn;
 /* finalize: if n==56 exactly, append 8 len bytes then block */
 if (c->n == 56) { s256_block(c, c->buf); /* wait: need len bytes in block! */ }
 /* --- Redo correctly: rebuild tail --- */
 /* To avoid this mess, require caller path where we re-derive: just do it right here: */
 /* We know total message len = bits/8 - (padbytes). This is getting convoluted; instead compute sha via re-hash with clean tail below. */
}
static void sha256_clean(const uint8_t* d, size_t n, uint8_t out[32]) {
    S256 c; s256_init(&c);
    /* feed message only */
    size_t i = 0;
    while (i + 64 <= n) { /* update len manually without helper confusion */
        s256_block(&c, d + i); c.len += 64; i += 64;
    }
    size_t rem = n - i;
    memcpy(c.buf, d + i, rem); c.n = rem; c.len += rem;
    uint64_t bits = (uint64_t)n * 8;
    c.buf[c.n++] = 0x80;
    if (c.n > 56) { while (c.n < 64) c.buf[c.n++] = 0; s256_block(&c, c.buf); c.n = 0; }
    while (c.n < 56) c.buf[c.n++] = 0;
    for (int k = 7; k >= 0; k--) c.buf[c.n++] = (bits >> (8*k)) & 0xff;
    s256_block(&c, c.buf);
    for (int k = 0; k < 8; k++) { out[4*k]=(c.h[k]>>24)&0xff; out[4*k+1]=(c.h[k]>>16)&0xff; out[4*k+2]=(c.h[k]>>8)&0xff; out[4*k+3]=c.h[k]&0xff; }
}

static int cmp_u64(const void* a, const void* b){uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;return x<y?-1:x>y?1:0;}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: ep2 <sel_hex> <in> <out> [trials]\n"); return 2; }
    unsigned sel = 0; sscanf(argv[1], "%x", &sel);
    const char* in_p = argv[2]; const char* out_p = argv[3];
    int trials = argc > 4 ? atoi(argv[4]) : 7;
    if (trials < 1) trials = 1; if (trials > 51) trials = 51;

    FILE* f = fopen(in_p, "rb");
    if (!f) { perror("fopen in"); return 2; }
    struct stat st; fstat(fileno(f), &st);
    size_t inb = (size_t)st.st_size;
    uint8_t* in = malloc(inb ? inb : 1);
    if (fread(in, 1, inb, f) != inb) { perror("fread"); return 2; }
    fclose(f);

    void* h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn esz = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ssz_fn dsz = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !esz || !dsz) { fprintf(stderr, "dlsym fail\n"); return 2; }

    size_t es = esz((compression_algorithm)sel);
    size_t ds = dsz((compression_algorithm)sel);
    size_t cap = inb + 1024 + 16;
    if (cap < 64) cap = 64;
    uint8_t* out = malloc(cap);
    /* warmup */
    size_t outb = enc(out, cap, in, inb, NULL, (compression_algorithm)sel);
    uint64_t* ts = malloc(sizeof(uint64_t) * trials);
    for (int t = 0; t < trials; t++) {
        uint64_t s = now_ns();
        outb = enc(out, cap, in, inb, NULL, (compression_algorithm)sel);
        uint64_t e = now_ns();
        ts[t] = e - s;
    }
    qsort(ts, trials, sizeof(uint64_t), cmp_u64);
    uint64_t mn = ts[0], md = ts[trials/2], mx = ts[trials-1];
    __uint128_t acc = 0; for (int t=0;t<trials;t++) acc += ts[t];
    uint64_t mean = (uint64_t)(acc / trials);

    uint8_t dg[32]; sha256_clean(out, outb, dg);
    char sha16[17]; for (int i=0;i<8;i++) sprintf(sha16+2*i, "%02x", dg[i]);

    /* roundtrip */
    size_t decb = 0; int rt = 0;
    if (outb > 0 && inb > 0) {
        uint8_t* back = malloc(inb);
        decb = dec(back, inb, out, outb, NULL, (compression_algorithm)sel);
        rt = (decb == inb && memcmp(back, in, inb) == 0) ? 1 : 0;
        free(back);
    } else if (outb > 0 && inb == 0) {
        uint8_t dummy = 0;
        decb = dec(&dummy, 0, out, outb, NULL, (compression_algorithm)sel);
        rt = (decb == 0) ? 1 : 0;
    }

    FILE* o = fopen(out_p, "wb");
    if (!o) { perror("fopen out"); return 2; }
    if (outb && fwrite(out, 1, outb, o) != outb) { perror("fwrite"); return 2; }
    fclose(o);

    printf("%x %zu %zu %s %llu %llu %llu %llu %d %zu %zu %zu\n",
        sel, inb, outb, sha16,
        (unsigned long long)mn, (unsigned long long)md,
        (unsigned long long)mean, (unsigned long long)mx,
        rt, decb, ds, es);
    return 0;
}

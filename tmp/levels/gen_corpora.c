/* gen_corpora — deterministic corpora for levels work. Own code.
 * Writes files under ./corpora/ . No external inputs.
 * text: english-ish word salad, deterministic.
 * binary: structured 64B records (counters, timestamps, ids, flags).
 * random: xorshift64* PRNG, seed fixed, incompressible-like.
 * Build: xcrun clang -O2 -o gen_corpora gen_corpora.c
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

static uint64_t xs = 0x123456789ABCDEFULL;
static uint64_t xnext(void) {
    xs ^= xs >> 12; xs ^= xs << 25; xs ^= xs >> 27;
    return xs * 0x2545F4914F6CDD1DULL;
}

static void fill_text(uint8_t *b, size_t n, uint64_t seed) {
    static const char *words[] = {
        "the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ",
        "and ","then ","runs ","through ","forest ","with ","pack ","of ",
        "wolves ","under ","moonlight ","while ","owls ","hoot ","softly ",
        "near ","river ","bank ","where ","fish ","swim ","deep ","below ",
        "surface ","stones ","moss ","covers ","ancient ","oaks ","their ",
        "roots ","twist ","into ","earth ","rich ","with ","clay ","and ",
        "sand ","children ","play ","beside ","fence ","painted ","white ",
        "morning ","light ","filters ","leaves ","casting ","shadows ","that ",
        "dance ","across ","path ","winding ","toward ","distant ","hills ",
    };
    size_t nw = sizeof(words)/sizeof(words[0]);
    size_t pos = 0;
    uint64_t wi = seed;
    while (pos < n) {
        const char *w = words[wi % nw];
        size_t wl = strlen(w);
        for (size_t i = 0; i < wl && pos < n; i++, pos++) {
            char c = w[i];
            if (i == 0 && (wi % 7) == 3 && c >= 'a' && c <= 'z') c -= 32;
            b[pos] = (uint8_t)c;
        }
        if ((wi % 11) == 5 && pos + 2 < n) { b[pos++] = '0' + (wi % 10); }
        if ((wi % 13) == 7 && pos < n) { b[pos++] = '\n'; }
        wi++;
        if (wi - seed > n*2+100) break; /* safety */
    }
}

static void fill_binary(uint8_t *b, size_t n, uint64_t seed) {
    /* 64-byte records: counter, timestamp, id, payload, flags */
    size_t pos = 0;
    uint64_t rec = seed;
    while (pos < n) {
        uint8_t rec_buf[64];
        memset(rec_buf, 0, sizeof rec_buf);
        /* u32le counter at 0 */
        uint32_t c = (uint32_t)(rec & 0xFFFFFFFFu);
        rec_buf[0]=c&0xFF; rec_buf[1]=(c>>8)&0xFF; rec_buf[2]=(c>>16)&0xFF; rec_buf[3]=(c>>24)&0xFF;
        /* u32le timestamp-ish at 4: base + rec*37 */
        uint32_t t = 1700000000u + (uint32_t)(rec*37);
        rec_buf[4]=t&0xFF; rec_buf[5]=(t>>8)&0xFF; rec_buf[6]=(t>>16)&0xFF; rec_buf[7]=(t>>24)&0xFF;
        /* 8-byte id at 8: ascii "ID" + hex of rec */
        snprintf((char*)rec_buf+8, 9, "ID%06llX", (unsigned long long)(rec & 0xFFFFFF));
        /* payload at 16: cycling pattern, 16 bytes */
        for (int i = 0; i < 16; i++) rec_buf[16+i] = (uint8_t)((rec + i*31) & 0xFF);
        /* flags at 32: mostly zero, occasional bits */
        if ((rec % 5) == 0) rec_buf[32] = 0x01;
        if ((rec % 17) == 0) rec_buf[33] = 0x80;
        if ((rec % 3) == 0) { rec_buf[40]='O'; rec_buf[41]='K'; }
        /* padding 48..63: zero except rec%9 marker */
        if ((rec % 9) == 0) rec_buf[63] = 0xFF;
        size_t take = n - pos < 64 ? n - pos : 64;
        memcpy(b+pos, rec_buf, take);
        pos += take;
        rec++;
    }
}

static void fill_random(uint8_t *b, size_t n, uint64_t seed) {
    xs = seed ? seed : 0x123456789ABCDEFULL;
    /* warm up */
    for (int i = 0; i < 10; i++) xnext();
    size_t pos = 0;
    while (pos < n) {
        uint64_t v = xnext();
        for (int i = 0; i < 8 && pos < n; i++, pos++)
            b[pos] = (uint8_t)((v >> (i*8)) & 0xFF);
    }
}

static int write_file(const char *path, uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return 1; }
    if (fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f);
    return 0;
}

int main(void) {
    mkdir("corpora", 0755);
    size_t sizes[] = {4096, 16384, 65536, 262144, 1048576};
    const char *snames[] = {"4k","16k","64k","256k","1m"};
    int ns = 5;
    for (int i = 0; i < ns; i++) {
        size_t n = sizes[i];
        uint8_t *b = malloc(n);
        if (!b) { fprintf(stderr,"oom %zu\n", n); return 1; }
        char path[256];
        /* text */
        fill_text(b, n, 1000+i);
        snprintf(path, sizeof path, "corpora/text_%s.bin", snames[i]);
        if (write_file(path, b, n)) return 1;
        printf("wrote %s %zu\n", path, n);
        /* binary */
        fill_binary(b, n, 5000+i*100);
        snprintf(path, sizeof path, "corpora/binary_%s.bin", snames[i]);
        if (write_file(path, b, n)) return 1;
        printf("wrote %s %zu\n", path, n);
        /* random */
        fill_random(b, n, 0xDEADBEEF00000000ULL + i + 1);
        snprintf(path, sizeof path, "corpora/random_%s.bin", snames[i]);
        if (write_file(path, b, n)) return 1;
        printf("wrote %s %zu\n", path, n);
        free(b);
    }
    /* extra: periodic inputs for match-finding */
    {
        /* period 1: 'A' * 64k */
        size_t n = 65536;
        uint8_t *b = malloc(n);
        memset(b, 'A', n);
        write_file("corpora/period1_64k.bin", b, n); printf("wrote corpora/period1_64k.bin %zu\n", n);
        /* period 2: ABAB... */
        for (size_t i = 0; i < n; i++) b[i] = (i%2)? 'B':'A';
        write_file("corpora/period2_64k.bin", b, n); printf("wrote corpora/period2_64k.bin %zu\n", n);
        /* period 4 */
        for (size_t i = 0; i < n; i++) b[i] = 'A'+(i%4);
        write_file("corpora/period4_64k.bin", b, n); printf("wrote corpora/period4_64k.bin %zu\n", n);
        /* period 8 */
        for (size_t i = 0; i < n; i++) b[i] = 'A'+(i%8);
        write_file("corpora/period8_64k.bin", b, n); printf("wrote corpora/period8_64k.bin %zu\n", n);
        /* period 16 */
        for (size_t i = 0; i < n; i++) b[i] = 'A'+(i%16);
        write_file("corpora/period16_64k.bin", b, n); printf("wrote corpora/period16_64k.bin %zu\n", n);
        /* period 64 */
        for (size_t i = 0; i < n; i++) b[i] = 'A'+(i%64)%26;
        write_file("corpora/period64_64k.bin", b, n); printf("wrote corpora/period64_64k.bin %zu\n", n);
        /* period 256: 0..255 repeating */
        for (size_t i = 0; i < n; i++) b[i] = (uint8_t)(i & 0xFF);
        write_file("corpora/period256_64k.bin", b, n); printf("wrote corpora/period256_64k.bin %zu\n", n);
        free(b);
    }
    {
        /* repeated-block: 1KB random block repeated to 64KB */
        size_t n = 65536, blk = 1024;
        uint8_t *b = malloc(n), *tmp = malloc(blk);
        fill_random(tmp, blk, 0xB10C4B10CULL);
        for (size_t o = 0; o < n; o += blk) memcpy(b+o, tmp, blk);
        write_file("corpora/repblk1k_64k.bin", b, n); printf("wrote corpora/repblk1k_64k.bin %zu\n", n);
        /* repeated-block: 8KB text block repeated to 64KB */
        uint8_t *t = malloc(8192);
        fill_text(t, 8192, 777);
        for (size_t o = 0; o < n; o += 8192) memcpy(b+o, t, 8192);
        write_file("corpora/repblk8ktext_64k.bin", b, n); printf("wrote corpora/repblk8ktext_64k.bin %zu\n", n);
        free(b); free(tmp); free(t);
    }
    {
        /* match-length sweep base: zeros with single distinct prefix? use zeros */
        size_t n = 4096;
        uint8_t *b = malloc(n);
        memset(b, 0, n);
        write_file("corpora/zeros_4k.bin", b, n); printf("wrote corpora/zeros_4k.bin %zu\n", n);
        free(b);
    }
    return 0;
}

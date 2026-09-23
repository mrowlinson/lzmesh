/* s34exact enc_probe: black-box LZMESH fallback-trigger probe.
 * Reads input file, encodes with given selector, walks framing, decodes.
 * Own framing walk per 02 S2.8 (tag 00->5+u32le, 01->u16le@7+10, FF end).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t rd32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t rd16le(const uint8_t *p) {
    return (uint16_t)p[0] | ((uint16_t)p[1] << 8);
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <selector-hex> <infile> <tag>\n", argv[0]);
        return 2;
    }
    unsigned sel = 0;
    if (sscanf(argv[1], "%x", &sel) != 1) { fprintf(stderr, "bad selector\n"); return 2; }
    const char *inpath = argv[2];
    const char *tag = argv[3];

    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END);
    long in_n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_n < 0) { perror("ftell"); return 2; }
    size_t in_size = (size_t)in_n;
    uint8_t *in = malloc(in_size ? in_size : 1);
    if (in_size && fread(in, 1, in_size, f) != in_size) { perror("fread"); return 2; }
    fclose(f);

    size_t enc_cap = in_size + 131072 + 64;
    uint8_t *enc = malloc(enc_cap ? enc_cap : 1);
    size_t e = compression_encode_buffer(enc, enc_cap, in, in_size, NULL,
                                         (compression_algorithm)sel);
    if (e == 0) {
        printf("TAG=%s SEL=0x%x IN=%zu ENC=0 ENC_FAIL=1\n", tag, sel, in_size);
        free(in); free(enc);
        return 0;
    }

    /* framing walk */
    size_t pos = 0;
    size_t nblocks = 0;
    size_t sum_dec = 0;
    int walk_ok = 0, ff_final = 0, trailing = 0;
    int all_raw = 1, all_comp = 1;
    char blocks[8192];
    size_t blen = 0;
    blen += snprintf(blocks + blen, sizeof(blocks) - blen, "[");
    while (1) {
        if (pos >= e) break; /* ran out without FF */
        uint8_t t = enc[pos];
        if (t == 0xFF) {
            ff_final = (pos == e - 1);
            trailing = (int)(e - pos - 1);
            walk_ok = (sum_dec == in_size) && ff_final && (trailing == 0);
            break;
        } else if (t == 0x00) {
            if (pos + 5 > e) break;
            uint32_t ds = rd32le(enc + pos + 1);
            size_t bl = 5 + (size_t)ds;
            if (blen < sizeof(blocks) - 128)
                blen += snprintf(blocks + blen, sizeof(blocks) - blen,
                                 "%sR(ds=%u,bl=%zu)", nblocks ? "," : "", ds, bl);
            all_comp = 0;
            if (ds == 0) { all_raw = 0; break; }
            /* payload identity check deferred; record */
            sum_dec += ds;
            pos += bl;
            nblocks++;
            if (nblocks > 500) break;
        } else if (t == 0x01) {
            if (pos + 9 > e) break;
            uint32_t ds = rd32le(enc + pos + 1);
            uint16_t bso = rd16le(enc + pos + 5);
            uint16_t ffo = rd16le(enc + pos + 7);
            size_t bl = (size_t)ffo + 10;
            uint16_t flags = 0, tc = 0, lc = 0, lic = 0, dc = 0;
            if (pos + bl <= e && bl >= 10) {
                const uint8_t *fp = enc + pos + ffo;
                flags = rd16le(fp + 0); tc = rd16le(fp + 2);
                lc = rd16le(fp + 4); lic = rd16le(fp + 6); dc = rd16le(fp + 8);
            }
            if (blen < sizeof(blocks) - 256)
                blen += snprintf(blocks + blen, sizeof(blocks) - blen,
                                 "%sC(ds=%u,bl=%zu,bso=%u,ffo=%u,fl=0x%04x,tc=%u,lc=%u,lic=%u,dc=%u)",
                                 nblocks ? "," : "", ds, bl, bso, ffo, flags, tc, lc, lic, dc);
            all_raw = 0;
            sum_dec += ds;
            pos += bl;
            nblocks++;
            if (nblocks > 500) break;
        } else {
            if (blen < sizeof(blocks) - 64)
                blen += snprintf(blocks + blen, sizeof(blocks) - blen,
                                 "%sBAD(0x%02x@%zu)", nblocks ? "," : "", t, pos);
            all_raw = 0; all_comp = 0;
            break;
        }
    }
    blen += snprintf(blocks + blen, sizeof(blocks) - blen, "]");

    int single_raw = (nblocks == 1 && all_raw && e == in_size + 6 && in_size > 0) ? 1 : 0;
    /* empty input special: e==1, ff only */
    int empty_stream = (in_size == 0 && e == 1 && enc[0] == 0xFF) ? 1 : 0;

    /* decode roundtrip */
    uint8_t *dec = malloc(in_size ? in_size : 1);
    size_t d = 0;
    int match = -1;
    if (in_size > 0) {
        d = compression_decode_buffer(dec, in_size, enc, e, NULL,
                                      (compression_algorithm)0xE05);
        match = (d == in_size && memcmp(in, dec, in_size) == 0) ? 1 : 0;
    } else {
        d = compression_decode_buffer(dec, 0, enc, e, NULL, (compression_algorithm)0xE05);
        match = (d == 0) ? 1 : 0;
    }

    long delta_in = (long)e - (long)in_size;       /* total vs input */
    long delta_raw1 = (long)e - ((long)in_size + 6); /* total vs single-raw size */
    printf("TAG=%s SEL=0x%x IN=%zu ENC=%zu D_IN=%ld D_RAW1=%ld NB=%zu SUMDEC=%zu "
           "WALK=%d FFFINAL=%d TRAIL=%d ALLRAW=%d ALLCOMP=%d SINGLERAW=%d EMPTY=%d "
           "DEC=%zu MATCH=%d BLOCKS=%s\n",
           tag, sel, in_size, e, delta_in, delta_raw1, nblocks, sum_dec,
           walk_ok, ff_final, trailing, all_raw, all_comp, single_raw, empty_stream,
           d, match, blocks);
    free(in); free(enc); free(dec);
    return 0;
}

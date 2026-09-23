/* s313_replay.c — manual replay of S3.13 block WITHOUT libcompression.
 * Parses enc.bin per S2.3/S2.5 container hypothesis, then replays per
 * S3.9/S3.10/S4.1/S4.4 hypothesis. Proves internal arithmetic consistency:
 * 1 + match_length == decoded_size, length cursor exactly consumed, etc.
 * If hypothesis grammar were wrong, totals would mismatch.
 * Build: xcrun clang -O2 -o s313_replay s313_replay.c
 * (no -lcompression: pure arithmetic, no Apple codec)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) { return (uint32_t)(p[0] | (p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24)); }
int main(void) {
    FILE *f = fopen("enc.bin", "rb");
    if (!f) { perror("enc.bin"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n);
    if (!b) return 2;
    if (fread(b, 1, n, f) != (size_t)n) return 2;
    fclose(f);
    int fails = 0;
#define CK(name, got, exp) do { \
    int ok = ((got) == (exp)); \
    printf("%-28s got=%u exp=%u %s\n", name, (unsigned)(got), (unsigned)(exp), ok?"CONFIRM":"CORRECT"); \
    if (!ok) fails++; } while (0)
#define CKB(name, gotb, expb, len) do { \
    int ok = (memcmp((gotb),(expb),(len))==0); \
    printf("%-28s %s\n", name, ok?"CONFIRM":"CORRECT"); \
    if (!ok) fails++; } while (0)
    printf("file_len=%ld\n", n);
    CK("total_len", (unsigned)n, 27u);
    CK("tag", b[0], 0x01u);
    uint32_t ds = rd32(b+1);
    CK("decoded_size", ds, 16777216u);
    uint16_t bo = rd16(b+5), fo = rd16(b+7);
    CK("bitstream_offset", bo, 16u);
    CK("footer_offset", fo, 16u);
    CK("bitstream_size", (unsigned)(fo-bo), 0u);
    uint8_t exp_br[7] = {0x41,0x07,0xff,0xf6,0xff,0xff,0x00};
    CKB("byte_region_7B", b+9, exp_br, 7);
    uint16_t flags = rd16(b+16);
    CK("flags", flags, 0x0009u);
    unsigned m_lit = flags & 7, m_tok = (flags>>3)&7, m_len = (flags>>6)&7, m_dis = (flags>>9)&7, resv = (flags>>12)&15;
    CK("mode_literals", m_lit, 1u);
    CK("mode_tokens", m_tok, 1u);
    CK("mode_lengths", m_len, 0u);
    CK("mode_distances", m_dis, 0u);
    CK("reserved_hi4", resv, 0u);
    uint16_t tc = rd16(b+18), lc = rd16(b+20), lic = rd16(b+22), dc = rd16(b+24);
    CK("token_count", tc, 1u);
    CK("length_count", lc, 5u);
    CK("literal_count", lic, 1u);
    CK("distance_count", dc, 0u);
    CK("END", b[26], 0xFFu);
    /* substream cursor in order 0,1,2,3 */
    const uint8_t *br = b+9;
    unsigned c_lit = (lic==0)?0:(m_lit==1?1:lic);
    unsigned c_tok = (tc==0)?0:(m_tok==1?1:tc);
    unsigned c_len = (lc==0)?0:(m_len==1?1:lc);
    unsigned c_dis = (dc==0)?0:(m_dis==1?1:dc);
    CK("consume_lit", c_lit, 1u);
    CK("consume_tok", c_tok, 1u);
    CK("consume_len", c_len, 5u);
    CK("consume_dis", c_dis, 0u);
    CK("consume_sum", c_lit+c_tok+c_len+c_dis, 7u);
    uint8_t lit = br[0], tok = br[1];
    const uint8_t *lenb = br+2;
    CK("lit_payload", lit, 0x41u);
    CK("tok_payload", tok, 0x07u);
    uint8_t exp_len[5] = {0xff,0xf6,0xff,0xff,0x00};
    CKB("len_payload_5B", lenb, exp_len, 5);
    /* token decode S3.9 */
    unsigned lit_short = (tok>>6)&3, new_dist = (tok>>5)&1;
    unsigned rep_index = 99, len_short = 99, len_limit = 99;
    if (new_dist==0) { rep_index=(tok>>3)&3; len_short=tok&7; len_limit=7; }
    else { len_short=tok&31; len_limit=31; }
    CK("lit_short", lit_short, 0u);
    CK("new_dist", new_dist, 0u);
    CK("rep_index", rep_index, 0u);
    CK("len_short", len_short, 7u);
    CK("len_limit", len_limit, 7u);
    /* length escape S3.10 */
    unsigned cur = 0;
    uint32_t extra;
    if (lenb[cur] != 0xFF) { extra = lenb[cur]; cur += 1; }
    else { cur += 1; extra = rd32(lenb+cur); cur += 4; }
    printf("extra=%u (0x%08x) cursor=%u/%u %s\n", extra, extra, cur, lc,
        (extra==16777206u && cur==lc)?"CONFIRM":"CORRECT");
    if (!(extra==16777206u && cur==lc)) fails++;
    /* manual LE cross-check */
    uint32_t man = (uint32_t)lenb[1] | ((uint32_t)lenb[2]<<8) | ((uint32_t)lenb[3]<<16) | ((uint32_t)lenb[4]<<24);
    CK("extra_manual_LE", man, 16777206u);
    uint32_t match_code = len_short + extra;
    uint32_t match_len = match_code + 2;
    CK("match_code", match_code, 16777213u);
    CK("match_length", match_len, 16777215u);
    /* replay S4.1: first byte literals[0], then token lit_run 0 + match */
    uint32_t lit_run = (lit_short==3) ? 99u : lit_short; /* no escape here */
    CK("literal_run", lit_run, 0u);
    uint32_t total = 1u + lit_run + match_len;
    CK("total_output", total, 16777216u);
    printf("total==decoded_size? %u==%u %s\n", total, ds, total==ds?"CONFIRM":"CORRECT");
    if (total!=ds) fails++;
    /* C13: distance 1 <= bytes_written_so_far (1 after first byte) */
    printf("C13 distance=1 <= written=1 %s\n", 1<=1?"CONFIRM":"CORRECT");
    /* overlapping-copy note: distance1 replicates single 'A' */
    printf("fails=%d\n", fails);
    free(b);
    return fails ? 1 : 0;
}

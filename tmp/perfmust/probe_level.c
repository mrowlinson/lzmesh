#include <stdio.h>
#include <stddef.h>
#include <string.h>
extern size_t lzmesh_encode(void*, size_t, const void*, size_t, void*, int);
extern size_t lzmesh_decode(void*, size_t, const void*, size_t, void*);
extern size_t lzmesh_encode_scratch_size(int);
extern size_t lzmesh_decode_scratch_size(void);
int main(void) {
    static unsigned char src[256], dst[1024], back[256], scr[16<<20];
    for (int i = 0; i < 256; i++) src[i] = (unsigned char)(i * 31 + 7);
    int cands[8] = {0,1,5,9,0xE00,0xE01,0xE05,0xE09};
    printf("dec_scratch=%zu\n", lzmesh_decode_scratch_size());
    for (int i = 0; i < 8; i++) {
        int lv = cands[i];
        size_t ss = lzmesh_encode_scratch_size(lv);
        memset(dst, 0xA5, sizeof dst);
        size_t n = lzmesh_encode(dst, sizeof dst, src, sizeof src, scr, lv);
        size_t rt = 0;
        if (n) rt = lzmesh_decode(back, sizeof back, dst, n, scr);
        int ok = (rt == sizeof back && memcmp(back, src, sizeof src) == 0);
        printf("lv %#x: enc_scratch=%zu enc=%zu rt=%zu %s\n", lv, ss, n, rt, ok?"ROUNDTRIP_OK":"NO");
    }
    return 0;
}

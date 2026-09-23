/* leakcli-r2.c — R2 throwaway in-process smoke driver (NOT a port change).
 * Feeds every exported battery-smoke input through lib enc (4 levels,
 * scratch NULL/real) + dec + decoded_size, plus truncated/garbage dec
 * shapes. Single process => one `leaks --atExit` run covers all.
 * Usage: leakcli-r2 <input-dir>
 */
#include <dirent.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

#define ENC_DST (256u << 10)
#define DST_CAP (4u << 20)
#define MAX_IN (64u << 10)

static uint8_t inb[MAX_IN], encd[ENC_DST], dst[DST_CAP];
static const int LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: leakcli-r2 <dir>\n"); return 2; }
    size_t esz = lzmesh_encode_scratch_size(0xE05);
    void *es = esz ? malloc(esz) : NULL;
    size_t dsz = lzmesh_decode_scratch_size();
    void *ds = dsz ? malloc(dsz) : NULL;
    DIR *d = opendir(argv[1]);
    if (!d) { perror("opendir"); return 2; }
    unsigned long files = 0, encs = 0, decs = 0, rt = 0;
    struct dirent *e;
    while ((e = readdir(d)) != NULL) {
        if (!strstr(e->d_name, ".bin")) continue;
        char p[1024];
        snprintf(p, sizeof p, "%s/%s", argv[1], e->d_name);
        FILE *f = fopen(p, "rb");
        if (!f) continue;
        size_t n = fread(inb, 1, sizeof inb, f); fclose(f);
        files++;
        for (int li = 0; li < 4; li++) {
            size_t w = lzmesh_encode(encd, sizeof encd, inb, n,
                                     (files + li) & 1 ? es : NULL, LV[li]);
            encs++;
            if (w > 0 && w < sizeof encd) {
                size_t d2 = lzmesh_decoded_size(encd, w);
                if (d2 == n) {
                    size_t g = lzmesh_decode(dst, n, encd, w,
                                             (files & 1) ? ds : NULL);
                    decs++;
                    if (g == n && memcmp(dst, inb, n) == 0) rt++;
                }
                if (w > 1) { /* truncated-frame dec shape */
                    size_t t = w / 2;
                    size_t dt = lzmesh_decoded_size(encd, t);
                    size_t cap = dt > sizeof dst ? sizeof dst : dt;
                    lzmesh_decode(dst, cap, encd, t, ds);
                    decs++;
                }
            }
        }
        /* raw-input-as-frame dec shape (garbage path) */
        if (n > 0) {
            size_t dg = lzmesh_decoded_size(inb, n);
            size_t cap = dg > sizeof dst ? sizeof dst : dg;
            lzmesh_decode(dst, cap, inb, n, NULL);
            decs++;
        }
    }
    closedir(d);
    free(es); free(ds);
    printf("files=%lu encs=%lu decs=%lu rt=%lu\n", files, encs, decs, rt);
    return 0;
}

// repmtf-A probe: dlopen Apple libcompression, black-box encode only.
// Usage: ./probe <1|5|9> <infile> <outfile>
// Prints: level selector in_len enc_len
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

int main(int argc, char** argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <1|5|9> <in> <out>\n", argv[0]); return 2; }
    int lvl = atoi(argv[1]);
    int algo = 0;
    if (lvl == 1) algo = 0xE01;
    else if (lvl == 5) algo = 0xE05;
    else if (lvl == 9) algo = 0xE09;
    else { fprintf(stderr, "bad level %d\n", lvl); return 2; }
    const char* dypaths[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", NULL};
    void* h = NULL;
    const char* used = NULL;
    for (int i = 0; dypaths[i]; i++) {
        h = dlopen(dypaths[i], RTLD_NOW);
        if (h) { used = dypaths[i]; break; }
    }
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    if (!enc) { fprintf(stderr, "dlsym fail\n"); return 3; }
    FILE* f = fopen(argv[2], "rb");
    if (!f) { perror("fopen in"); return 4; }
    fseek(f, 0, SEEK_END); long inlen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t* in = malloc(inlen ? inlen : 1);
    if (inlen && fread(in, 1, inlen, f) != (size_t)inlen) { perror("fread"); return 4; }
    fclose(f);
    size_t outcap = (size_t)inlen + 1024;
    if (outcap < 1024) outcap = 1024;
    uint8_t* out = malloc(outcap);
    size_t e = enc(out, outcap, in, (size_t)inlen, NULL, algo);
    if (e == 0) { printf("level=%d algo=0x%X in=%ld enc=0 used=%s\n", lvl, algo, inlen, used); return 5; }
    FILE* g = fopen(argv[3], "wb");
    if (!g) { perror("fopen out"); return 4; }
    fwrite(out, 1, e, g); fclose(g);
    printf("level=%d algo=0x%X in=%ld enc=%zu used=%s\n", lvl, algo, inlen, e, used);
    free(in); free(out);
    return 0;
}

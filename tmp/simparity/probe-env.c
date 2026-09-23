/* env probe: dump argv/env/cwd + file visibility from simctl spawn.
 * build host: xcrun clang -g -O0 -o probe-env-host probe-env.c
 * build sim:  xcrun clang -g -O0 -isysroot <iphonesim-sdk> -target arm64-apple-ios27.0-simulator -o probe-env-sim probe-env.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <limits.h>
#include <errno.h>
#include <sys/stat.h>
#include <mach-o/dyld.h>

extern char **environ;

static void try_stat(const char *p) {
    struct stat st;
    int r = stat(p, &st);
    if (r == 0) printf("STAT OK   %s size=%lld\n", p, (long long)st.st_size);
    else printf("STAT FAIL %s errno=%d (%s)\n", p, errno, strerror(errno));
}

static void try_read_head(const char *p) {
    FILE *f = fopen(p, "rb");
    if (!f) { printf("READ FAIL %s errno=%d (%s)\n", p, errno, strerror(errno)); return; }
    unsigned char b[32];
    size_t n = fread(b, 1, sizeof b, f);
    fclose(f);
    printf("READ OK   %s n=%zu head=", p, n);
    for (size_t i = 0; i < n && i < 16; i++) printf("%02x", b[i]);
    printf("\n");
}

int main(int argc, char **argv) {
    printf("argc=%d\n", argc);
    for (int i = 0; i < argc; i++) printf("argv[%d]=%s\n", i, argv[i]);
    char cwd[PATH_MAX];
    if (getcwd(cwd, sizeof cwd)) printf("cwd=%s\n", cwd);
    else printf("cwd FAIL errno=%d\n", errno);
    for (char **e = environ; *e; e++) {
        if (strncmp(*e, "DYLD_", 5) == 0 || strncmp(*e, "SIMCTL", 6) == 0 ||
            strncmp(*e, "IPHONE_", 7) == 0 || strncmp(*e, "HOME=", 5) == 0 ||
            strncmp(*e, "TMPDIR=", 7) == 0)
            printf("env %s\n", *e);
    }
    uint32_t nc = _dyld_image_count();
    printf("dyld_image_count=%u\n", nc);
    for (uint32_t i = 0; i < nc && i < 8; i++)
        printf("dyld_image[%u]=%s\n", i, _dyld_get_image_name(i));
    /* file visibility probes: host scratch file + sim data container guesses */
    try_stat("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simparity/HOSTVIS.txt");
    try_read_head("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simparity/HOSTVIS.txt");
    try_stat("/tmp/SIMVIS.txt");
    try_stat("/private/tmp/SIMVIS.txt");
    const char *td = getenv("TMPDIR");
    if (td) {
        char p[PATH_MAX];
        snprintf(p, sizeof p, "%sSIMVIS2.txt", td);
        try_stat(p);
    }
    /* try writing to TMPDIR to prove a host<->sim dropbox */
    if (td) {
        char p[PATH_MAX];
        snprintf(p, sizeof p, "%sfrom_sim_%d.txt", td, (int)getpid());
        FILE *f = fopen(p, "w");
        if (f) { fprintf(f, "hello-from-sim pid=%d\n", (int)getpid()); fclose(f); printf("WRITE OK %s\n", p); }
        else printf("WRITE FAIL %s errno=%d (%s)\n", p, errno, strerror(errno));
    }
    /* stdin test: if argv has STDIN, read 16 bytes from stdin */
    for (int i = 0; i < argc; i++) {
        if (strcmp(argv[i], "STDIN") == 0) {
            unsigned char b[16];
            size_t n = fread(b, 1, sizeof b, stdin);
            printf("STDIN n=%zu head=", n);
            for (size_t j = 0; j < n; j++) printf("%02x", b[j]);
            printf("\n");
        }
    }
    return 0;
}

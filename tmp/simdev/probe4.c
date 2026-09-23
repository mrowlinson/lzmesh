#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

static void probe(const char *root, const char *rel) {
    char p[4096];
    snprintf(p, sizeof p, "%s%s", root, rel);
    struct stat st;
    if (stat(p, &st) != 0) {
        printf("stat %s -> FAIL\n", rel);
        return;
    }
    printf("stat %s -> size=%lld mode=%o\n", rel, (long long)st.st_size, st.st_mode & 0777);
    FILE *f = fopen(p, "rb");
    if (!f) {
        printf("open %s -> FAIL\n", rel);
        return;
    }
    unsigned char magic[16];
    size_t r = fread(magic, 1, sizeof magic, f);
    fclose(f);
    printf("magic %s -> %zu bytes:", rel, r);
    for (size_t i = 0; i < r; i++) printf(" %02x", magic[i]);
    printf("\n");
}

int main(void) {
    const char *root = getenv("DYLD_ROOT_PATH");
    printf("DYLD_ROOT_PATH=%s\n", root ? root : "(null)");
    if (!root) return 1;
    probe(root, "/usr/lib/libcompression.dylib");
    probe(root, "/usr/lib/libSystem.B.dylib");
    probe(root, "/usr/lib/system/libsystem_c.dylib");
    probe(root, "/System/Library/Caches/com.apple.dyld/dyld_shared_cache_arm64");
    fflush(stdout);
    return 0;
}

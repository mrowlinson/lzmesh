// negctl: sim-side negative-control probe. subcommands:
// dec <alghex> <in> [cap] | enc <alghex> <in> | sdec/senc <alghex>
// dlsym <name> | paldec <in> [cap] (fork-guarded direct pal_decode_buffer)
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
static uint8_t *readfile(const char *p, size_t *L) {
    FILE *f = fopen(p, "rb");
    if (!f) {
        printf("OPEN-FAIL %s\n", p);
        exit(3);
    }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n ? n : 1);
    if (fread(b, 1, n, f) != (size_t)n) exit(3);
    fclose(f);
    *L = n;
    return b;
}
static unsigned hex(const char *s) { return (unsigned)strtoul(s, 0, 0); }
int main(int argc, char **argv) {
    if (argc < 2) {
        printf("usage\n");
        return 2;
    }
    if (!strcmp(argv[1], "dec") && argc >= 4) {
        compression_algorithm a = (compression_algorithm)hex(argv[2]);
        size_t L, cap = argc > 4 ? strtoul(argv[4], 0, 0) : (1 << 22);
        uint8_t *in = readfile(argv[3], &L);
        uint8_t *out = malloc(cap ? cap : 1);
        memset(out, 0xA5, cap ? cap : 1);
        size_t rc = compression_decode_buffer(out, cap, in, L, NULL, a);
        printf("dec alg=0x%x in=%zu cap=%zu rc=%zu\n", hex(argv[2]), L, cap,
               rc);
        if (rc > 0 && rc <= cap) {
            printf("outhead:");
            for (size_t i = 0; i < (rc < 16 ? rc : 16); i++)
                printf(" %02x", out[i]);
            printf("\n");
        }
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc >= 4) {
        compression_algorithm a = (compression_algorithm)hex(argv[2]);
        size_t L;
        uint8_t *in = readfile(argv[3], &L);
        size_t cap = L + (1 << 20);
        uint8_t *out = malloc(cap);
        size_t rc = compression_encode_buffer(out, cap, in, L, NULL, a);
        printf("enc alg=0x%x in=%zu rc=%zu\n", hex(argv[2]), L, rc);
        return 0;
    }
    if ((!strcmp(argv[1], "sdec") || !strcmp(argv[1], "senc")) && argc >= 3) {
        compression_algorithm a = (compression_algorithm)hex(argv[2]);
        size_t rc = !strcmp(argv[1], "sdec")
                        ? compression_decode_scratch_buffer_size(a)
                        : compression_encode_scratch_buffer_size(a);
        printf("%s alg=0x%x rc=%zu\n", argv[1], hex(argv[2]), rc);
        return 0;
    }
    if (!strcmp(argv[1], "dlsym") && argc >= 3) {
        void *p = dlsym(RTLD_DEFAULT, argv[2]);
        printf("dlsym %s -> %s\n", argv[2], p ? "PRESENT" : "NULL");
        return 0;
    }
    if (!strcmp(argv[1], "paldec") && argc >= 3) {
        size_t L, cap = argc > 3 ? strtoul(argv[3], 0, 0) : (1 << 22);
        uint8_t *in = readfile(argv[2], &L);
        int fd[2];
        pipe(fd);
        pid_t c = fork();
        if (c == 0) { // child: resolve + call, report via pipe, _exit
            close(fd[0]);
            Dl_info di;
            typedef size_t (*palfn)(uint8_t *, size_t, const uint8_t *,
                                    size_t, void *, void *);
            palfn fn = 0;
            size_t rc = 0;
            uint8_t head[16];
            memset(head, 0, sizeof head);
            if (dladdr((void *)compression_decode_buffer, &di) && di.dli_fbase)
                fn = (palfn)((uintptr_t)di.dli_fbase + 0x1ac50);
            if (fn) {
                uint8_t *out = malloc(cap ? cap : 1);
                void *scr = malloc(65536);
                memset(out, 0xA5, cap ? cap : 1);
                rc = fn(out, cap, in, L, scr, 0);
                if (rc > 0 && rc <= cap) memcpy(head, out, rc < 16 ? rc : 16);
            }
            dprintf(fd[1], "rc=%zu base=%d ", rc, fn ? 1 : 0);
            for (int i = 0; i < 16; i++) dprintf(fd[1], "%02x", head[i]);
            dprintf(fd[1], "\n");
            _exit(0);
        }
        close(fd[1]);
        char buf[256];
        ssize_t n = read(fd[0], buf, sizeof buf - 1);
        int st = 0;
        waitpid(c, &st, 0);
        if (n > 0) {
            buf[n] = 0;
            printf("paldec in=%zu cap=%zu child:%s", L, cap, buf);
        } else
            printf("paldec in=%zu cap=%zu child:NO-OUTPUT\n", L, cap);
        if (WIFSIGNALED(st)) printf("paldec child SIGNAL=%d\n", WTERMSIG(st));
        else printf("paldec child exit=%d\n", WEXITSTATUS(st));
        return 0;
    }
    if (!strcmp(argv[1], "deccmp") && argc >= 5) {
        compression_algorithm a = (compression_algorithm)hex(argv[2]);
        size_t L, E;
        uint8_t *in = readfile(argv[3], &L);
        uint8_t *exp = readfile(argv[4], &E);
        size_t cap = E + 16;
        uint8_t *out = malloc(cap ? cap : 1);
        size_t rc = compression_decode_buffer(out, cap, in, L, NULL, a);
        int match = (rc == E && (E == 0 || memcmp(out, exp, E) == 0));
        printf("deccmp alg=0x%x in=%zu exprc=%zu rc=%zu %s\n", hex(argv[2]),
               L, E, rc, match ? "MATCH" : "MISMATCH");
        return 0;
    }
    printf("unknown-cmd\n");
    return 2;
}

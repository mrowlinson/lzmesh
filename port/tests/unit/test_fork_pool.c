/* SPDX-License-Identifier: 0BSD */
/*
 * test_fork_pool.c — FORKPOOL: chunked-MT persistent pool is fork-safe.
 *
 * Hazard (perfMT2 finding): the chunked pool (lzmesh_mt_pool in
 * lzmesh_enc.c) is created once per process with real worker
 * threads. fork() copies only the calling thread, so a child of a
 * pool-initialized parent inherited n>0 and possibly-locked pool
 * mutexes with no workers: the first chunked encode in the child
 * waited forever. Fix: pid-guard lazy reinit — the pool records
 * its owner pid; on mismatch the next chunked encode in the new
 * process reinitializes the primitives (memset + init, never
 * locking/destroying the inherited, possibly-locked ones) and
 * respawns workers. Sound because the child is single-threaded at
 * fork return: no live thread in the child holds the old pool.
 *
 * Legs (each child is deadline-guarded by the parent, SIGKILL on
 * expiry, plus an alarm() backstop in the child; a hang is a FAIL,
 * never a stuck suite):
 *   race:   4 threads released together race the virgin pool
 *           init (claim election), then again inside a forked
 *           child (claim steal + spin against the inherited
 *           parent claim); every output byte-identical.
 *   after:  fork after a completed chunked encode; child (and a
 *           grandchild forked inside it) re-encodes byte-identical.
 *   during: fork from main while a helper thread is mid-encode
 *           (pool job_mu held / job in flight in the parent);
 *           child re-encodes byte-identical, parent helper and
 *           parent re-encode still complete byte-identical. x3.
 *
 * Children use only _exit() (no stdio/malloc-lock exposure beyond
 * the library's own allocations, whose locks libc resets at fork);
 * destination buffers are allocated before every fork.
 * Chunked route is forced via the documented test knob
 * LZMESH_MT_CHUNK (bench/test use only) on a 12MiB incompressible
 * input that routes chunked naturally as well. POSIX host gate
 * like test_concurrency.c (fork + pthreads). Exit 0 iff no FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <pthread.h>
#include <stdatomic.h>
#include <time.h>
#include <sys/wait.h>

#include "lzmesh.h"
#include "test_harness.h"

#define NBYTES (12u << 20)
#define ENCCAP (NBYTES + NBYTES / 8u + 4096u)
#define CHILD_DEADLINE_S 10.0
#define DURING_ROUNDS 3

static uint8_t *g_src; /* read-only after setup */
static uint8_t *g_ref; /* parent reference encode, read-only */
static size_t g_reflen;
static uint8_t *g_child_enc; /* preallocated pre-fork; child-owned copy */
static uint8_t *g_helper_enc;
static uint8_t *g_again;

static _Atomic int g_stop;
static _Atomic int g_started;
static _Atomic int g_helper_bad;

#define NRACE 4
static uint8_t *g_race_enc[NRACE]; /* per-racer output, pre-fork alloc */
static _Atomic int g_go;
typedef struct {
    int idx;
    size_t len;
} race_arg_t;

static double now_s(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

static void sleep_ms(long ms)
{
    struct timespec ts;
    ts.tv_sec = ms / 1000;
    ts.tv_nsec = (ms % 1000) * 1000000L;
    nanosleep(&ts, NULL);
}

static void *race_thread(void *arg)
{
    race_arg_t *ra = (race_arg_t *)arg;
    while (!atomic_load(&g_go)) {
        /* tight release so all racers hit pool ensure together */
    }
    ra->len = lzmesh_encode(g_race_enc[ra->idx], ENCCAP, g_src, NBYTES,
                            NULL, 0xE05);
    return NULL;
}

/* Spawn NRACE threads released together; each encodes into its own
 * preallocated buffer. Returns 1 iff every output equals
 * expect[0..expect_len] (expect==NULL: equals racer 0's output;
 * lens_out, when non-NULL, receives each racer's length). Used
 * in-process (virgin race) and in a forked child (reinit race). */
static int run_race(const uint8_t *expect, size_t expect_len,
                    size_t *lens_out)
{
    pthread_t th[NRACE];
    race_arg_t args[NRACE];
    int i, ok = 1;

    atomic_store(&g_go, 0);
    for (i = 0; i < NRACE; i++) {
        args[i].idx = i;
        args[i].len = 0;
        if (pthread_create(&th[i], NULL, race_thread, &args[i]) != 0) {
            int j;
            atomic_store(&g_go, 1); /* release spawned racers */
            for (j = 0; j < i; j++)
                pthread_join(th[j], NULL);
            return 0;
        }
    }
    atomic_store(&g_go, 1);
    for (i = 0; i < NRACE; i++)
        pthread_join(th[i], NULL);
    if (expect == NULL) {
        expect = g_race_enc[0];
        expect_len = args[0].len;
    }
    for (i = 0; i < NRACE; i++) {
        if (lens_out != NULL)
            lens_out[i] = args[i].len;
        if (args[i].len != expect_len
            || memcmp(g_race_enc[i], expect, expect_len) != 0)
            ok = 0;
    }
    return ok;
}

/* Child-side encode check. Never returns; _exit codes: 0 identical,
 * 2 wrong/zero bytes, 3 setup failure. No stdio here.
 * mode 0 = plain re-encode, 1 = + grandchild re-encode,
 * mode 2 = racer-thread reinit race. */
static void child_encode_exit(int mode)
{
    size_t n;
    alarm(15); /* backstop: parent deadline kills first normally */
    if (mode == 2) {
        _exit(run_race(g_ref, g_reflen, NULL) ? 0 : 2);
    }
    n = lzmesh_encode(g_child_enc, ENCCAP, g_src, NBYTES, NULL, 0xE05);
    if (n == 0 || n != g_reflen || memcmp(g_child_enc, g_ref, n) != 0)
        _exit(2);
    if (mode == 1) {
        /* Second pid change inside the child: reinit must repeat. */
        pid_t g = fork();
        if (g == 0) {
            size_t gn;
            alarm(15);
            gn = lzmesh_encode(g_child_enc, ENCCAP, g_src, NBYTES,
                               NULL, 0xE05);
            _exit((gn == g_reflen &&
                   memcmp(g_child_enc, g_ref, gn) == 0) ? 0 : 2);
        }
        if (g < 0)
            _exit(3);
        {
            double t0 = now_s();
            int gst = 0;
            pid_t w;
            do {
                w = waitpid(g, &gst, WNOHANG);
                if (w == g)
                    break;
                if (now_s() - t0 > CHILD_DEADLINE_S)
                    _exit(10);
                sleep_ms(10);
            } while (w == 0);
            if (w < 0 || !WIFEXITED(gst) || WEXITSTATUS(gst) != 0)
                _exit(10);
        }
    }
    _exit(0);
}

/* Parent-side deadline wait. Returns 1 exited (*status set),
 * 0 hung (child SIGKILLed and reaped), -1 wait error. */
static int wait_child(pid_t pid, int *status)
{
    double t0 = now_s();
    for (;;) {
        pid_t r = waitpid(pid, status, WNOHANG);
        if (r == pid)
            return 1;
        if (r < 0)
            return -1;
        if (now_s() - t0 >= CHILD_DEADLINE_S) {
            kill(pid, SIGKILL);
            waitpid(pid, status, 0);
            return 0;
        }
        sleep_ms(10);
    }
}

static void *helper(void *arg)
{
    (void)arg;
    atomic_store(&g_started, 1);
    while (!atomic_load(&g_stop)) {
        size_t n = lzmesh_encode(g_helper_enc, ENCCAP, g_src, NBYTES,
                                 NULL, 0xE05);
        if (n != g_reflen || memcmp(g_helper_enc, g_ref, n) != 0) {
            atomic_store(&g_helper_bad, 1);
            return NULL;
        }
    }
    return NULL;
}

static int parent_reencode_identical(void)
{
    size_t n = lzmesh_encode(g_again, ENCCAP, g_src, NBYTES, NULL,
                             0xE05);
    return n == g_reflen && memcmp(g_again, g_ref, n) == 0;
}

int main(void)
{
    uint32_t rng = 0x9e3779b9u;
    uint8_t *dec;
    size_t i;
    int round;

    /* Force the chunked/pool route at any geometry (documented
     * test/bench knob, read per encode). */
    if (setenv("LZMESH_MT_CHUNK", "524288", 1) != 0) {
        t_fail("setup setenv", "LZMESH_MT_CHUNK setenv failed");
        return 1;
    }
    g_src = malloc(NBYTES);
    g_ref = malloc(ENCCAP);
    g_child_enc = malloc(ENCCAP);
    g_helper_enc = malloc(ENCCAP);
    g_again = malloc(ENCCAP);
    dec = malloc(NBYTES);
    for (i = 0; i < NRACE; i++)
        g_race_enc[i] = malloc(ENCCAP);
    if (!g_src || !g_ref || !g_child_enc || !g_helper_enc || !g_again
        || !dec) {
        t_fail("setup alloc", "malloc failed");
        return 1;
    }
    for (i = 0; i < NRACE; i++) {
        if (!g_race_enc[i]) {
            t_fail("setup alloc", "race buffer malloc failed");
            return 1;
        }
    }
    for (i = 0; i < NBYTES; i++) {
        rng ^= rng << 13;
        rng ^= rng >> 17;
        rng ^= rng << 5;
        g_src[i] = (uint8_t)rng;
    }
    /* Virgin race: 4 threads released together hit first pool
     * creation concurrently (claim election). Racer 0's output
     * seeds the reference for every later leg. */
    {
        size_t lens[NRACE] = { 0 };
        int race_ok = run_race(NULL, 0, lens);
        g_reflen = lens[0];
        if (race_ok && g_reflen != 0) {
            memcpy(g_ref, g_race_enc[0], g_reflen);
            t_pass("virgin pool init race x4 identical");
        } else {
            t_fail("virgin pool init race x4",
                   "racer outputs differ or empty");
            /* Fall back to a direct reference so later legs still
             * exercise meaningful comparisons. */
            g_reflen = lzmesh_encode(g_ref, ENCCAP, g_src, NBYTES,
                                     NULL, 0xE05);
            if (g_reflen == 0) {
                t_fail("setup reference encode", "returned 0");
                return 1;
            }
        }
    }
    if (lzmesh_decode(dec, NBYTES, g_ref, g_reflen, NULL) != NBYTES
        || memcmp(dec, g_src, NBYTES) != 0)
        t_fail("setup reference roundtrip", "decode mismatch");
    else
        t_pass("setup reference roundtrip");

    /* Leg 1: fork AFTER encode (pool idle, n>0 inherited). */
    {
        pid_t pid = fork();
        int status = 0, r;
        char detail[128];
        if (pid == 0)
            child_encode_exit(1);
        if (pid < 0) {
            t_fail("fork-after spawn", "fork failed");
        } else {
            r = wait_child(pid, &status);
            if (r == 0)
                t_fail("fork-after child",
                       "child hung >10s (SIGKILLed) -- pre-fix bug");
            else if (r < 0 || !WIFEXITED(status)
                     || WEXITSTATUS(status) != 0) {
                snprintf(detail, sizeof detail,
                         "child exit/signaled status=%d", status);
                t_fail("fork-after child", detail);
            } else
                t_pass("fork-after child+grandchild identical");
        }
        if (parent_reencode_identical())
            t_pass("fork-after parent re-encode identical");
        else
            t_fail("fork-after parent re-encode",
                   "parent encode differs after fork");
    }

    /* Leg 1b: fork-after, then the CHILD races reinit with 4
     * threads (inherited claim = parent pid: one steals, the
     * rest spin on the same-pid holder). */
    {
        pid_t pid = fork();
        int status = 0, r;
        char detail[128];
        if (pid == 0)
            child_encode_exit(2);
        if (pid < 0) {
            t_fail("fork-child-race spawn", "fork failed");
        } else {
            r = wait_child(pid, &status);
            if (r == 0)
                t_fail("fork-child-race child",
                       "child hung >10s (SIGKILLed) -- pre-fix bug");
            else if (r < 0 || !WIFEXITED(status)
                     || WEXITSTATUS(status) != 0) {
                snprintf(detail, sizeof detail,
                         "child exit/signaled status=%d", status);
                t_fail("fork-child-race child", detail);
            } else
                t_pass("fork-child-race x4 identical");
        }
    }

    /* Leg 2: fork DURING encode (helper thread mid-encode; the
     * child inherits job_mu held and a pool job pointer into the
     * helper's stack frame). Parent must complete unaffected. */
    for (round = 0; round < DURING_ROUNDS; round++) {
        pthread_t th;
        pid_t pid;
        int status = 0, r;
        char name[128], detail[160];
        snprintf(name, sizeof name, "fork-during round %d", round);
        atomic_store(&g_stop, 0);
        atomic_store(&g_started, 0);
        atomic_store(&g_helper_bad, 0);
        if (pthread_create(&th, NULL, helper, NULL) != 0) {
            t_fail(name, "helper spawn failed");
            continue;
        }
        while (!atomic_load(&g_started))
            sleep_ms(1);
        sleep_ms(5); /* helper is inside its first encode by now */
        pid = fork();
        if (pid == 0)
            child_encode_exit(0);
        if (pid < 0) {
            t_fail(name, "fork failed");
            atomic_store(&g_stop, 1);
            pthread_join(th, NULL);
            continue;
        }
        r = wait_child(pid, &status);
        atomic_store(&g_stop, 1);
        pthread_join(th, NULL);
        if (r == 0) {
            snprintf(detail, sizeof detail,
                     "child hung >10s (SIGKILLed) -- pre-fix bug");
            t_fail(name, detail);
        } else if (r < 0 || !WIFEXITED(status)
                   || WEXITSTATUS(status) != 0) {
            snprintf(detail, sizeof detail,
                     "child exit/signaled status=%d", status);
            t_fail(name, detail);
        } else if (atomic_load(&g_helper_bad)) {
            t_fail(name, "helper encode mismatch");
        } else {
            t_pass(name);
        }
        snprintf(name, sizeof name,
                 "fork-during round %d parent completes", round);
        if (!atomic_load(&g_helper_bad)
            && parent_reencode_identical())
            t_pass(name);
        else
            t_fail(name, "parent disturbed by fork-during");
    }

    free(dec);
    printf("---\nfork_pool: pass=%d fail=%d\n", g_pass, g_fail);
    return g_fail != 0;
}


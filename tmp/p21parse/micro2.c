/* micro2.c — P21 table-init microbed, fixed (opaque touch defeats DSE).
 * Arms: memset-big8M | calloc5n | memset-bitmaps5n | combined-parse-mirror.
 * stdout TSV. SPDX-License-Identifier: 0BSD */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static uint64_t now_ns(void)
{
	struct timespec ts;
	clock_gettime(CLOCK_MONOTONIC, &ts);
	return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

static int cmp64(const void *a, const void *b)
{
	uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
	return (x > y) - (x < y);
}

static volatile unsigned vsink = 0;

static void touch(const uint8_t *p, size_t n)
{
	size_t i;
	unsigned a = 0;
	for (i = 0; i < n; i += 4097)
		a += p[i];
	vsink += a;
}

int main(void)
{
	uint64_t b[11];
	int k;
	static uint8_t *big, *small;
	big = malloc(8388608);
	small = malloc(16384);
	/* arm 1: memset big+small (per-call table init) */
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		memset(big, 0xFF, 8388608);
		memset(small, 0xFF, 16384);
		touch(big, 8388608);
		touch(small, 16384);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	printf("micro2\tmemset-8M\tmed_ns=%llu\tmin_ns=%llu\n",
	       (unsigned long long)b[5], (unsigned long long)b[0]);
	/* arm 2: calloc 5n (i5v/i5m/i5ts/ysp) + first-touch write+read */
	for (k = 0; k < 11; k++) {
		uint8_t *v, *m, *t, *y;
		uint64_t t0 = now_ns();
		v = calloc(262144, 1);
		m = calloc(262144, 1);
		t = calloc(262144, 1);
		y = calloc(2 * 262144, 1);
		v[0] = 1;
		m[100] = 1;
		t[200] = 1;
		y[300] = 1;
		touch(v, 262144);
		touch(m, 262144);
		touch(t, 262144);
		touch(y, 2 * 262144);
		free(v);
		free(m);
		free(t);
		free(y);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	printf("micro2\tcalloc5n+touch\tmed_ns=%llu\tmin_ns=%llu\n",
	       (unsigned long long)b[5], (unsigned long long)b[0]);
	printf("micro2\tvsink\t%u\n", vsink);
	return 0;
}

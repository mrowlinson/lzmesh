/* micro.c — P21 table-init + hash-shape microbeds (E2/E5 direct sizing).
 * t_memset: memset 8.4MB + calloc/free 5n (parse-path alloc mirror), 11 iters.
 * t_hash: h1-64bit vs h3-32bit (exact port bodies), interleaved A/B, ns/op.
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

/* exact port bodies (lzmesh_enc.c LZMESH_U2_C1/C3) */
#define C1 0x995D97CB4C1DB100ULL
#define C3 0x3779B100U
static uint32_t h1(uint64_t w, unsigned hb)
{
	return (uint32_t)((w * C1) >> (64u - hb));
}
static uint32_t h3(uint32_t w)
{
	return (w * C3) >> 20u;
}

int main(void)
{
	uint64_t b[11];
	int k, i;
	volatile uint32_t sink = 0;
	/* t_memset: parse-path mirror (L9, n=262144) */
	uint8_t *big = malloc(8388608), *small = malloc(16384);
	for (k = 0; k < 11; k++) {
		uint8_t *v, *m, *t, *y;
		uint64_t t0 = now_ns();
		memset(big, 0xFF, 8388608);
		memset(small, 0xFF, 16384);
		v = calloc(262144, 1);
		m = calloc(262144, 1);
		t = calloc(262144, 1);
		y = calloc(2 * 262144, 1);
		sink += v[0] + m[0] + t[0] + y[0];
		free(v);
		free(m);
		free(t);
		free(y);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	printf("micro\tmemset+calloc5n\t11\tmed_ns=%llu\tmin_ns=%llu\n",
	       (unsigned long long)b[5], (unsigned long long)b[0]);
	/* t_hash: interleave A/B to defeat drift; 2M ops/inner */
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (i = 0; i < 2000000; i++)
			sink += h1((uint64_t)i * 0x9E3779B97F4A7C15ull + sink, 21);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	{
		double h1ns = (double)b[5] / 2000000.0;
		for (k = 0; k < 11; k++) {
			uint64_t t0 = now_ns();
			for (i = 0; i < 2000000; i++)
				sink += h3((uint32_t)i * 0x9E3779B9u + sink);
			b[k] = now_ns() - t0;
		}
		qsort(b, 11, sizeof b[0], cmp64);
		printf("micro\thash-h1-64bit\t11\tns_per_op=%.3f\n", h1ns);
		printf("micro\thash-h3-32bit\t11\tns_per_op=%.3f\n",
		       (double)b[5] / 2000000.0);
	}
	printf("micro\tsink\t%u\n", sink);
	return 0;
}

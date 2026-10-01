/* coldwarm.c — P20 T5: cold (first-call in fresh process) vs warm (11th repeat)
 * encode, text-256k e09, port + oracle in-process. dlopen/libload outside
 * timing; the measured premium is codec+scratch first-touch. Run 5+ fresh
 * procs, report range (B-COLDWARM noisy-box rule).
 * Usage: ./coldwarm <text-256k>; stdout TSV: side first_ns warm_med_ns out
 * SPDX-License-Identifier: 0BSD */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "lzmesh.h"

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

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

int main(int argc, char **argv)
{
	FILE *f;
	uint8_t *src, *dst;
	size_t n, cap, er0 = 0;
	void *pscratch, *oscratch, *h;
	enc_fn oenc;
	sz_fn oesz;
	uint64_t t0, first, rest[10];
	int r;

	if (argc != 2)
		return 2;
	f = fopen(argv[1], "rb");
	if (!f)
		return 1;
	fseek(f, 0, SEEK_END);
	n = (size_t)ftell(f);
	fseek(f, 0, SEEK_SET);
	src = malloc(n);
	dst = malloc(n + 65536);
	if (!src || !dst)
		return 1;
	if (fread(src, 1, n, f) != n)
		return 1;
	fclose(f);
	cap = n + 65536;

	h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	if (!h)
		return 1;
	oenc = (enc_fn)dlsym(h, "compression_encode_buffer");
	oesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	if (!oenc || !oesz)
		return 1;

	/* port: cold first call, then 10 warm */
	pscratch = malloc(lzmesh_encode_scratch_size(0xE09));
	if (!pscratch)
		return 1;
	t0 = now_ns();
	er0 = lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
	first = now_ns() - t0;
	for (r = 0; r < 10; r++) {
		t0 = now_ns();
		lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
		rest[r] = now_ns() - t0;
	}
	qsort(rest, 10, sizeof rest[0], cmp64);
	printf("port\tcold_first=%llu\twarm_med=%llu\tout=%lu\n",
	       (unsigned long long)first, (unsigned long long)rest[5],
	       (unsigned long)er0);
	fflush(stdout);

	/* oracle: cold first call, then 10 warm */
	oscratch = malloc(oesz(0xE09));
	if (!oscratch)
		return 1;
	t0 = now_ns();
	er0 = oenc(dst, cap, src, n, oscratch, 0xE09);
	first = now_ns() - t0;
	for (r = 0; r < 10; r++) {
		t0 = now_ns();
		oenc(dst, cap, src, n, oscratch, 0xE09);
		rest[r] = now_ns() - t0;
	}
	qsort(rest, 10, sizeof rest[0], cmp64);
	printf("orc\tcold_first=%llu\twarm_med=%llu\tout=%lu\n",
	       (unsigned long long)first, (unsigned long long)rest[5],
	       (unsigned long)er0);
	free(src);
	free(dst);
	return 0;
}

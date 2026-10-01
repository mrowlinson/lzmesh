/* shape256.c — P20 bed followup: same-box in-process enc spread, port vs oracle.
 * Inner-loop reps lift degenerate arms off the 1us timer-quantum floor that
 * pins bench -n samples (zeros-enc flat 3048.78 band in n70-port TSVs).
 * Usage: ./shape256 <text> <zeros> <rand> <period64> ; level fixed 0xE09.
 * stdout TSV: side file bytes inner_batches med_ns min_ns out_bytes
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

static uint8_t *readfile(const char *p, size_t *n)
{
	FILE *f = fopen(p, "rb");
	uint8_t *b;
	size_t cap = 1 << 20, len = 0, r;
	if (!f)
		return NULL;
	b = malloc(cap);
	if (!b) {
		fclose(f);
		return NULL;
	}
	while ((r = fread(b + len, 1, cap - len, f)) > 0)
		len += r;
	fclose(f);
	*n = len;
	return b;
}

/* inner reps per class: ~0.5-2s per batch worst case */
static int reps_for(const char *label)
{
	if (strstr(label, "text"))
		return 3;
	if (strstr(label, "ramp"))
		return 3;
	if (strstr(label, "rand"))
		return 3;
	if (strstr(label, "period"))
		return 50;
	return 200; /* zeros */
}

int main(int argc, char **argv)
{
	void *h;
	enc_fn oenc;
	sz_fn oesz;
	int fi;

	if (argc < 2) {
		fprintf(stderr, "usage: %s file...\n", argv[0]);
		return 2;
	}
	h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	if (!h) {
		fprintf(stderr, "dlopen failed\n");
		return 1;
	}
	oenc = (enc_fn)dlsym(h, "compression_encode_buffer");
	oesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	if (!oenc || !oesz) {
		fprintf(stderr, "dlsym failed\n");
		return 1;
	}
	for (fi = 1; fi < argc; fi++) {
		size_t n = 0, cap, er0 = 0;
		uint8_t *src = readfile(argv[fi], &n);
		uint8_t *dst;
		void *pscratch, *oscratch;
		uint64_t b[11];
		int reps, k, r;
		const char *label = strrchr(argv[fi], '/');
		label = label ? label + 1 : argv[fi];
		if (!src || n == 0)
			return 1;
		cap = n + 65536;
		dst = malloc(cap);
		pscratch = malloc(lzmesh_encode_scratch_size(0xE09));
		oscratch = malloc(oesz(0xE09));
		if (!dst || !pscratch || !oscratch)
			return 1;
		reps = reps_for(label);
		/* port arm */
		for (k = 0; k < 2; k++)
			for (r = 0; r < reps; r++)
				er0 = lzmesh_encode(dst, cap, src, n,
						    pscratch, 0xE09);
		for (k = 0; k < 11; k++) {
			uint64_t t0 = now_ns();
			for (r = 0; r < reps; r++)
				lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
			b[k] = now_ns() - t0;
		}
		qsort(b, 11, sizeof b[0], cmp64);
		printf("port\t%s\t%lu\t%dx11\t%llu\t%llu\t%lu\n", label,
		       (unsigned long)n, reps,
		       (unsigned long long)(b[5] / (uint64_t)reps),
		       (unsigned long long)(b[0] / (uint64_t)reps),
		       (unsigned long)er0);
		fflush(stdout);
		/* oracle arm */
		er0 = 0;
		for (k = 0; k < 2; k++)
			for (r = 0; r < reps; r++)
				er0 = oenc(dst, cap, src, n, oscratch, 0xE09);
		for (k = 0; k < 11; k++) {
			uint64_t t0 = now_ns();
			for (r = 0; r < reps; r++)
				oenc(dst, cap, src, n, oscratch, 0xE09);
			b[k] = now_ns() - t0;
		}
		qsort(b, 11, sizeof b[0], cmp64);
		printf("orc\t%s\t%lu\t%dx11\t%llu\t%llu\t%lu\n", label,
		       (unsigned long)n, reps,
		       (unsigned long long)(b[5] / (uint64_t)reps),
		       (unsigned long long)(b[0] / (uint64_t)reps),
		       (unsigned long)er0);
		fflush(stdout);
		free(src);
		free(dst);
		free(pscratch);
		free(oscratch);
	}
	return 0;
}

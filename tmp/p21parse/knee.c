/* knee.c — P21 B-WORKSET-KNEE: in-process port-vs-oracle enc sweep over n.
 * Text prefixes of text-256k.bin (4k..256k) + zeros/rand-256k controls.
 * Inline byte-compare per input (IDENT gate); sizes filed for shape control.
 * Usage: ./knee <text-256k.bin> ; level fixed 0xE09. stdout TSV.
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

/* splitmix64: deterministic rand control (documented, timing + inline gate) */
static uint64_t rng_s = 0x12345u;
static uint64_t rng_next(void)
{
	uint64_t z = (rng_s += 0x9E3779B97F4A7C15ull);
	z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
	z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
	return z ^ (z >> 31);
}

static void one_input(const char *label, const uint8_t *src, size_t n,
		      enc_fn oenc, void *oscratch, void *pscratch,
		      uint8_t *dst, size_t cap, FILE *dumpp, FILE *dumpo)
{
	uint64_t b[11];
	size_t er0 = 0, or0 = 0;
	int reps, k, r;
	if (strstr(label, "zeros"))
		reps = 200;
	else if (n <= 8192)
		reps = 192;
	else if (n <= 32768)
		reps = 48;
	else if (n <= 98304)
		reps = 12;
	else
		reps = 3;
	/* port arm */
	for (k = 0; k < 2; k++)
		for (r = 0; r < reps; r++)
			er0 = lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (r = 0; r < reps; r++)
			lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	{
		uint64_t pmed = b[5] / (uint64_t)reps, pmin = b[0] / (uint64_t)reps;
		/* oracle arm */
		for (k = 0; k < 2; k++)
			for (r = 0; r < reps; r++)
				or0 = oenc(dst, cap, src, n, oscratch, 0xE09);
		for (k = 0; k < 11; k++) {
			uint64_t t0 = now_ns();
			for (r = 0; r < reps; r++)
				oenc(dst, cap, src, n, oscratch, 0xE09);
			b[k] = now_ns() - t0;
		}
		qsort(b, 11, sizeof b[0], cmp64);
		{
			uint64_t omed = b[5] / (uint64_t)reps, omin = b[0] / (uint64_t)reps;
			/* byte gate: re-encode both, compare */
			static uint8_t *d2 = NULL;
			static size_t d2cap = 0;
			size_t pe, oe;
			int ident;
			if (d2cap < cap) {
				free(d2);
				d2 = malloc(cap);
				d2cap = cap;
			}
			pe = lzmesh_encode(dst, cap, src, n, pscratch, 0xE09);
			oe = oenc(d2, cap, src, n, oscratch, 0xE09);
			ident = (pe == oe && memcmp(dst, d2, pe) == 0);
			if (dumpp != NULL && strcmp(label, "text-256k") == 0) {
				fwrite(dst, 1, pe, dumpp);
				fwrite(d2, 1, oe, dumpo);
			}
			printf("knee\t%s\t%lu\t%dx11\t%llu\t%llu\t%llu\t%llu\t%lu\t%lu\t%s\n",
			       label, (unsigned long)n, reps,
			       (unsigned long long)pmed, (unsigned long long)pmin,
			       (unsigned long long)omed, (unsigned long long)omin,
			       (unsigned long)pe, (unsigned long)oe,
			       ident ? "IDENT" : "DIVERGE");
			fflush(stdout);
		}
		(void)er0;
		(void)or0;
	}
}

int main(int argc, char **argv)
{
	void *h;
	enc_fn oenc;
	sz_fn oesz;
	size_t n = 0, cap;
	uint8_t *text, *dst, *zeros, *randb;
	void *pscratch, *oscratch;
	FILE *dp, *dop;
	static const size_t prefs[] = { 4096, 8192, 16384, 32768, 65536,
					98304, 131072, 196608, 262144 };
	size_t i;
	if (argc < 2) {
		fprintf(stderr, "usage: %s text-256k.bin\n", argv[0]);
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
	text = readfile(argv[1], &n);
	if (!text || n < 262144) {
		fprintf(stderr, "need 256k text\n");
		return 1;
	}
	cap = 262144 + 65536;
	dst = malloc(cap);
	zeros = calloc(262144, 1);
	randb = malloc(262144);
	pscratch = malloc(lzmesh_encode_scratch_size(0xE09));
	oscratch = malloc(oesz(0xE09));
	if (!dst || !zeros || !randb || !pscratch || !oscratch)
		return 1;
	for (i = 0; i < 262144 / 8; i++) {
		uint64_t v = rng_next();
		memcpy(randb + 8 * i, &v, 8);
	}
	dp = fopen("knee-text-port.e09", "wb");
	dop = fopen("knee-text-orc.e09", "wb");
	printf("# label n reps port_med_ns port_min_ns orc_med_ns orc_min_ns port_out orc_out ident\n");
	for (i = 0; i < sizeof prefs / sizeof prefs[0]; i++) {
		char lab[32];
		snprintf(lab, sizeof lab, "text-%luk", (unsigned long)prefs[i] / 1024);
		if (prefs[i] == 262144)
			snprintf(lab, sizeof lab, "text-256k");
		one_input(lab, text, prefs[i], oenc, oscratch, pscratch,
			  dst, cap, dp, dop);
	}
	one_input("zeros-256k", zeros, 262144, oenc, oscratch, pscratch,
		  dst, cap, NULL, NULL);
	one_input("rand-256k", randb, 262144, oenc, oscratch, pscratch,
		  dst, cap, NULL, NULL);
	if (dp)
		fclose(dp);
	if (dop)
		fclose(dop);
	free(text);
	return 0;
}

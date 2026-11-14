/* SPDX-License-Identifier: 0BSD */
 /*
  * test_wa_b64_e01.c -- E01 webarchive-like tail: compressible prefix +
  * large pseudorandom tail (base64-blob analog). Regression: take-end
  * tails > 62896 bytes used to emit as one unframable block (probe
  * 64KB-budget / u16-lane failure -> whole-tail STORE, +15KB vs
  * Apple); the split path must COMP them instead.
  *
  * Deterministic (LCG bytes, no external files, no oracle). Asserts
  * encode success + END marker + decoded_size + exact roundtrip +
  * compresses (outlen < n) on every case, plus a regression pin on
  * the 70KB-tail case. Public API only. Exit 0 iff zero FAILs.
  */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

static int g_pass, g_fail;

static void t_pass(const char *name)
{
	g_pass++;
	printf("PASS  %s\n", name);
}

static void t_fail(const char *name, const char *detail)
{
	g_fail++;
	printf("FAIL  %s :: %s\n", name, detail);
}

/* glibc-rand-style LCG; byte per step from bits 16..23. */
static uint32_t g_lcg;

static void lcg_seed(uint32_t s)
{
	g_lcg = s;
}

static uint8_t lcg_next(void)
{
	g_lcg = g_lcg * 1103515245u + 12345u;
	return (uint8_t)((g_lcg >> 16) & 0xFFu);
}

static const char S[] =
	"the quick brown fox jumps over the lazy dog. pack my box. ";

static uint8_t *build_input(size_t pre, size_t tail, int b64alpha,
			    size_t *out_n)
{
	static const char B64[] =
		"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
	size_t n = pre + tail, i;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	for (i = 0; i < pre; i++)
		p[i] = (uint8_t)S[i % (sizeof(S) - 1)];
	lcg_seed(0x12345678u);
	for (i = 0; i < tail; i++) {
		uint8_t v = lcg_next();

		p[pre + i] = b64alpha ? (uint8_t)B64[v & 63] : v;
	}
	*out_n = n;
	return p;
}

static void run_one(size_t tail, int b64alpha, size_t pin)
{
	char name[96], detail[192];
	uint8_t *src, *enc, *dec;
	size_t n, eret, ds, dret, i;
	int ok;

	snprintf(name, sizeof(name), "wa-tail E01 tail=%lu %s",
		 (unsigned long)tail, b64alpha ? "b64" : "bin");
	src = build_input(20000, tail, b64alpha, &n);
	enc = malloc(n + 1024);
	dec = malloc(n + 64);
	if (!src || !enc || !dec) {
		t_fail(name, "oom");
		goto out;
	}
	eret = lzmesh_encode(enc, n + 1024, src, n, NULL, 0xE01);
	printf("INFO  %s :: n=%lu out=%lu\n", name, (unsigned long)n,
	       (unsigned long)eret);
	if (eret == 0 || eret > n + 1024) {
		snprintf(detail, sizeof(detail), "encode returned %lu",
			 (unsigned long)eret);
		t_fail(name, detail);
		goto out;
	}
	if (enc[eret - 1] != 0xFF) {
		t_fail(name, "missing END marker");
		goto out;
	}
	ds = lzmesh_decoded_size(enc, eret);
	if (ds != n) {
		snprintf(detail, sizeof(detail), "decoded_size=%lu want %lu",
			 (unsigned long)ds, (unsigned long)n);
		t_fail(name, detail);
		goto out;
	}
	dret = lzmesh_decode(dec, n + 64, enc, eret, NULL);
	ok = (dret == n);
	for (i = 0; i < n && ok; i++)
		if (dec[i] != src[i])
			ok = 0;
	if (!ok) {
		snprintf(detail, sizeof(detail), "roundtrip dret=%lu",
			 (unsigned long)dret);
		t_fail(name, detail);
		goto out;
	}
	if (eret >= n) {
		snprintf(detail, sizeof(detail), "not compressing: %lu >= %lu",
			 (unsigned long)eret, (unsigned long)n);
		t_fail(name, detail);
		goto out;
	}
	if (pin && eret > pin) {
		snprintf(detail, sizeof(detail),
			 "regression pin: %lu > %lu (tail STORED?)",
			 (unsigned long)eret, (unsigned long)pin);
		t_fail(name, detail);
		goto out;
	}
	t_pass(name);
out:
	free(src);
	free(enc);
	free(dec);
}

int main(void)
{
	/* Below the split edge: single tail block, must COMP via rescue. */
	run_one(60000, 0, 0);
	run_one(62896, 0, 0);
	/* At/past the edge: subdivision fires. Full-range tails are
	 * incompressible, so chunks correctly STORE (roundtrip only);
	 * the b64-alphabet tail is HUF-able: pre-fix the whole tail
	 * STORED (out=70094), post-fix it COMPs (out=52707). */
	run_one(62897, 0, 0);
	run_one(70000, 0, 0);
	run_one(70000, 1, 62000);
	printf("---\nwa-b64-e01: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}

/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa_e05.c -- webarchive E05 (L5 parse) desert-takes regression.
 *
 * L5's skip-walk went permanently take-blind past a 64K+ base64-blob
 * desert (sparse ~1/KB landings never evaluate/insert the plist subs
 * after the blob: only ~120 takes in 100KB of subs, +9-15K vs Apple
 * on 1m/1.5m webarchives). L5 now parses dense past blob-qualified
 * deserts (WA-DESERT3 twin of the L1 WA-DESERT2 arm).
 *
 * Deterministic (xorshift bytes, no external files, no oracle). Asserts
 * encode success + END marker + decoded_size + exact roundtrip on
 * every case, plus regression pins (pre-fix sizes noted; post-fix
 * must come in under pin). Public API only. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Regression pins: pre-fix -> post-fix sizes. Desert300k:
 * 257624 -> 253092. Desert250k: 222113 -> 217794. Pins sit
 * between with >2.1K margin each side.
 * WA6-T40 (exactall-wa6): desert250k pin 219900 -> 220935.
 * Stock port (217794) was SMALLER than Apple via wrong mse
 * T-cuts at tokb>0 blob ends (T-GATE); with the gate, port
 * desert250k-e05 is BYTE-IDENTICAL to oracle (cmp 220935). */
#define PIN_E05_DESERT300K 255300u
#define PIN_E05_DESERT250K 220935u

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

static uint32_t g_xs;

static void xs_seed(uint32_t s)
{
	g_xs = s ? s : 0x9E3779B9u;
}

static uint8_t xs_next(void)
{
	uint32_t x = g_xs;

	x ^= x << 13;
	x ^= x >> 17;
	x ^= x << 5;
	g_xs = x;
	return (uint8_t)((x >> 24) & 0xFFu);
}

static const char B64[] =
	"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";

/* CSS-like rules with varying numbers (take-bearing when parsed). */
static size_t gen_css(uint8_t *p, size_t size, unsigned base, uint32_t seed)
{
	size_t n = 0u;
	unsigned i = 0u;

	xs_seed(seed);
	while (n < size) {
		char line[96];
		int ln = snprintf(line, sizeof(line),
			".c%u{color:#%06x;margin:%dpx;padding:%dpx;font-size:%dpx}\n",
			base + i,
			(unsigned)(xs_next() << 16 | xs_next() << 8 | xs_next()),
			(int)(xs_next() % 48), (int)(xs_next() % 48),
			8 + (int)(xs_next() % 25));
		size_t k;

		if (ln <= 0 || n + (size_t)ln > size)
			break;
		for (k = 0u; k < (size_t)ln; k++)
			p[n + k] = (uint8_t)line[k];
		n += (size_t)ln;
		i++;
	}
	return n;
}

/* Layout: periodic-S prefix + b64 desert + cssA + random bin + cssB. */
static uint8_t *build_input(size_t pre, size_t desert, size_t cssa,
			    size_t rnd, size_t cssb, size_t *out_n)
{
	static const char S[] =
		"the quick brown fox jumps over the lazy dog. pack my box. ";
	size_t n = pre + desert + cssa + rnd + cssb, i, o;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	for (i = 0; i < pre; i++)
		p[i] = (uint8_t)S[i % (sizeof(S) - 1)];
	o = pre;
	xs_seed(0x5EED1234u);
	for (i = 0; i < desert; i++)
		p[o + i] = (uint8_t)B64[xs_next() & 63];
	o += desert;
	o += gen_css(p + o, cssa, 0u, 0xC551F00Du);
	xs_seed(0xB10B5EEDu);
	for (i = 0; i < rnd; i++)
		p[o + i] = xs_next();
	o += rnd;
	o += gen_css(p + o, cssb, 100000u, 0x5AB5EEDu);
	*out_n = o;
	return p;
}

static void run_one(const char *tag, size_t pre, size_t desert,
		    size_t cssa, size_t rnd, size_t cssb, size_t pin)
{
	char name[96], detail[192];
	uint8_t *src, *enc, *dec;
	size_t n, eret, ds, dret, i;
	int ok;

	snprintf(name, sizeof(name), "wa-e05 %s sel=e05", tag);
	src = build_input(pre, desert, cssa, rnd, cssb, &n);
	enc = malloc(n + 1024);
	dec = malloc(n + 64);
	if (!src || !enc || !dec) {
		t_fail(name, "oom");
		goto out;
	}
	eret = lzmesh_encode(enc, n + 1024, src, n, NULL, 0xE05);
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
	if (pin && eret > pin) {
		snprintf(detail, sizeof(detail),
			 "regression pin: %lu > %lu",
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
	/* 1m-tail analog: 300K desert; L5 goes take-blind mid-blob
	 * and stays blind through the subs pre-fix (sparse ~1/KB
	 * landings). Pre 257624 -> post 253092. */
	run_one("desert300k+subs", 20000, 300000, 12288,
		20480, 8192, PIN_E05_DESERT300K);
	/* 250K desert + larger subs. Pre 222113 -> post 217794. */
	run_one("desert250k+subsbig", 20000, 250000, 20480,
		20480, 15360, PIN_E05_DESERT250K);
	printf("---\nwa-e05: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}

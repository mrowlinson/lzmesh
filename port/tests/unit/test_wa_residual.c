/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa_residual.c -- webarchive residual shapes: compressible prefix +
 * long base64-alphabet desert (blob analog) + CSS/random subs analog.
 * Regression: (1) L1 skip-walk went permanently take-blind after a 64K+
 * desert (sparse landings never evaluate/insert the subs: +7K); dense
 * re-parse past deserts restores subs takes. (2) Budget chunkers
 * straddled the blob->subs transition with one mixed HUF table (+4-13K);
 * seas/tails now cut at blob ends first.
 *
 * Deterministic (LCG bytes, no external files, no oracle). Asserts
 * encode success + END marker + decoded_size + exact roundtrip on
 * every case, plus regression pins (pre-fix sizes noted; post-fix
 * must come in under pin). Public API only. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Regression pins: pre-fix -> post-fix sizes. E01-100k: 103923 ->
 * 101155. E05-prose: 134990 -> 132440. E01-200k: 185535 -> 176489.
 * Pins sit between with >1.2K margin each side.
 * WA6-T40 (exactall-wa6): E05-desert pin 133700 -> 134983.
 * Stock port (132440) was SMALLER than Apple via wrong mse
 * T-cuts (T-GATE); with the gate, port desert100k-e05 is
 * BYTE-IDENTICAL to oracle (cmp 134983).
 * WA6-NOBLOB (exactall-wa6): E01-desert pin 102500 -> 104022.
 * With blobPend fire disabled (oracle never blob-end-cuts in
 * the L1 tiled parse), port desert100k-e01 is BYTE-IDENTICAL
 * to oracle (cmp 104022); desert200k-e01 also identical
 * (179501 <= PIN_E01_BIG unchanged). */
#define PIN_E01_DESERT 104022u
#define PIN_E05_DESERT 134983u
#define PIN_E01_BIG 181000u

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

/* xorshift32: blob/rnd bytes need full-period low bits (LCG low bits
 * cycle fast and grow spurious short matches that L5 takes; real
 * base64(random) is take-free). */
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
	/* Top byte: xorshift low bits correlate locally (spurious
	 * small-dist short matches that L5 takes); top bits are
	 * clean, matching take-free base64(random). */
	return (uint8_t)((x >> 24) & 0xFFu);
}

static const char S[] =
	"the quick brown fox jumps over the lazy dog. pack my box. ";

static const char B64[] =
	"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";

/* CSS-like rules with varying numbers (take-bearing when parsed). */
static size_t gen_css(uint8_t *p, size_t size, unsigned base)
{
	size_t n = 0u, i = 0u;

	while (n < size) {
		char line[96];
		int ln = snprintf(line, sizeof(line),
			".c%u{color:#%06x;margin:%dpx;padding:%dpx;font-size:%dpx}\n",
			base + (unsigned)i,
			(unsigned)(lcg_next() << 16 | lcg_next() << 8 | lcg_next()),
			(int)(lcg_next() % 48), (int)(lcg_next() % 48),
			8 + (int)(lcg_next() % 25));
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

static const char *WORDS[] = {
	"the", "quick", "brown", "fox", "jumps", "over", "lazy",
	"dog", "apple", "mesh", "codec", "stream", "block",
	"packet", "server", "client", "cache", "buffer", "window",
	"match", "literal", "token", "distance", "length",
	"entropy", "huffman", "parse", "finder", "battery",
	"oracle", "conformance", "release", "notes", "report",
	"summer", "winter", "river", "mountain", "forest",
	"garden", "window", "candle", "paper", "pencil", "table",
	"chair", "music", "dance", "story", "dream", "light"
};

/* Battery-like HTML prose: sentences in <p> with inline tags. */
static size_t gen_prose(uint8_t *p, size_t size)
{
	size_t n = 0u;
	unsigned uid = 0u;
	const char *hd = "<html><body><article>";
	size_t i;

	for (i = 0; hd[i] && n < size; i++)
		p[n++] = (uint8_t)hd[i];
	while (n < size) {
		char sent[256];
		int sl = 0, j, nw = 5 + (int)(xs_next() % 10);
		char line[320];
		int ln;

		for (j = 0; j < nw && sl < (int)sizeof(sent) - 2; j++) {
			const char *w =
				WORDS[xs_next() % (sizeof(WORDS)
					/ sizeof(WORDS[0]))];
			int k = 0;

			if (j > 0)
				sent[sl++] = ' ';
			if (j == 0 && w[0] >= 'a' && w[0] <= 'z')
				sent[sl++] = (char)(w[0] - 32);
			else
				sent[sl++] = w[0];
			for (k = 1; w[k] && sl < (int)sizeof(sent) - 2; k++)
				sent[sl++] = w[k];
		}
		sent[sl++] = '.';
		sent[sl++] = ' ';
		sent[sl] = 0;
		uid++;
		if ((uid & 3u) == 0u)
			ln = snprintf(line, sizeof(line), "<p><b>%s</b></p>",
				sent);
		else if ((uid & 3u) == 1u)
			ln = snprintf(line, sizeof(line),
				"<p><a href=\"https://example.com/p%u\">%s</a></p>",
				uid, sent);
		else
			ln = snprintf(line, sizeof(line), "<p>%s</p>", sent);
		if (ln <= 0 || n + (size_t)ln > size)
			break;
		for (i = 0u; i < (size_t)ln; i++)
			p[n + i] = (uint8_t)line[i];
		n += (size_t)ln;
	}
	return n;
}

/* Layout: prefix + b64 desert + cssA + random bin + cssB.
 * kind 0 = periodic-S prefix (E01 cases), 1 = html-prose (E05). */
static uint8_t *build_input(int kind, size_t pre, size_t desert,
			    size_t cssa, size_t rnd, size_t cssb,
			    size_t *out_n)
{
	size_t n = pre + desert + cssa + rnd + cssb, i, o;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0x5EED1234u);
	if (kind == 1) {
		o = gen_prose(p, pre);
	} else {
		for (i = 0; i < pre; i++)
			p[i] = (uint8_t)S[i % (sizeof(S) - 1)];
		o = pre;
	}
	for (i = 0; i < desert; i++)
		p[o + i] = (uint8_t)B64[xs_next() & 63];
	o += desert;
	lcg_seed(0xC551F00Du);
	o += gen_css(p + o, cssa, 0u);
	for (i = 0; i < rnd; i++)
		p[o + i] = xs_next();
	o += rnd;
	o += gen_css(p + o, cssb, 100000u);
	*out_n = o;
	return p;
}

static void run_one(const char *tag, int sel, int kind, size_t pre,
		    size_t desert, size_t cssa, size_t rnd, size_t cssb,
		    size_t pin)
{
	char name[96], detail[192];
	uint8_t *src, *enc, *dec;
	size_t n, eret, ds, dret, i;
	int ok;

	snprintf(name, sizeof(name), "wa-resid %s sel=%x", tag, (unsigned)sel);
	src = build_input(kind, pre, desert, cssa, rnd, cssb, &n);
	enc = malloc(n + 1024);
	dec = malloc(n + 64);
	if (!src || !enc || !dec) {
		t_fail(name, "oom");
		goto out;
	}
	eret = lzmesh_encode(enc, n + 1024, src, n, NULL, sel);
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
	/* (B) desert-takes + (A) blob-end cut, E01: 100K desert
	 * blinds the subs (sparse skip landings) and the chunker
	 * straddles blob->subs. Pre 103923 -> post 101155. */
	run_one("desert100k+subs", 0xE01, 0, 20000, 100000, 12288,
		20480, 8192, PIN_E01_DESERT);
	/* (A)-L5 blob-end cut, E05: prose prefix + 100K desert +
	 * rnd + CSS. Mid-sea chunk straddles blob->subs pre-fix.
	 * Pre 134990 -> post 132440. */
	run_one("desert100k+rnd20k+css", 0xE05, 1, 150000, 100000, 0,
		20480, 10240, PIN_E05_DESERT);
	/* 1m/1.5m-tail analog: 200K desert + css/png/css subs.
	 * Pre 185535 -> post 176489. */
	run_one("desert200k+subs", 0xE01, 0, 20000, 200000, 12288,
		20480, 8192, PIN_E01_BIG);
	printf("---\nwa-residual: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}

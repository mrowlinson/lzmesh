/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa104_fix4.c -- 1.0.4 FIX4 mid-desert edge-cut pins.
 *
 * Same straddle waste as FIX3 but the desert is 50-128K: FIX2 needs
 * gap>131072 and FIX3 needs a 128K run, so neither fires and an H3
 * sea-chunk spans the random->structured edge (~1-7KB per edge).
 * FIX4: maximal run of 3+ high 16K samples + 3+ consecutive low
 * samples later => cut at the refined edge (L1/L5, only when fix3
 * finds nothing); fix4-fired inputs also run the FIX2 keep-best
 * fixpoint (T-cut alone leaves L1 ~1KB over), and fix3-fired
 * covered-mid interleaves get keep-best without new cuts. e00/u20
 * and L9 never see these cuts.
 *
 * Pins: (1) fire-fixture size pins at e01/e05 (between pre/post);
 * (2) improvement-fixture pins (base passes, fix betters);
 * (3) fire-fixture whole-vs-64K-windows invariant pins;
 * (4) nofire exact-size pins (WA-tail analog, mixedseg: identical);
 * (5) e00/e09 exact pins on the fire fixture (paths untouched).
 * Deterministic (xorshift bytes, no external files, no oracle).
 * Public API only. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Fire-fixture size pins (n=110000: 50000 random + 60000 html).
 * exactall-wraw re-pin (FIX4/FIX4K cuts off, oracle-cmp): e01
 * port==oracle (63744 <= pin); e05 pin = oracle size 62344
 * (port 62259, bytes differ by L5 residual). */
#define PIN_FIX4_E01 65000u
#define PIN_FIX4_E05 62344u

/* Improvement-fixture pins (n=160000: 100000 random + 60000 html).
 * exactall-wraw: port==oracle byte-identical at e01/e05; pins =
 * oracle sizes. */
#define PIN_IMP_E01 117924u
#define PIN_IMP_E05 115505u

/* Fine-mid fixture pin (n=204000: 3x40000 random + 2x12000 html +
 * 60000 html tail; il632 analog). exactall-wraw: FIX4K cuts off;
 * port==oracle byte-identical at e00 (187783, oracle-cmp). */
#define PIN_FINE_E00 187783u

/* Nofire pins (merged-tree resolution): watail le-pin and mixseg
 * eq-pin re-pinned under PERFRATIO3 (see defines below). */
#define PIN_NF_WATAIL_E05 128468u /* oracle size; PERFRATIO3 gate64 streams unchanged here */
#define PIN_NF_MIXSEG_E05 115455u /* oracle size; PERFRATIO3 gate64 streams unchanged here */

/* e00/L9 pins on the fire fixture. exactall-wraw: e00 port==oracle
 * (pin = oracle 92912); e09 port 62242 vs oracle 62331 -> pin<=
 * oracle via test_pin_le. */
#define PIN_FIRE_E00 92912u
#define PIN_FIRE_E09 62331u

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

static const char *const W[] = {
	"article", "paragraph", "button", "content", "header",
	"footer", "sidebar", "widget", "photo", "caption",
	"text", "link", "menu", "title", "body"
};

static size_t gen_html(uint8_t *p, size_t size, uint32_t seed)
{
	size_t n = 0u;
	unsigned i = 0u;

	xs_seed(seed);
	while (n < size) {
		char line[160];
		int ln;
		size_t k;

		switch (i % 4u) {
		case 0u:
			ln = snprintf(line, sizeof(line),
				      "<div class=\"%s-%u\"><p>%s %s %s %s.</p></div>\n",
				      W[xs_next() % 15u], i,
				      W[xs_next() % 15u], W[xs_next() % 15u],
				      W[xs_next() % 15u], W[xs_next() % 15u]);
			break;
		case 1u:
			ln = snprintf(line, sizeof(line),
				      ".c%u{color:#%06x;margin:%dpx;padding:%dpx}\n",
				      i,
				      (unsigned)(xs_next() << 16 |
						 xs_next() << 8 | xs_next()),
				      (int)(xs_next() % 48),
				      (int)(xs_next() % 48));
			break;
		case 2u:
			ln = snprintf(line, sizeof(line),
				      "function f%u(x){return x*%d+%d;}\n",
				      i, (int)(xs_next() % 97),
				      (int)(xs_next() % 97));
			break;
		default:
			ln = snprintf(line, sizeof(line),
				      "<a href=\"/r%u.html\">%s %s</a>\n",
				      i, W[xs_next() % 15u],
				      W[xs_next() % 15u]);
			break;
		}
		if (ln <= 0 || n + (size_t)ln > size)
			break;
		for (k = 0u; k < (size_t)ln; k++)
			p[n + k] = (uint8_t)line[k];
		n += (size_t)ln;
		i++;
	}
	while (n < size)
		p[n++] = (uint8_t)' ';
	return n;
}

/* Fire fixture: 50K random + 60K html (raw A-family geometry). */
static uint8_t *build_fire(size_t *out_n)
{
	size_t rnd = 50000u, html = 60000u;
	size_t n = rnd + html, i;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0x50A104u);
	for (i = 0u; i < rnd; i++)
		p[i] = xs_next();
	gen_html(p + rnd, html, 0x60B104u);
	*out_n = n;
	return p;
}

/* Improvement fixture: 100K random + 60K html. */
static uint8_t *build_imp(size_t *out_n)
{
	size_t rnd = 100000u, html = 60000u;
	size_t n = rnd + html, i;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0xA00104u);
	for (i = 0u; i < rnd; i++)
		p[i] = xs_next();
	gen_html(p + rnd, html, 0xB00104u);
	*out_n = n;
	return p;
}

/* Fine-mid fixture: 3x40K rnd + 2x12K html mids + 60K html.
 * 16K grid: mids covered (merged run, end-cut only). 4K grid:
 * 3 ends + 2 starts + 48K tail => fires (e00). */
static uint8_t *build_fine(size_t *out_n)
{
	size_t n = 3u * 40000u + 2u * 12000u + 60000u, off = 0u, i, b;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	for (b = 0u; b < 3u; b++) {
		xs_seed(0xF1E04u + b);
		for (i = 0u; i < 40000u; i++)
			p[off + i] = xs_next();
		off += 40000u;
		if (b < 2u) {
			gen_html(p + off, 12000u, 0xF1E14u + b);
			off += 12000u;
		}
	}
	gen_html(p + off, 60000u, 0xF1E24u);
	*out_n = n;
	return p;
}

/* WA-tail analog: 60K rnd + 15K html + 60K rnd + 15K html.
 * Blob runs qualify but followers are 1 low sample (WA-1.5m has
 * 61K png + 15K css): must NOT fire. */
static uint8_t *build_watail(size_t *out_n)
{
	size_t n = 60000u + 15000u + 60000u + 15000u, i;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0x9A71A1u);
	for (i = 0u; i < 60000u; i++)
		p[i] = xs_next();
	gen_html(p + 60000u, 15000u, 0x9A71A2u);
	xs_seed(0x9A71A3u);
	for (i = 0u; i < 60000u; i++)
		p[75000u + i] = xs_next();
	gen_html(p + 135000u, 15000u, 0x9A71A4u);
	*out_n = n;
	return p;
}

/* Mixedseg analog: 6 x alternating 32K textlike / random. High segs
 * are exactly 2 samples: must NOT fire. */
static uint8_t *build_mixseg(size_t *out_n)
{
	size_t nseg = 6u, n = nseg * 32768u, off = 0u, s;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0x0018E6u);
	for (s = 0u; s < nseg; s++) {
		size_t k = 0u;
		if (s % 2u == 0u) {
			while (k < 32768u) {
				char line[80];
				int ln = snprintf(line, sizeof(line),
						  "mesh %s block %u token stream %s\n",
						  W[xs_next() % 15u],
						  (unsigned)(off + k),
						  W[xs_next() % 15u]);
				size_t t;
				if (ln <= 0 || k + (size_t)ln > 32768u)
					break;
				for (t = 0u; t < (size_t)ln; t++)
					p[off + k + t] = (uint8_t)line[t];
				k += (size_t)ln;
			}
			while (k < 32768u)
				p[off + k++] = (uint8_t)' ';
		} else {
			for (k = 0u; k < 32768u; k++)
				p[off + k] = xs_next();
		}
		off += 32768u;
	}
	*out_n = n;
	return p;
}

static size_t do_enc(uint8_t *enc, size_t ecap, const uint8_t *src,
		     size_t n, int level)
{
	return lzmesh_encode(enc, ecap, src, n, NULL, level);
}

static int roundtrip_ok(const uint8_t *src, size_t n, int level,
			size_t *out_size)
{
	uint8_t *enc = malloc(n + 1024u);
	uint8_t *dec = malloc(n + 64u);
	size_t eret, ds, dret, i;
	int ok = 0;

	if (!enc || !dec)
		goto out;
	eret = do_enc(enc, n + 1024u, src, n, level);
	if (eret == 0u || eret > n + 1024u)
		goto out;
	ds = lzmesh_decoded_size(enc, eret);
	if (ds != n)
		goto out;
	dret = lzmesh_decode(dec, n + 64u, enc, eret, NULL);
	if (dret != n)
		goto out;
	for (i = 0u; i < n; i++) {
		if (dec[i] != src[i])
			goto out;
	}
	*out_size = eret;
	ok = 1;
out:
	free(enc);
	free(dec);
	return ok;
}

static void test_pin_le(const uint8_t *src, size_t n, int level,
			const char *tag, size_t pin)
{
	char name[96], detail[192];
	size_t out = 0u;

	snprintf(name, sizeof(name), "fix4 %s pin<=", tag);
	if (!roundtrip_ok(src, n, level, &out)) {
		t_fail(name, "roundtrip failed");
		return;
	}
	printf("INFO  %s :: n=%lu out=%lu pin=%lu\n", name,
	       (unsigned long)n, (unsigned long)out,
	       (unsigned long)pin);
	if (pin == 0u) {
		snprintf(detail, sizeof(detail),
			 "uncalibrated (out=%lu)", (unsigned long)out);
		t_fail(name, detail);
	} else if (out <= pin) {
		t_pass(name);
	} else {
		snprintf(detail, sizeof(detail),
			 "out=%lu exceeds pin=%lu",
			 (unsigned long)out, (unsigned long)pin);
		t_fail(name, detail);
	}
}

static void test_pin_eq(const uint8_t *src, size_t n, int level,
			const char *tag, size_t pin)
{
	char name[96], detail[192];
	size_t out = 0u;

	snprintf(name, sizeof(name), "fix4 %s pin==", tag);
	if (!roundtrip_ok(src, n, level, &out)) {
		t_fail(name, "roundtrip failed");
		return;
	}
	printf("INFO  %s :: n=%lu out=%lu pin=%lu\n", name,
	       (unsigned long)n, (unsigned long)out,
	       (unsigned long)pin);
	if (pin == 0u) {
		snprintf(detail, sizeof(detail),
			 "uncalibrated (out=%lu)", (unsigned long)out);
		t_fail(name, detail);
	} else if (out == pin) {
		t_pass(name);
	} else {
		snprintf(detail, sizeof(detail),
			 "out=%lu differs pin=%lu",
			 (unsigned long)out, (unsigned long)pin);
		t_fail(name, detail);
	}
}

static void test_inv(const uint8_t *src, size_t n, int level,
		     const char *tag)
{
	char name[96], detail[192];
	size_t whole = 0u, ws = 0u, off;

	if (!roundtrip_ok(src, n, level, &whole)) {
		snprintf(name, sizeof(name), "fix4 %s inv", tag);
		t_fail(name, "roundtrip failed");
		return;
	}
	for (off = 0u; off < n; off += 65536u) {
		size_t wn = (n - off > 65536u) ? 65536u : n - off;
		uint8_t *e = malloc(wn + 1024u);
		size_t s;

		if (!e) {
			snprintf(name, sizeof(name), "fix4 %s inv", tag);
			t_fail(name, "oom");
			return;
		}
		s = do_enc(e, wn + 1024u, src + off, wn, level);
		free(e);
		if (s == 0u) {
			snprintf(name, sizeof(name), "fix4 %s inv", tag);
			t_fail(name, "window encode failed");
			return;
		}
		ws += s;
	}
	snprintf(name, sizeof(name), "fix4 %s inv", tag);
	printf("INFO  %s :: whole=%lu wsum=%lu ratio=%.4f\n", name,
	       (unsigned long)whole, (unsigned long)ws,
	       (double)whole / (double)ws);
	if ((double)whole <= (double)ws * 1.01) {
		t_pass(name);
	} else {
		snprintf(detail, sizeof(detail),
			 "whole=%lu > 1.01*wsum=%lu",
			 (unsigned long)whole, (unsigned long)ws);
		t_fail(name, detail);
	}
}

int main(void)
{
	uint8_t *fire, *imp, *watail, *mixseg, *fine;
	size_t nfire, nimp, nwatail, nmixseg, nfine;

	fire = build_fire(&nfire);
	imp = build_imp(&nimp);
	watail = build_watail(&nwatail);
	mixseg = build_mixseg(&nmixseg);
	fine = build_fine(&nfine);
	if (!fire || !imp || !watail || !mixseg || !fine) {
		t_fail("fix4 build", "oom");
		goto out;
	}
	/* Fire pins (<=, calibrated between pre/post). */
	test_pin_le(fire, nfire, 0xE01, "fire-e01", PIN_FIX4_E01);
	test_pin_le(fire, nfire, 0xE05, "fire-e05", PIN_FIX4_E05);
	/* Improvement pins (<=, between pre/post). */
	test_pin_le(imp, nimp, 0xE01, "imp-e01", PIN_IMP_E01);
	test_pin_le(imp, nimp, 0xE05, "imp-e05", PIN_IMP_E05);
	/* Invariant pins on the fire fixture. */
	test_inv(fire, nfire, 0xE01, "fire-e01");
	test_inv(fire, nfire, 0xE05, "fire-e05");
	/* Nofire pins (watail: <= oracle size, bytes differ). */
	test_pin_le(watail, nwatail, 0xE05, "nf-watail-e05",
		    PIN_NF_WATAIL_E05);
	test_pin_eq(mixseg, nmixseg, 0xE05, "nf-mixseg-e05",
		    PIN_NF_MIXSEG_E05);
	/* e00 exact (port==oracle); e09 <= oracle size. */
	test_pin_eq(fire, nfire, 0xE00, "fire-e00", PIN_FIRE_E00);
	test_pin_le(fire, nfire, 0xE09, "fire-e09", PIN_FIRE_E09);
	/* Fine-mid pin (4K grid + starts, e00). */
	test_pin_le(fine, nfine, 0xE00, "fine-e00", PIN_FINE_E00);
out:
	free(fire);
	free(imp);
	free(watail);
	free(mixseg);
	free(fine);
	printf("fix4 pins: %d pass %d fail\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}

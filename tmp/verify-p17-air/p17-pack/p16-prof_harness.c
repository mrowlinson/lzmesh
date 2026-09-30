/*
 * prof_harness.c — p1-profile scratch ONLY (never committed to port/).
 * In-process driver for sampling: hammers lzmesh_encode/decode in a tight
 * loop so `sample(1)` attributes time to codec functions, not stdio.
 *
 * usage:
 *   prof_harness enc <level-hex> <file> <iters>
 *   prof_harness dec <file.enc> <iters>
 *   prof_harness rt  <level-hex> <file>     (1x roundtrip check, exit!=0 on mismatch)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>

#include "lzmesh.h"

static double now_sec(void)
{
	struct timeval tv;
	gettimeofday(&tv, NULL);
	return tv.tv_sec + tv.tv_usec * 1e-6;
}

static uint8_t *read_file(const char *path, size_t *len_out)
{
	FILE *f = fopen(path, "rb");
	uint8_t *buf;
	size_t cap = 1 << 20, len = 0, n;

	if (!f) {
		perror(path);
		return NULL;
	}
	buf = malloc(cap);
	if (!buf) {
		fclose(f);
		return NULL;
	}
	for (;;) {
		if (len == cap) {
			cap *= 2;
			buf = realloc(buf, cap);
			if (!buf) {
				fclose(f);
				return NULL;
			}
		}
		n = fread(buf + len, 1, cap - len, f);
		len += n;
		if (n == 0)
			break;
	}
	fclose(f);
	*len_out = len;
	return buf;
}

static int do_enc(int level, const char *path, long iters)
{
	size_t slen, dcap, out0 = 0;
	uint8_t *src, *dst;
	void *scratch;
	double t0, t1;
	long i;

	src = read_file(path, &slen);
	if (!src)
		return 1;
	dcap = slen * 2 + (1 << 20);
	dst = malloc(dcap);
	scratch = malloc(lzmesh_encode_scratch_size(level));
	if (!dst || !scratch)
		return 1;
	t0 = now_sec();
	for (i = 0; i < iters; i++) {
		size_t o = lzmesh_encode(dst, dcap, src, slen, scratch, level);
		if (o == 0) {
			fprintf(stderr, "encode failed iter %ld\n", i);
			return 1;
		}
		if (i == 0)
			out0 = o;
		else if (o != out0) {
			fprintf(stderr, "nondeterministic encode: %zu vs %zu\n", o, out0);
			return 1;
		}
	}
	t1 = now_sec();
	printf("enc level=0x%x file=%s iters=%ld in=%zu out=%zu secs=%.2f ms_per_op=%.2f MB_s=%.1f\n",
	    level, path, iters, slen, out0, t1 - t0,
	    (t1 - t0) * 1000.0 / iters, (double)slen * iters / (t1 - t0) / 1e6);
	return 0;
}

static int do_dec(const char *path, long iters)
{
	size_t elen, dlen, o0 = 0;
	uint8_t *enc, *dst;
	void *scratch;
	double t0, t1;
	long i;

	enc = read_file(path, &elen);
	if (!enc)
		return 1;
	dlen = lzmesh_decoded_size(enc, elen);
	if (dlen == 0) {
		fprintf(stderr, "decoded_size 0 for %s\n", path);
		return 1;
	}
	dst = malloc(dlen);
	scratch = malloc(lzmesh_decode_scratch_size());
	if (!dst || !scratch)
		return 1;
	t0 = now_sec();
	for (i = 0; i < iters; i++) {
		size_t o = lzmesh_decode(dst, dlen, enc, elen, scratch);
		if (o == 0) {
			fprintf(stderr, "decode failed iter %ld\n", i);
			return 1;
		}
		if (i == 0)
			o0 = o;
		else if (o != o0) {
			fprintf(stderr, "nondeterministic decode\n");
			return 1;
		}
	}
	t1 = now_sec();
	printf("dec file=%s iters=%ld enc=%zu dec=%zu secs=%.2f ms_per_op=%.3f MB_s=%.1f\n",
	    path, iters, elen, o0, t1 - t0,
	    (t1 - t0) * 1000.0 / iters, (double)o0 * iters / (t1 - t0) / 1e6);
	return 0;
}

static int do_rt(int level, const char *path)
{
	size_t slen, dcap, elen, dlen;
	uint8_t *src, *enc, *dst;
	void *escratch, *dscratch;

	src = read_file(path, &slen);
	if (!src)
		return 1;
	dcap = slen * 2 + (1 << 20);
	enc = malloc(dcap);
	escratch = malloc(lzmesh_encode_scratch_size(level));
	elen = lzmesh_encode(enc, dcap, src, slen, escratch, level);
	if (elen == 0) {
		printf("rt %s @0x%x: ENCODE-FAIL\n", path, level);
		return 1;
	}
	dlen = lzmesh_decoded_size(enc, elen);
	dst = malloc(dlen ? dlen : 1);
	dscratch = malloc(lzmesh_decode_scratch_size());
	if (lzmesh_decode(dst, dlen, enc, elen, dscratch) != slen ||
	    memcmp(dst, src, slen) != 0) {
		printf("rt %s @0x%x: MISMATCH (dlen=%zu slen=%zu)\n", path, level, dlen, slen);
		return 1;
	}
	printf("rt %s @0x%x: OK in=%zu enc=%zu\n", path, level, slen, elen);
	return 0;
}

int main(int argc, char **argv)
{
	if (argc < 2) {
		fprintf(stderr, "usage: %s enc|dec|rt ...\n", argv[0]);
		return 2;
	}
	if (!strcmp(argv[1], "enc") && argc == 5)
		return do_enc((int)strtol(argv[2], NULL, 0), argv[3], atol(argv[4]));
	if (!strcmp(argv[1], "dec") && argc == 4)
		return do_dec(argv[2], atol(argv[3]));
	if (!strcmp(argv[1], "rt") && argc == 4)
		return do_rt((int)strtol(argv[2], NULL, 0), argv[3]);
	fprintf(stderr, "usage: %s enc|dec|rt ...\n", argv[0]);
	return 2;
}

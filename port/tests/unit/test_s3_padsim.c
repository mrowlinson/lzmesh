/*
 * test_s3_padsim.c — S3 V-OR padsim pins (LANE-S3, HINT-PADS-R2 sec7).
 *
 * Fire case: s06-n1024-sparse e05 -> 91B oracle-identical (V-OR pads on
 * all 8 lanes; rescore-q slice BYTES-OK 9/9).
 * Fire case: s12-n1024-sparse e05 -> 92B oracle-identical (U4 S3-1
 * lane0 byte-fill; retired S3-era abstain pin, wave-R V1).
 * Public API only. Exit 0 iff zero FAILs.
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

static const char *roots[] = { "tests/unit/vectors/", "vectors/" };

static uint8_t *read_vec(const char *name, size_t *n_out)
{
	unsigned r;
	for (r = 0u; r < 2u; r++) {
		char path[256];
		FILE *f;
		uint8_t *b;
		long n;
		snprintf(path, sizeof path, "%s%s", roots[r], name);
		f = fopen(path, "rb");
		if (f == NULL)
			continue;
		if (fseek(f, 0, SEEK_END) != 0) {
			fclose(f);
			continue;
		}
		n = ftell(f);
		if (n <= 0 || n > 1048576) {
			fclose(f);
			continue;
		}
		rewind(f);
		b = (uint8_t *)malloc((size_t)n);
		if (b == NULL) {
			fclose(f);
			continue;
		}
		if (fread(b, 1, (size_t)n, f) != (size_t)n) {
			free(b);
			fclose(f);
			continue;
		}
		fclose(f);
		*n_out = (size_t)n;
		return b;
	}
	return NULL;
}

/* Oracle bytes for s06-n1024-sparse e05 (91B). */
static const uint8_t s06_want[] = {
	0x01, 0x00, 0x04, 0x00, 0x00, 0x3a, 0x00, 0x50, 0x00, 0x00, 0x97, 0x00,
	0xc4, 0x00, 0xc2, 0x00, 0xc0, 0x00, 0xf1, 0x00, 0x65, 0x00, 0x96, 0x00,
	0x0a, 0x00, 0x46, 0x00, 0xca, 0x00, 0x9e, 0x00, 0x00, 0x1c, 0x00, 0xf7,
	0x00, 0x4c, 0x00, 0x2d, 0x00, 0xa4, 0x00, 0xa1, 0x38, 0x31, 0x4c, 0x46,
	0x0c, 0x03, 0x51, 0x0a, 0x6e, 0x02, 0x93, 0x12, 0x04, 0x37, 0xd9, 0x04,
	0x00, 0x00, 0x02, 0x00, 0x02, 0x02, 0x30, 0x00, 0xe0, 0xa1, 0xe0, 0x02,
	0x70, 0x76, 0x30, 0x19, 0x11, 0x11, 0x01, 0x20, 0x10, 0x00, 0x10, 0x00,
	0x0f, 0x00, 0x22, 0x00, 0x00, 0x00, 0xff
};

/* Oracle bytes for s12-n1024-sparse e05 (92B). U4 fires here (S3-1 lane0
 * byte-fill N1==8 -> S2@N1-2; S3-era abstain pin retired, wave-R V1). */
static const uint8_t s12_want[] = {
	0x01, 0x00, 0x04, 0x00, 0x00, 0x3a, 0x00, 0x51, 0x00, 0x00, 0x1f, 0x00,
	0xa8, 0x00, 0x60, 0x00, 0xab, 0x00, 0x3e, 0x00, 0xd4, 0x00, 0x64, 0x00,
	0xdb, 0x00, 0x11, 0x00, 0x4b, 0x00, 0x3b, 0x00, 0x00, 0x0f, 0x00, 0xdd,
	0x00, 0x35, 0x00, 0x31, 0x00, 0x54, 0x00, 0x20, 0x07, 0x59, 0xcd, 0x07,
	0x4b, 0x27, 0x27, 0x15, 0x02, 0x64, 0x71, 0x26, 0x20, 0x39, 0xd9, 0x04,
	0x00, 0x00, 0x02, 0x00, 0x02, 0x02, 0x62, 0x02, 0x00, 0x60, 0x78, 0x00,
	0xc0, 0x02, 0x76, 0x12, 0x1a, 0x11, 0x11, 0x01, 0x20, 0x10, 0x00, 0x10,
	0x00, 0x0f, 0x00, 0x22, 0x00, 0x00, 0x00, 0xff
};

/* Oracle bytes for s11-n257-sparse e09 (42B). V-CONSUME u21
 * newmatch-veto fires here (junction d102 len58 >= 3 -> u37 owns). */
static const uint8_t s11_want[] = {
	0x01, 0x01, 0x01, 0x00, 0x00, 0x1a, 0x00, 0x1f, 0x00, 0x00, 0xc8, 0x00,
	0x5b, 0x00, 0xce, 0x07, 0x87, 0x87, 0x3f, 0x47, 0x30, 0x03, 0x5b, 0x19,
	0x0f, 0x1d, 0x0d, 0x01, 0x00, 0x00, 0x08, 0x00, 0x02, 0x05, 0x00, 0x05,
	0x00, 0x06, 0x00, 0x01, 0x00, 0xff
};

static void one_case(const char *vec, const uint8_t *want, size_t want_n,
    int level, const char *name)
{
	uint8_t *in;
	size_t in_n = 0u;
	uint8_t *dst;
	uint8_t *scratch;
	size_t cap, ssz, n;
	in = read_vec(vec, &in_n);
	if (in == NULL) {
		t_fail(name, "fixture missing");
		return;
	}
	cap = in_n + 4096u;
	dst = (uint8_t *)malloc(cap);
	ssz = lzmesh_encode_scratch_size(level);
	scratch = (uint8_t *)malloc(ssz != 0u ? ssz : 1u);
	if (dst == NULL || scratch == NULL) {
		t_fail(name, "oom");
		free(in);
		free(dst);
		free(scratch);
		return;
	}
	n = lzmesh_encode(dst, cap, in, in_n, scratch, level);
	if (n != want_n) {
		char d[96];
		snprintf(d, sizeof d, "outlen %lu want %lu",
		    (unsigned long)n, (unsigned long)want_n);
		t_fail(name, d);
	} else if (memcmp(dst, want, want_n) != 0) {
		size_t j = 0u;
		while (j < want_n && dst[j] == want[j])
			j++;
		{
			char d[96];
			snprintf(d, sizeof d, "first diff at byte %lu",
			    (unsigned long)j);
			t_fail(name, d);
		}
	} else {
		t_pass(name);
	}
	free(in);
	free(dst);
	free(scratch);
}

int main(void)
{
	one_case("s3-s06-e05-in.bin", s06_want, sizeof s06_want, 0xe05,
	    "s3 fire s06-e05 oracle-ident 91B");
	one_case("s3-s12-e05-in.bin", s12_want, sizeof s12_want, 0xe05,
	    "s3 fire s12-e05 oracle-ident 92B");
	one_case("vc-s11-e09-in.bin", s11_want, sizeof s11_want, 0xe09,
	    "vc veto s11-e09 oracle-ident 42B");
	printf("---\ns3padsim: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail != 0;
}

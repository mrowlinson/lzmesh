/* R23-MEMO bed C: heap-address-reuse census as interpose DYLIB.
 * Logs (op,rep,addr,size) per malloc/calloc/realloc/free from OTHER images
 * to $CLIMB_ADDR (or stderr). No timing. Static line buffer, direct write().
 * climb_rep set by driver via dlsym (0 = warmup/other). */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>

int climb_rep = 0;

static int cb_fd = -1;

/* Hand-rolled format: no libc calls (snprintf may malloc => recursion). */
static void cb_put(char *b, int *L, unsigned long long v, int base)
{
	char tmp[24];
	int n = 0, i;
	static const char dig[] = "0123456789abcdef";
	if (v == 0)
		tmp[n++] = '0';
	while (v > 0) {
		tmp[n++] = dig[v % (unsigned)base];
		v /= (unsigned)base;
	}
	for (i = n - 1; i >= 0; i--)
		b[(*L)++] = tmp[i];
}

static void cb_log(char op, void *p, size_t n)
{
	char buf[64];
	int L = 0, b = climb_rep;
	if (b < 0 || b > 7)
		b = 0;
	if (cb_fd < 0)
		return;
	buf[L++] = op;
	buf[L++] = ' ';
	cb_put(buf, &L, (unsigned)b, 10);
	buf[L++] = ' ';
	cb_put(buf, &L, (unsigned long long)(uintptr_t)p, 16);
	buf[L++] = ' ';
	cb_put(buf, &L, (unsigned long long)n, 10);
	buf[L++] = '\n';
	(void)write(cb_fd, buf, (size_t)L);
}

void *cb_malloc(size_t n)
{
	void *p = malloc(n);
	cb_log('M', p, n);
	return p;
}

void *cb_calloc(size_t n, size_t s)
{
	void *p = calloc(n, s);
	cb_log('C', p, n * s);
	return p;
}

void *cb_realloc(void *p, size_t n)
{
	void *q = realloc(p, n);
	if (q != p) {
		cb_log('F', p, 0);
		cb_log('R', q, n);
	} else {
		cb_log('R', q, n);
	}
	return q;
}

void cb_free(void *p)
{
	cb_log('F', p, 0);
	free(p);
}

__attribute__((constructor)) static void cb_init(void)
{
	const char *path = getenv("CLIMB_ADDR");
	if (path && *path)
		cb_fd = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
	if (cb_fd < 0)
		cb_fd = 2;
}

__attribute__((destructor)) static void cb_fini(void)
{
	if (cb_fd != 2 && cb_fd >= 0)
		close(cb_fd);
}

#ifdef __APPLE__
#define CB_INTERPOSE(rep, orig) \
	__attribute__((used)) static const void *ca_i_##rep##_t[2] \
	__attribute__((section("__DATA,__interpose"))) = \
	{ (const void *)(unsigned long)&cb_##rep, \
	  (const void *)(unsigned long)&orig }
CB_INTERPOSE(malloc, malloc);
CB_INTERPOSE(calloc, calloc);
CB_INTERPOSE(realloc, realloc);
CB_INTERPOSE(free, free);
#endif

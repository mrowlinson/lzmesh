// dltest.c — try dlopen candidates, report which resolves. black-box only.
#include <dlfcn.h>
#include <stdio.h>
int main(void) {
    const char *cands[] = {
        "/usr/lib/libcompression.dylib",
        "libcompression.dylib",
        "/usr/lib/system/libcompression.dylib",
        NULL };
    for (int i = 0; cands[i]; i++) {
        void *h = dlopen(cands[i], RTLD_NOW);
        printf("dlopen(%s) -> %p %s\n", cands[i], h, h ? "OK" : dlerror());
        if (h) {
            void *e = dlsym(h, "compression_encode_buffer");
            void *d = dlsym(h, "compression_decode_buffer");
            void *es = dlsym(h, "compression_encode_scratch_buffer_size");
            void *ds = dlsym(h, "compression_decode_scratch_buffer_size");
            printf("  enc=%p dec=%p encsz=%p decsz=%p\n", e, d, es, ds);
            // do not dlclose: keep handle
        }
    }
    return 0;
}

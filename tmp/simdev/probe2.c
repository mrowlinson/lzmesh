#include <compression.h>
#include <dlfcn.h>
#include <mach-o/dyld.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

int main(void) {
    /* 1. env seen from inside sim process */
    const char *keys[] = {"DYLD_ROOT_PATH", "DYLD_LIBRARY_PATH",
        "SIMULATOR_RUNTIME_ROOT", "SIMULATOR_DEVICE_UDID",
        "IPHONE_SIMULATOR_ROOT", NULL};
    for (int i = 0; keys[i]; i++) {
        const char *v = getenv(keys[i]);
        printf("env %s=%s\n", keys[i], v ? v : "(null)");
    }
    /* 2. dladdr on a libcompression symbol */
    Dl_info info;
    memset(&info, 0, sizeof info);
    if (dladdr((void *)compression_encode_buffer, &info) && info.dli_fname)
        printf("dladdr compression_encode_buffer -> %s\n", info.dli_fname);
    else
        printf("dladdr compression_encode_buffer -> FAILED\n");
    /* 3. image list equivalent: all loaded images matching compression */
    uint32_t n = _dyld_image_count();
    printf("dyld_image_count=%u\n", n);
    for (uint32_t i = 0; i < n; i++) {
        const char *name = _dyld_get_image_name(i);
        if (name && strstr(name, "ibcompression"))
            printf("dyld_image[%u]=%s\n", i, name);
    }
    /* 4. visibility of /usr/lib path from inside */
    printf("access /usr/lib/libcompression.dylib=%d\n",
        access("/usr/lib/libcompression.dylib", R_OK));
    fflush(stdout);
    return 0;
}

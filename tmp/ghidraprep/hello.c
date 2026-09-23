#include <stdio.h>
#include <stdint.h>

/* Self-built smoke-test Mach-O. No Apple bytes. Provides one __const table
   and two code symbols so the headless pipeline has something to export. */
const uint32_t hello_lut[16] = {
    0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225
};
const char hello_name[] = "hello-smoke";

int hello_add(int a, int b) {
    return a + b + (int)hello_lut[a & 15];
}

void hello_print(void) {
    printf("%s: %d\n", hello_name, hello_add(3, 4));
}

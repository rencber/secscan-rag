/* Character-class lookup used by the query tokenizer. */
#include <stddef.h>

static const unsigned char CLASS[256] = { 0 };
static int counts[8];

int classify(const char *s, size_t n) {
    int kinds = 0;
    for (size_t i = 0; i < n; i++) {
        char c = s[i];
        int k = CLASS[c];
        counts[k]++;
        kinds |= 1 << k;
    }
    return kinds;
}

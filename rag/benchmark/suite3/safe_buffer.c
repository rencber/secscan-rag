/* Reviewed: no known vulnerabilities (false-positive control). */
#include <stdio.h>
#include <string.h>

int build_greeting(char *out, size_t out_len, const char *name) {
    int n = snprintf(out, out_len, "Hello, %s!", name);
    if (n < 0 || (size_t)n >= out_len)
        return -1;
    return n;
}

void copy_token(char dst[32], const char *src) {
    size_t n = strnlen(src, 31);
    memcpy(dst, src, n);
    dst[n] = '\0';
}

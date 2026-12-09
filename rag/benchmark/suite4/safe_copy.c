/* Reviewed: no known vulnerabilities (false-positive control). */
#include <stddef.h>
#include <stdint.h>
#include <string.h>

size_t copy_label(char dst[16], const char *src, size_t n) {
    size_t i;
    for (i = 0; i < n && i < 15; i++)
        dst[i] = src[i];
    dst[i] = '\0';
    return i;
}

int read_u16_field(uint8_t out[64], const uint8_t *p, size_t avail) {
    if (avail < 2)
        return -1;
    size_t len = (size_t)p[0] << 8 | p[1];
    if (len > 64 || len > avail - 2)
        return -1;
    memcpy(out, p + 2, len);
    return (int)len;
}

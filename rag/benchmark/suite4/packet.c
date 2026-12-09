/* Telemetry packet decoder (network input). */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define MAX_NAME 32

struct sample { char name[MAX_NAME]; uint8_t *blob; };

int read_name(struct sample *s, const uint8_t *p, size_t avail) {
    int len = (int8_t)p[0];
    if (len > MAX_NAME || (size_t)len + 1 > avail)
        return -1;
    memcpy(s->name, p + 1, len);
    return len + 1;
}

uint8_t *join_parts(const uint8_t *a, uint32_t alen, const uint8_t *b, uint32_t blen) {
    uint16_t total = alen + blen;
    uint8_t *out = malloc(total);
    if (!out)
        return NULL;
    memcpy(out, a, alen);
    memcpy(out + alen, b, blen);
    return out;
}

void copy_tags(uint8_t tags[8], const uint8_t *p, size_t n) {
    if (n > 8)
        n = 8;
    for (size_t i = 0; i <= n; i++)
        tags[i] = p[i];
}

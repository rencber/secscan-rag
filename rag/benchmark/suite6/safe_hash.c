/* Reviewed: no known vulnerabilities (false-positive control). */
#include <stddef.h>
#include <string.h>

#define BUCKETS 1024

struct entry { char value[256]; };
static struct entry table[BUCKETS];

static unsigned int hash(const char *s) {
    unsigned int h = 5381;
    while (*s)
        h = h * 33u + (unsigned char)*s++;
    return h;
}

int store(const char *key, const char *value, size_t vlen) {
    if (vlen >= sizeof table[0].value)
        return -1;
    struct entry *e = &table[hash(key) % BUCKETS];
    memcpy(e->value, value, vlen);
    e->value[vlen] = '\0';
    return 0;
}

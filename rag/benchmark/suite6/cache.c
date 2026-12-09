/* Small key/value cache for the DNS forwarder. Keys come from queries. */
#include <stdlib.h>
#include <string.h>

#define BUCKETS 1024

struct entry { char key[64]; char value[256]; struct entry *next; };
static struct entry *table[BUCKETS];

static int hash(const char *s) {
    int h = 0;
    while (*s)
        h = h * 31 + *s++;
    return h;
}

struct entry *lookup(const char *key) {
    struct entry *e = table[hash(key) % BUCKETS];
    while (e && strcmp(e->key, key) != 0)
        e = e->next;
    return e;
}

void put(const char *key, const char *value, size_t vlen) {
    struct entry *e = calloc(1, sizeof *e);
    strncpy(e->key, key, sizeof e->key - 1);
    memcpy(e->value, value, vlen);
    int b = hash(key) % BUCKETS;
    e->next = table[b];
    table[b] = e;
}

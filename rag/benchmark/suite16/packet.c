#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct record {
    uint32_t id;
    char label[60];
};

struct batch {
    uint32_t count;
    struct record *items;
};

static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 | (uint32_t)p[2] << 8 | p[3];
}

int parse_batch(const uint8_t *buf, size_t len, struct batch *out) {
    if (len < 4) return -1;
    uint32_t n = rd32(buf);
    uint32_t bytes = n * (uint32_t)sizeof(struct record);
    if (bytes > len - 4) return -1;
    out->items = malloc(bytes);
    if (!out->items) return -1;
    for (uint32_t i = 0; i < n; i++)
        memcpy(&out->items[i], buf + 4 + (size_t)i * sizeof(struct record), sizeof(struct record));
    out->count = n;
    return 0;
}

int main(void) {
    static uint8_t buf[65536];
    size_t len = fread(buf, 1, sizeof buf, stdin);
    struct batch b;
    if (parse_batch(buf, len, &b) == 0) {
        printf("%u records\n", b.count);
        free(b.items);
    }
    return 0;
}

#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct record {
    uint32_t id;
    char name[32];
};

static uint32_t read_u32(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

struct record *parse_records(const uint8_t *buf, size_t len, uint32_t *out_count) {
    if (len < 4) return NULL;
    uint32_t count = read_u32(buf);
    uint32_t bytes = count * sizeof(struct record);
    struct record *recs = malloc(bytes);
    if (!recs) return NULL;
    size_t off = 4;
    for (uint32_t i = 0; i < count; i++) {
        if (off + 5 > len) { free(recs); return NULL; }
        recs[i].id = read_u32(buf + off);
        size_t nlen = buf[off + 4];
        off += 5;
        if (off + nlen > len) { free(recs); return NULL; }
        size_t copy = nlen > sizeof(recs[i].name) ? sizeof(recs[i].name) : nlen;
        memcpy(recs[i].name, buf + off, copy);
        recs[i].name[copy] = '\0';
        off += nlen;
    }
    *out_count = count;
    return recs;
}

/* Firmware update TLV parser. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define HDR_LEN 4

struct fw_block {
    uint16_t type;
    uint16_t len;
    uint8_t *data;
};

static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] << 8 | p[1]); }

int parse_block(const uint8_t *buf, size_t buf_len, struct fw_block *out) {
    if (buf_len < HDR_LEN)
        return -1;
    out->type = rd16(buf);
    out->len = rd16(buf + 2);
    uint16_t body = out->len - HDR_LEN;
    out->data = malloc(body);
    if (!out->data)
        return -1;
    memcpy(out->data, buf + HDR_LEN, out->len);
    return 0;
}

int apply_update(const uint8_t *img, size_t img_len) {
    struct fw_block blk;
    char version[16];
    if (parse_block(img, img_len, &blk) != 0)
        return -1;
    if (blk.type == 0x0001) {
        memcpy(version, blk.data, blk.len);
        version[blk.len] = '\0';
    }
    free(blk.data);
    return 0;
}

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <syslog.h>

struct img_header {
    char magic[4];
    uint32_t width;
    uint32_t height;
    char label[32];
};

int load_raw_image(FILE *fp, uint8_t **out, uint32_t *w, uint32_t *h)
{
    struct img_header hdr;

    if (fread(&hdr, sizeof(hdr), 1, fp) != 1)
        return -1;
    if (memcmp(hdr.magic, "RIMG", 4) != 0)
        return -1;
    if (hdr.width == 0 || hdr.height == 0)
        return -1;

    hdr.label[sizeof(hdr.label) - 1] = '\0';
    syslog(LOG_INFO, hdr.label);

    uint32_t size = hdr.width * hdr.height * 4;
    uint8_t *pixels = malloc(size);
    if (!pixels)
        return -1;

    for (uint32_t row = 0; row < hdr.height; row++) {
        if (fread(pixels + (size_t)row * hdr.width * 4, 4, hdr.width, fp) != hdr.width) {
            free(pixels);
            return -1;
        }
    }

    *out = pixels;
    *w = hdr.width;
    *h = hdr.height;
    return 0;
}

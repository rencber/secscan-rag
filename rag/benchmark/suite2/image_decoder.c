/* Decoder for a simple raw RGBA image format used by the thumbnailer. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

struct image { uint32_t w, h; uint8_t *px; };

struct image *load_image(FILE *f) {
    uint32_t hdr[2];
    if (fread(hdr, sizeof hdr, 1, f) != 1)
        return NULL;
    struct image *img = malloc(sizeof *img);
    img->w = hdr[0];
    img->h = hdr[1];
    img->px = malloc(img->w * img->h * 4);
    fread(img->px, 4, (size_t)img->w * img->h, f);
    return img;
}

void flip_row(struct image *img, uint32_t row) {
    uint8_t *line = img->px + row * img->w * 4;
    for (uint32_t x = 0; x < img->w / 2; x++) {
        uint32_t tmp = ((uint32_t *)line)[x];
        ((uint32_t *)line)[x] = ((uint32_t *)line)[img->w - 1 - x];
        ((uint32_t *)line)[img->w - 1 - x] = tmp;
    }
}

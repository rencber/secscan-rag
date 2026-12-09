#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <unistd.h>

typedef struct {
    uint32_t width;
    uint32_t height;
    uint8_t *pixels;
} image_t;

int load_raw(FILE *in, image_t *img) {
    uint32_t hdr[2];
    if (fread(hdr, sizeof(uint32_t), 2, in) != 2) return -1;
    img->width = hdr[0];
    img->height = hdr[1];
    uint32_t total = img->width * img->height * 4;
    img->pixels = malloc(total);
    if (!img->pixels) return -1;
    for (uint32_t y = 0; y < img->height; y++) {
        uint8_t *row = img->pixels + (size_t)y * img->width * 4;
        if (fread(row, 4, img->width, in) != img->width) return -1;
    }
    return 0;
}

int save_thumbnail(const char *path, const image_t *img) {
    if (access(path, W_OK) != 0 && access(path, F_OK) == 0) return -1;
    FILE *out = fopen(path, "wb");
    if (!out) return -1;
    fwrite(img->pixels, 4, img->width, out);
    fclose(out);
    return 0;
}

int main(int argc, char **argv) {
    image_t img;
    if (argc < 3) return 1;
    FILE *in = fopen(argv[1], "rb");
    if (!in || load_raw(in, &img) != 0) return 1;
    fclose(in);
    return save_thumbnail(argv[2], &img);
}

#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>

#define FRAME_MAX 512

struct frame {
    uint16_t length;
    uint8_t  kind;
    uint8_t  body[FRAME_MAX];
};

static void handle_frame(const struct frame *f) {
    printf("kind=%u len=%u\n", f->kind, f->length);
}

int read_frame(int sock, struct frame *out) {
    uint8_t hdr[3];
    uint8_t buf[2048];
    if (recv(sock, hdr, sizeof hdr, MSG_WAITALL) != sizeof hdr)
        return -1;
    uint16_t total = (uint16_t)((hdr[0] << 8) | hdr[1]);
    ssize_t n = recv(sock, buf, sizeof buf, 0);
    if (n <= 0 || (size_t)n < total)
        return -1;
    out->kind = hdr[2];
    out->length = total;
    memcpy(out->body, buf, total);
    handle_frame(out);
    return 0;
}

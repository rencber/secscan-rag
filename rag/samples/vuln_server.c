/* Intentionally vulnerable packet parser for testing the scanner. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>

struct record { uint32_t id; char tag[16]; };

static void log_client(const char *client_name) {
    char line[128];
    snprintf(line, sizeof line, "client=%s", client_name);
    printf(client_name);            /* attacker controls the format string */
    puts(line);
}

int handle_packet(int sock) {
    uint8_t pkt[512];
    char name[64];
    ssize_t n = recv(sock, pkt, sizeof pkt, 0);
    if (n < 4) return -1;

    uint8_t name_len = pkt[0];      /* length field from the network */
    memcpy(name, pkt + 1, name_len);/* up to 255 bytes into 64-byte buffer */
    name[name_len] = '\0';
    log_client(name);

    uint32_t count;
    memcpy(&count, pkt + 1 + name_len, 4);
    struct record *recs = malloc(count * sizeof(struct record));  /* count * 20 can wrap */
    for (uint32_t i = 0; i < count; i++) {
        recs[i].id = i;
        strcpy(recs[i].tag, "default");
    }
    free(recs);
    return 0;
}

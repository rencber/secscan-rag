#include <stdint.h>
#include <string.h>
#include <unistd.h>
#include <sys/types.h>

#define NAME_MAX_LEN 64

struct session {
    char name[NAME_MAX_LEN];
    uint16_t flags;
    int greeted;
};

int handle_hello(int fd, struct session *s)
{
    uint8_t payload[512];
    ssize_t got = read(fd, payload, sizeof payload);
    if (got < 4)
        return -1;

    int16_t name_len = (int16_t)((payload[0] << 8) | payload[1]);
    uint16_t flags = (uint16_t)((payload[2] << 8) | payload[3]);

    if (name_len >= NAME_MAX_LEN || name_len + 4 > got)
        return -1;

    memcpy(s->name, payload + 4, name_len);
    s->name[name_len] = '\0';
    s->flags = flags;
    s->greeted = 1;

    const char ack[] = "OK\n";
    if (write(fd, ack, sizeof ack - 1) < 0)
        return -1;
    return 0;
}

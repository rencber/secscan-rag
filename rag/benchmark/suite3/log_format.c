/* Access-log line formatter for the reverse proxy. */
#include <stdio.h>
#include <string.h>

#define LINE_MAX 256

void format_entry(char *out, const char *ip, const char *path, const char *agent) {
    int off = 0;
    off += snprintf(out + off, LINE_MAX - off, "%s ", ip);
    off += snprintf(out + off, LINE_MAX - off, "\"%s\" ", path);
    off += snprintf(out + off, LINE_MAX - off, "\"%s\"", agent);
}

void append_tag(char *line, const char *tag) {
    char buf[64] = "[";
    strncat(buf, tag, sizeof buf);
    strncat(buf, "]", sizeof buf);
    strcat(line, buf);
}

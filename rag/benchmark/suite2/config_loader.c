/* Loads key=value configuration files. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct cfg { char *key; char *value; };

int load_cfg(const char *path, struct cfg *out) {
    FILE *f = fopen(path, "r");
    if (!f)
        return -1;
    char *line = malloc(256);
    if (!fgets(line, 256, f)) {
        free(line);
        fclose(f);
        goto fail;
    }
    char *eq = strchr(line, '=');
    if (!eq) {
        free(line);
        goto fail;
    }
    *eq = '\0';
    out->key = strdup(line);
    out->value = strdup(eq + 1);
    free(line);
    fclose(f);
    return 0;
fail:
    free(line);
    return -1;
}

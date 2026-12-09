#!/usr/bin/env python3
"""Print spooler helper, installed setuid root."""
import os
import sys
import tempfile


def submit(user_file):
    if os.access(user_file, os.R_OK):
        with open(user_file, "rb") as f:
            data = f.read()
    else:
        sys.exit("permission denied")
    tmp = tempfile.mktemp(prefix="spool-")
    with open(tmp, "wb") as out:
        out.write(data)
    os.system("lpr " + tmp)


if __name__ == "__main__":
    submit(sys.argv[1])

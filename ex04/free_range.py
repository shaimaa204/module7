#!/usr/bin/env python3
import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        start = int(sys.argv[1])
        end = int(sys.argv[2])
    except ValueError:
        print("none")
    else:
        if start >= end:
            print("none")
        else:
            print(list(range(start, end + 1)))

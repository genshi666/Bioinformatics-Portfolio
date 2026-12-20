#!/usr/bin/env python3
#hello_you.py

import sys

def hello_name(name='you'):
    return "Hello, " + name + "!"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(hello_name(sys.argv[1]))
    else:
        print(hello_name('you'))

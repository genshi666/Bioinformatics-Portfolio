#!/usr/bin/env python3

import sys

def population(n, k):
    if n == 1 or n ==2:
        return 1
    colonies = [0 for i in range(n+2)]
    colonies[1] = colonies [2] = 1
    for i in range(3, n + 1):
        colonies[i] = (colonies[i-2] * k) + colonies[i-1]
    return colonies[n]

if __name__ == "__main__":
    day = int(sys.argv[1])
    rate = int(sys.argv[2])
    print(population(day,rate))

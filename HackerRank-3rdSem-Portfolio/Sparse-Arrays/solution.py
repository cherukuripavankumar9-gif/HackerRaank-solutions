#!/usr/bin/env python3
"""Count how often each query string appears in the input collection."""

import sys
from collections import Counter


def main():
    lines = sys.stdin.buffer.read().decode().splitlines()
    if not lines:
        return

    string_count = int(lines[0])
    strings = lines[1:1 + string_count]
    query_count = int(lines[1 + string_count])
    queries = lines[2 + string_count:2 + string_count + query_count]
    frequencies = Counter(strings)

    # Report each query's frequency, preserving the original query order.
    sys.stdout.write("\n".join(str(frequencies[query]) for query in queries))
    if queries:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()

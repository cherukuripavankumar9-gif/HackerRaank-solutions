#!/usr/bin/env python3
"""Compute the absolute difference between a square matrix's diagonals."""

import sys


def main():
    first_line = sys.stdin.buffer.readline().split()
    if not first_line:
        return

    size = int(first_line[0])
    primary_diagonal = 0
    secondary_diagonal = 0

    # Read one row at a time and accumulate both diagonal totals.
    for row_index in range(size):
        row = list(map(int, sys.stdin.buffer.readline().split()))
        primary_diagonal += row[row_index]
        secondary_diagonal += row[size - row_index - 1]

    print(abs(primary_diagonal - secondary_diagonal))


if __name__ == "__main__":
    main()

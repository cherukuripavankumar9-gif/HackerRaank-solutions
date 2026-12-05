#!/usr/bin/env python3
"""Compare two three-element score lists and award points."""

import sys


def main():
    lines = sys.stdin.buffer.read().split()
    if not lines:
        return

    alice = list(map(int, lines[:3]))
    bob = list(map(int, lines[3:6]))
    alice_points = 0
    bob_points = 0

    # Award one point to the participant with the higher score at each position.
    for alice_score, bob_score in zip(alice, bob):
        if alice_score > bob_score:
            alice_points += 1
        elif alice_score < bob_score:
            bob_points += 1

    print(alice_points, bob_points)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Process Dynamic Array queries and print each type-2 answer."""

import sys


def main():
    input_values = list(map(int, sys.stdin.buffer.read().split()))
    if not input_values:
        return

    sequence_count, query_count = input_values[0], input_values[1]
    sequences = [[] for _ in range(sequence_count)]
    last_answer = 0
    answers = []
    position = 2

    # Apply each query using the sequence index defined by the XOR rule.
    for _ in range(query_count):
        query_type, x, y = input_values[position:position + 3]
        position += 3
        sequence_index = (x ^ last_answer) % sequence_count

        if query_type == 1:
            sequences[sequence_index].append(y)
        else:
            last_answer = sequences[sequence_index][y % len(sequences[sequence_index])]
            answers.append(last_answer)

    sys.stdout.write("\n".join(map(str, answers)))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()

# Dynamic Array

## Problem Description

Maintain `n` initially empty sequences and process two query types. Type 1 appends a value to a selected sequence. Type 2 retrieves a value using an index derived from the query and the most recent answer, then updates that answer.

## Approach

Store the sequences in a list of lists. For each query, compute `idx = (x XOR lastAnswer) % n`. A type-1 query appends `y` to that sequence. A type-2 query reads the element at `y % sequenceLength`, updates `lastAnswer`, and records it for output.

## Complexity Analysis

- Time Complexity: O(q), where `q` is the number of queries; each operation is amortized O(1).
- Space Complexity: O(n + q), for the sequence collection and stored values/answers.

## Key Learning

Dynamic collections, modulo indexing, and XOR can be combined to implement state-dependent query operations.

## Submission Evidence

Accepted on HackerRank. See the [submission screenshot](screenshots/DynamicArray.png).

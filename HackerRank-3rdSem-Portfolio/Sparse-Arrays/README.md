# Sparse Arrays

## Problem Description

Given a collection of strings and a list of query strings, report how many times each query occurs in the collection.

## Approach

Build a frequency map of the input strings with `collections.Counter`. Look up each query in order and print its count; absent strings naturally have a count of zero.

## Complexity Analysis

- Time Complexity: O(s + q), where `s` is the number of input strings and `q` is the number of queries, on average.
- Space Complexity: O(s + q), including the frequency map and parsed input.

## Key Learning

A hash-based frequency map makes repeated string-count queries efficient while preserving the requested query order.

## Submission Evidence

Accepted on HackerRank. See the [submission screenshot](screenshots/SparseArrays.png).

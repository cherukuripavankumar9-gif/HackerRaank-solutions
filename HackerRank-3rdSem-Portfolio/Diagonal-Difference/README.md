# Diagonal Difference

## Problem Description

Given a square matrix, calculate the absolute difference between the sum of its primary diagonal (top-left to bottom-right) and the sum of its secondary diagonal (top-right to bottom-left).

## Approach

Read each row once. For row index `i`, add the element at column `i` to the primary diagonal and the element at column `n - i - 1` to the secondary diagonal. Print the absolute difference between the two totals.

## Complexity Analysis

- Time Complexity: O(n²), for reading all `n × n` matrix elements.
- Space Complexity: O(n), for the current row.

## Key Learning

Diagonal indices can be derived directly from a row index, allowing the matrix to be processed without retaining all its rows.

## Submission Evidence

Accepted on HackerRank. See the [submission screenshot](screenshots/DiagonalDiff.png).

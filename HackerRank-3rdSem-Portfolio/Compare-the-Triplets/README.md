# Compare the Triplets

## Problem Description

Compare Alice's and Bob's three ratings position by position. Award one point to the participant with the higher rating; equal ratings award no points. Output both totals.

## Approach

Read the two lists of ratings and compare corresponding values in a single pass. Increment Alice's or Bob's score only when that participant's value is larger, then print the two totals.

## Complexity Analysis

- Time Complexity: O(n), where `n` is the number of score pairs (three in this problem).
- Space Complexity: O(1) auxiliary space, excluding the input values.

## Key Learning

Pairwise iteration and conditional updates provide a direct way to compare corresponding values and accumulate independent scores.

## Submission Evidence

Accepted on HackerRank. See the [submission screenshot](screenshots/Comparetriplets.png).

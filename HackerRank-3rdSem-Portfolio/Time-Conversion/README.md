# Time Conversion

## Problem Description

Convert a time string in 12-hour AM/PM notation to 24-hour notation. The output contains hours, minutes, and seconds and does not include an AM/PM suffix.

## Approach

Parse the input using Python's `datetime.strptime` with the `%I:%M:%S%p` format, then format the parsed time with `%H:%M:%S`. This handles both AM and PM boundaries, including midnight and noon.

## Complexity Analysis

- Time Complexity: O(1), because the input has a fixed time-string format.
- Space Complexity: O(1).

## Key Learning

Python's standard `datetime` format directives provide a concise way to parse and correctly convert 12-hour time notation.

## Submission Evidence

Accepted on HackerRank. See the [submission screenshot](screenshots/timeconversion.png).

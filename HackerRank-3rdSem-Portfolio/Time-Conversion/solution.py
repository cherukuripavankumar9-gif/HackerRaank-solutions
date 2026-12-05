#!/usr/bin/env python3
"""Convert a 12-hour clock time to 24-hour notation."""

import sys
from datetime import datetime


def main():
    time_text = sys.stdin.readline().strip()
    if not time_text:
        return

    # Parse the AM/PM marker and format the same instant in 24-hour notation.
    converted_time = datetime.strptime(time_text, "%I:%M:%S%p").strftime("%H:%M:%S")
    print(converted_time)


if __name__ == "__main__":
    main()

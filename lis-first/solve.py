#!/usr/bin/env python3

def solve() -> None:
    """
    Find the Longest Increasing Subsequence (LIS) where the INDICES
    (not values) form the lexicographically smallest sequence.

    Input: Space-separated integers on a single line
    Output: Space-separated values of the LIS with smallest indices
    """

    # Read space-separated integers
    line = input().strip()
    arr = list(map(int, line.split()))

    # TODO: Implement algorithm to find LIS with lexicographically smallest indices
    # This problem requires finding the LIS, and if there are multiple LIS of the same length,
    # choose the one with lexicographically smallest indices (i.e., prefer earlier positions)

    # Placeholder: Return empty list
    result = []

    # Output result as space-separated values
    print(' '.join(map(str, result)))


if __name__ == "__main__":
    solve()

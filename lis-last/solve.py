import sys

def solve():
    # Read space-separated integers from stdin
    data = sys.stdin.read().strip().split()
    if not data:
        return

    nums = list(map(int, data))

    # TODO: Implement LIS algorithm that prefers later indices
    # when multiple LIS of same length exist

    # Placeholder: just output the first element
    # This needs to be replaced with the actual implementation
    result = [nums[0]]

    # Output result as space-separated values
    print(' '.join(map(str, result)))

if __name__ == '__main__':
    solve()

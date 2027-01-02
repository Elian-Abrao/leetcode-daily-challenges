from collections import deque


class Solution:
    def constrainedSubsetSum(self, nums: list[int], k: int) -> int:
        # dp[i] is the maximum valid subsequence sum ending at index i.
        # We only need the maximum dp value among the previous k indices,
        # so a monotonic deque gives O(1) amortized access and insertion.
        max_queue = deque()  # Pairs of (index, dp_value), values strictly decreasing.

        # The subsequence must be non-empty, so track the best sum seen so far.
        best_sum = nums[0]

        for i, value in enumerate(nums):
            # Remove indices that are no longer within distance k.
            while max_queue and max_queue[0][0] < i - k:
                max_queue.popleft()

            # Starting a new subsequence at i is equivalent to adding zero
            # from the previous state; negative prior sums should never be used.
            previous_best = max_queue[0][1] if max_queue else 0
            current = value + max(0, previous_best)

            best_sum = max(best_sum, current)

            # Maintain decreasing values. For equal values, keeping the newer
            # index is always at least as useful because it expires later.
            while max_queue and max_queue[-1][1] <= current:
                max_queue.pop()

            max_queue.append((i, current))

        return best_sum
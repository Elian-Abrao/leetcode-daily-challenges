from __future__ import annotations

class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        n = len(nums)
        # Prefix sum for O(1) average calculation of any subarray.
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        # avg[i][j] = average of nums[i:j] (i inclusive, j exclusive)
        avg = [[0.0] * (n + 1) for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n + 1):
                avg[i][j] = (prefix[j] - prefix[i]) / (j - i)

        # dp[j][p] = max score partitioning first j elements (nums[0:j]) into p subarrays.
        # We only need the previous column to save space.
        # Initialize with a single group (p = 1).
        prev = [0.0] * (n + 1)
        for j in range(1, n + 1):
            prev[j] = avg[0][j]

        # Build up from 2 groups to at most k groups.
        for groups in range(2, k + 1):
            curr = [0.0] * (n + 1)
            # We need at least 'groups' elements to form 'groups' non-empty subarrays.
            for j in range(groups, n + 1):
                best = 0.0
                # Try the last subarray from i to j (i is the start of the last segment).
                for i in range(groups - 1, j):
                    best = max(best, prev[i] + avg[i][j])
                curr[j] = best
            prev = curr

        # Result: maximum score using at most k subarrays over the whole array.
        return prev[n]
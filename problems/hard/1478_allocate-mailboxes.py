from __future__ import annotations

class Solution:
    def minDistance(self, houses: list[int], k: int) -> int:
        """
        Returns the minimal total distance when placing k mailboxes on the street
        such that each house is served by its nearest mailbox.
        Houses are given as an unsorted list of unique positions.
        """
        n = len(houses)
        # Sort houses to make groups contiguous in sorted order
        houses.sort()

        # Precompute cost[i][j] = minimal total absolute distance when
        # one mailbox serves houses from index i to index j (inclusive).
        # The optimal mailbox location for a contiguous sorted segment
        # is the median house in that segment.
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                median_idx = (i + j) // 2
                median = houses[median_idx]
                # Sum absolute differences to the median
                total = 0
                for t in range(i, j + 1):
                    total += abs(houses[t] - median)
                cost[i][j] = total

        # DP: dp[m][i] = min cost to serve first i houses (0..i-1) with m mailboxes
        # Use large sentinel for infinity
        INF = 10 ** 9
        dp = [[INF] * (n + 1) for _ in range(k + 1)]
        # Base: 0 mailboxes, 0 houses -> cost 0
        dp[0][0] = 0

        for m in range(1, k + 1):
            # Need at least m houses to place m mailboxes (one per house)
            for i in range(m, n + 1):
                # Try to make the last mailbox serve houses from j to i-1
                # The previous m-1 mailboxes serve first j houses.
                best = INF
                # j ranges from m-1 to i-1 inclusive
                for j in range(m - 1, i):
                    # cost[j][i-1] is cost for houses indices j..i-1
                    candidate = dp[m - 1][j] + cost[j][i - 1]
                    if candidate < best:
                        best = candidate
                dp[m][i] = best

        return dp[k][n]
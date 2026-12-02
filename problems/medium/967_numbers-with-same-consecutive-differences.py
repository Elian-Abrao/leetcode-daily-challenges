from __future__ import annotations

class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        """
        Returns all n-digit integers where every two consecutive digits 
        differ by exactly k. No leading zeros allowed.
        Uses iterative BFS-like building from digit 1 to n.
        """
        # Special case: n == 1 would be 0-9, but constraints say n >= 2
        # so we don't need to handle it.

        # Start building numbers from the first digit (1-9)
        result = list(range(1, 10))  # first-digit candidates

        # Build remaining n-1 digits iteratively
        for _ in range(n - 1):
            next_level = []
            for num in result:
                last_digit = num % 10

                # Option 1: add k if within [0,9]
                if last_digit + k <= 9:
                    next_level.append(num * 10 + (last_digit + k))

                # Option 2: subtract k if within [0,9] and k != 0 to avoid duplicates
                if k != 0 and last_digit - k >= 0:
                    next_level.append(num * 10 + (last_digit - k))

            result = next_level

        return result
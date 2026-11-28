from __future__ import annotations

class Solution:
    def numDupDigitsAtMostN(self, n: int) -> int:
        # Count of numbers with all distinct digits in [0, n], then subtract from n.
        # We'll count numbers with distinct digits >0, and later exclude 0.
        s = str(n)
        k = len(s)

        # Precompute factorials up to 10 (since at most 10 digits 0-9).
        fact = [1] * 11
        for i in range(1, 11):
            fact[i] = fact[i - 1] * i

        def perm(n: int, r: int) -> int:
            """Number of ways to choose and arrange r items from n distinct items."""
            if r > n:
                return 0
            # P(n, r) = n! / (n-r)!
            return fact[n] // fact[n - r]

        # 1) Count numbers with distinct digits and length < k
        total_distinct = 0
        for length in range(1, k):
            # First digit: 1-9 (9 choices)
            # Remaining length-1 digits: choose and arrange from 9 remaining digits (0-9 except first)
            total_distinct += 9 * perm(9, length - 1)

        # 2) Count numbers with length == k and all distinct digits, ≤ n
        # Use a bitmask of used digits (0-9).
        used = 0
        for i, ch in enumerate(s):
            digit = int(ch)
            # Try placing a digit smaller than current digit and not used
            start = 1 if i == 0 else 0  # first digit cannot be 0
            for d in range(start, digit):
                if not (used >> d) & 1:
                    # Place d here; remaining positions can be any unused digits (including 0)
                    # Number of unused digits after placing d: 10 - popcount(used) - 1
                    remaining = k - i - 1
                    avail = 10 - (used.bit_count()) - 1
                    total_distinct += perm(avail, remaining)

            # If current digit itself is already used, no further prefixes can be completed
            if (used >> digit) & 1:
                break
            # Mark current digit as used
            used |= 1 << digit

            # If we successfully processed all digits without break, n itself has distinct digits
            if i == k - 1:
                total_distinct += 1  # count n itself

        # Total numbers in [1, n] with distinct digits
        # (total_distinct already excludes 0 because we never counted 0)
        return n - total_distinct
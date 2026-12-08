from functools import lru_cache

class Solution:
    def leastOpsExpressTarget(self, x: int, target: int) -> int:
        # convert target to base-x digits (least significant first)
        digits = []
        while target > 0:
            digits.append(target % x)
            target //= x
        n = len(digits)

        @lru_cache(maxsize=None)
        def dfs(pos: int, carry: int) -> int:
            """return minimal total cost (Σ i·|coeff|) for positions >= pos,
               with given incoming carry (0 or 1) from lower positions."""
            if pos == n:
                # no more original digits, just the remaining carry
                return carry * pos

            d = digits[pos]
            cur = d + carry         # effective digit after considering lower borrow
            best = 10**9

            # option 1: use cur as coefficient (non-negative, < x)
            if cur < x:
                cost = (2 * cur if pos == 0 else pos * cur)
                best = min(best, cost + dfs(pos + 1, 0))

            # option 2: borrow from next digit, coefficient = cur - x (negative)
            if cur > 0:
                cost = (2 * (x - cur) if pos == 0 else pos * (x - cur))
                best = min(best, cost + dfs(pos + 1, 1))

            return best

        total = dfs(0, 0)
        # total cost = Σ i·|coeff| - 1
        return total - 1
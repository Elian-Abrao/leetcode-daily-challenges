from __future__ import annotations
from typing import List

class Solution:
    def flipgame(self, fronts: List[int], backs: List[int]) -> int:
        """
        Returns the minimum good integer that can appear facing down
        after flipping any subset of cards. If none exists, returns 0.
        """
        # A number cannot be good if it appears on both sides of a single card,
        # because that card will always show that number face-up.
        bad: set[int] = set()
        for f, b in zip(fronts, backs):
            if f == b:
                bad.add(f)

        # Collect all numbers that appear on at least one card.
        all_numbers: set[int] = set(fronts) | set(backs)

        # Find the smallest number that is not "bad".
        # Since all numbers are positive, we start from a large sentinel.
        ans = 0  # default if no good integer found
        # Iterate over all_numbers – O(n) since size ≤ 2n
        for num in all_numbers:
            if num not in bad:
                if ans == 0 or num < ans:
                    ans = num
        return ans
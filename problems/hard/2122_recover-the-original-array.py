from collections import Counter

class Solution:
    def recoverArray(self, nums: list[int]) -> list[int]:
        # The smallest element must belong to 'lower'.
        nums.sort()
        n = len(nums) // 2
        total_freq = Counter(nums)
        distinct = sorted(total_freq.keys())
        tried_k = set()

        # Try every possible higher partner for the smallest element.
        for i in range(1, len(nums)):
            diff = nums[i] - nums[0]
            # k must be positive integer → diff > 0 and even.
            if diff <= 0 or diff % 2 != 0:
                continue
            k = diff // 2
            if k in tried_k:
                continue
            tried_k.add(k)

            offset = 2 * k
            freq = total_freq.copy()          # work on a copy
            arr = []
            ok = True

            # Greedy matching: process numbers from small to large.
            for x in distinct:
                cnt = freq[x]
                if cnt == 0:
                    continue
                # All remaining copies of x must act as lower values.
                need = cnt
                y = x + offset
                if freq[y] < need:
                    ok = False
                    break
                # Record the original array elements (x + k).
                arr.extend([x + k] * need)
                # Consume the paired higher copies.
                freq[y] -= need

            if ok and len(arr) == n:
                return arr

        # The problem guarantees that a solution exists.
        return []
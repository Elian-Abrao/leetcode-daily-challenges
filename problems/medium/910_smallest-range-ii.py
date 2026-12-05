class Solution:
    def smallestRangeII(self, nums: list[int], k: int) -> int:
        # If only one element, the range is always 0.
        if len(nums) <= 1:
            return 0

        # Sorting helps us reason about the optimal split point.
        nums.sort()
        n = len(nums)

        # Baseline: apply +k to all or -k to all (both give original range).
        # This covers the case where we don't mix signs.
        best = nums[-1] - nums[0]

        # Try every split point i (0 <= i < n-1):
        # - For indices <= i, add k.
        # - For indices > i, subtract k.
        # The resulting array's min will be either the smallest +k (nums[0]+k)
        #   or the smallest -k (nums[i+1]-k).
        # Similarly the max will be either the largest +k (nums[i]+k)
        #   or the largest -k (nums[-1]-k).
        for i in range(n - 1):
            candidate_min = min(nums[0] + k, nums[i + 1] - k)
            candidate_max = max(nums[i] + k, nums[-1] - k)
            best = min(best, candidate_max - candidate_min)

        return best
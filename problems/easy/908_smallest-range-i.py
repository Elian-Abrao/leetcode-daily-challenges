class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        min_val = min(nums)
        max_val = max(nums)
        reduced_range = (max_val - k) - (min_val + k)
        return max(0, reduced_range)
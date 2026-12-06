class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        """
        Find maximum width ramp (i, j) where i < j and nums[i] <= nums[j].
        Uses monotonic decreasing stack for O(n) time.
        """
        n = len(nums)
        # Build stack of indices with strictly decreasing values.
        # This ensures we have potential left candidates that are minimal.
        stack = []
        for i in range(n):
            if not stack or nums[i] < nums[stack[-1]]:
                stack.append(i)
        
        max_width = 0
        # Scan from right to left; for each j, find smallest i with nums[i] <= nums[j].
        # Since we want max j-i, we pop while condition holds to get smallest i.
        for j in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[j]:
                i = stack.pop()
                max_width = max(max_width, j - i)
            # Early exit: if stack is empty, all possible left candidates exhausted.
            if not stack:
                break
        
        return max_width
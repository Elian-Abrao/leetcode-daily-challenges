class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        """
        Rearranges nums so that all even integers appear first, followed by
        all odd integers. The order within each parity group does not matter.
        This is done in-place using two pointers to minimise space usage.
        """
        left = 0                   # pointer for potential even position
        right = len(nums) - 1      # pointer for potential odd position

        while left < right:
            # Advance left while it already points to an even element
            while left < right and nums[left] % 2 == 0:
                left += 1

            # Advance right while it already points to an odd element
            while left < right and nums[right] % 2 == 1:
                right -= 1

            # At this point either left == right (finished) or we have a
            # left odd & right even pair that must be swapped.
            if left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        return nums
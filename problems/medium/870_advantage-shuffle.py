class Solution:
    def advantageCount(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums1)
        result = [0] * n
        nums1.sort()
        indexed_nums2 = [(nums2[i], i) for i in range(n)]
        indexed_nums2.sort()
        left, right = 0, n - 1
        # iterate from largest nums2 to smallest
        for val, idx in reversed(indexed_nums2):
            if nums1[right] > val:
                result[idx] = nums1[right]
                right -= 1
            else:
                result[idx] = nums1[left]
                left += 1
        return result
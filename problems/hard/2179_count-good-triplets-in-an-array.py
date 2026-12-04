class Solution:
    def goodTriplets(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        
        # pos_in_nums2[v] = index of value v in nums2
        pos_in_nums2 = [0] * n
        for idx, val in enumerate(nums2):
            pos_in_nums2[val] = idx
        
        # Transform nums1 into its positions in nums2
        # arr[i] = position in nums2 of the value at nums1[i]
        arr = [pos_in_nums2[val] for val in nums1]
        
        # Binary Indexed Tree (Fenwick Tree) for range sum queries
        class BIT:
            def __init__(self, size):
                self.n = size
                self.tree = [0] * (size + 1)
            
            def add(self, idx, delta):
                # Add delta at index idx (1-based)
                i = idx + 1  # convert to 1-based
                while i <= self.n:
                    self.tree[i] += delta
                    i += i & -i
            
            def sum(self, idx):
                # Prefix sum from 0 to idx (inclusive), idx can be -1
                if idx < 0:
                    return 0
                i = idx + 1
                s = 0
                while i > 0:
                    s += self.tree[i]
                    i -= i & -i
                return s
        
        bit_left = BIT(n)
        # left_smaller[i] = number of elements before i in arr that are smaller than arr[i]
        left_smaller = [0] * n
        for i in range(n):
            # Count elements <= arr[i] - 1 in the BIT
            left_smaller[i] = bit_left.sum(arr[i] - 1)
            bit_left.add(arr[i], 1)
        
        bit_right = BIT(n)
        # right_greater[i] = number of elements after i in arr that are larger than arr[i]
        right_greater = [0] * n
        for i in range(n - 1, -1, -1):
            # Total elements seen so far (right side) = n - 1 - i
            # Elements <= arr[i] on right = bit_right.sum(arr[i])
            # So elements > arr[i] = (n - 1 - i) - bit_right.sum(arr[i])
            right_greater[i] = (n - 1 - i) - bit_right.sum(arr[i])
            bit_right.add(arr[i], 1)
        
        # For each middle element y (index i), number of good triplets with y as middle
        # = left_smaller[i] * right_greater[i]
        ans = 0
        for i in range(n):
            ans += left_smaller[i] * right_greater[i]
        
        return ans
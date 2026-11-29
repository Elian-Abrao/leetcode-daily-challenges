from __future__ import annotations

class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(arr)
        
        # For each element arr[i], we need to find:
        # - left[i]: number of contiguous subarrays ending at i where arr[i] is the minimum
        # - right[i]: number of contiguous subarrays starting at i where arr[i] is the minimum
        # Then contribution of arr[i] = arr[i] * left[i] * right[i] (count-based formula)
        
        # Use monotonic stack to find previous smaller element (strictly smaller)
        left = [0] * n
        stack = []
        for i in range(n):
            # Pop while stack top has value >= arr[i] (strictly greater, to avoid duplicates)
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            # Distance to previous smaller element: if stack empty, use i+1
            left[i] = i - (stack[-1] if stack else -1)
            stack.append(i)
        
        # Use monotonic stack to find next smaller element (strictly smaller)
        right = [0] * n
        stack.clear()
        for i in range(n - 1, -1, -1):
            # Pop while stack top has value > arr[i] (strictly greater to avoid duplicates)
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            # Distance to next smaller element: if stack empty, use n-i
            right[i] = (stack[-1] if stack else n) - i
            stack.append(i)
        
        # Calculate total sum
        total = 0
        for i in range(n):
            # Each subarray where arr[i] is the minimum contributes arr[i]
            # Number of such subarrays = left[i] * right[i]
            contribution = arr[i] * left[i] * right[i]
            total = (total + contribution) % MOD
        
        return total
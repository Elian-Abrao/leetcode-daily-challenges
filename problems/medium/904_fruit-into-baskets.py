class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        """
        Find the maximum number of fruits we can collect with at most two types.
        Uses sliding window to maintain a valid subarray with <= 2 distinct fruit types.
        
        Time: O(n) where n = len(fruits)
        Space: O(1) since hash map holds at most 3 entries
        """
        # Dictionary to track count of each fruit type in current window
        basket: dict[int, int] = {}
        left = 0  # Left boundary of sliding window
        max_fruits = 0
        
        for right, fruit_type in enumerate(fruits):
            # Add current fruit to our basket
            basket[fruit_type] = basket.get(fruit_type, 0) + 1
            
            # If we have more than 2 types, shrink window from left
            # until we're back to at most 2 types
            while len(basket) > 2:
                left_fruit = fruits[left]
                basket[left_fruit] -= 1
                if basket[left_fruit] == 0:
                    del basket[left_fruit]  # Remove type when count reaches 0
                left += 1
            
            # Update maximum window size (current valid subarray length)
            window_size = right - left + 1
            max_fruits = max(max_fruits, window_size)
        
        return max_fruits
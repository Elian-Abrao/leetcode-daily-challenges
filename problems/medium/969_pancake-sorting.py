class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        """
        Sort the array using pancake flips and return the list of k-values
        (each flip reverses the first k elements).
        The algorithm places the largest unsorted element to its correct
        position using at most two flips per element.
        """
        result = []
        n = len(arr)

        # Process from the largest element down to 2.
        # Numbers are 1..n and we place the largest remaining at each step.
        for size in range(n, 1, -1):
            # Find the current index of the element we want to place ('size')
            idx = arr.index(size)          # 0-indexed position

            # Already at its correct position (end of the unsorted portion)
            if idx == size - 1:
                continue

            # If not already at the front, bring it to index 0
            if idx != 0:
                # Flip the prefix ending at 'idx' so that 'size' moves to the front
                arr[:idx + 1] = arr[:idx + 1][::-1]
                result.append(idx + 1)     # k = number of elements flipped

            # Now 'size' is at index 0. Flip the entire unsorted part
            # so that 'size' ends up at its correct position (index size-1).
            arr[:size] = arr[:size][::-1]
            result.append(size)

        return result
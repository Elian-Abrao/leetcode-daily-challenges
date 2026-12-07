class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        # Number of rows (strings)
        n = len(strs)
        # Edge case: a single row means every column is trivially sorted
        if n <= 1:
            return 0

        # Length of each string (number of columns)
        m = len(strs[0])
        deletions = 0

        # Check each column independently
        for col in range(m):
            # Compare adjacent rows in this column
            for row in range(1, n):
                # If we find a descending pair, column is unsorted
                if strs[row][col] < strs[row - 1][col]:
                    deletions += 1
                    break  # No need to check remaining rows

        return deletions
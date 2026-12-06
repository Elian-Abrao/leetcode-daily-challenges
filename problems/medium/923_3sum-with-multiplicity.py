class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        MOD = 10**9 + 7
        
        # Count occurrences of each value (values are in [0, 100])
        count = [0] * 101
        for val in arr:
            count[val] += 1
        
        result = 0
        
        # Iterate over all possible values for the three numbers
        # i <= j <= k to avoid counting permutations of the same triple
        for i in range(101):
            if count[i] == 0:
                continue
            for j in range(i, 101):
                if count[j] == 0:
                    continue
                k = target - i - j
                if k < 0 or k > 100 or count[k] == 0:
                    continue
                if k < j:
                    continue  # ensure i <= j <= k
                    
                # Case 1: all three values are the same (i == j == k)
                if i == j == k:
                    # Choose 3 out of count[i] items
                    if count[i] >= 3:
                        comb = count[i] * (count[i] - 1) * (count[i] - 2) // 6
                        result = (result + comb) % MOD
                        
                # Case 2: exactly two values are the same (i == j != k)
                elif i == j:
                    # Choose 2 from count[i] and 1 from count[k]
                    if count[i] >= 2:
                        comb = (count[i] * (count[i] - 1) // 2) * count[k]
                        result = (result + comb) % MOD
                        
                # Case 3: exactly two values are the same (i != j == k)
                elif j == k:
                    # Choose 1 from count[i] and 2 from count[j]
                    if count[j] >= 2:
                        comb = count[i] * (count[j] * (count[j] - 1) // 2)
                        result = (result + comb) % MOD
                        
                # Case 4: all three values are distinct (i < j < k)
                else:
                    comb = count[i] * count[j] * count[k]
                    result = (result + comb) % MOD
        
        return result
class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        
        # last_occur[c] stores the total count of distinct subsequences 
        # ending with character c (as the last character) that we have seen so far.
        last_occur = [0] * 26
        
        total = 0  # total number of distinct non-empty subsequences so far
        
        for ch in s:
            idx = ord(ch) - ord('a')
            # The new subsequences that can be formed by appending ch to:
            # 1) all existing distinct subsequences (including empty) → total + 1
            # But we must subtract the subsequences that would be duplicates
            # because they were already counted ending with the same char.
            new_count = (total + 1) % MOD
            
            # Subtract the count that was previously recorded for this character.
            # This prevents duplicate subsequences ending with the same character.
            # Adding MOD ensures non-negative result.
            distinct_new = (new_count - last_occur[idx] + MOD) % MOD
            
            # Update total with the newly added distinct subsequences.
            total = (total + distinct_new) % MOD
            
            # Update the last occurrence count for this character.
            # The new total of subsequences ending with ch is the new_count
            # (all subsequences that now can end with ch).
            last_occur[idx] = (last_occur[idx] + distinct_new) % MOD
        
        return total
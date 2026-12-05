from __future__ import annotations

class Solution:
    def isValid(self, s: str) -> bool:
        """
        Determine if s can be obtained by repeatedly inserting "abc" into an
        initially empty string.  Equivalent to checking if we can reduce s to
        an empty string by repeatedly removing contiguous "abc" substrings.
        
        We simulate the process with a stack.  Whenever the top three characters
        on the stack form "abc", we pop them.  If the final stack is empty, the
        string is valid.
        
        Time: O(n) where n = len(s), each character pushed/popped at most once.
        Space: O(n) for the stack.
        """
        stack: list[str] = []
        # Sentinel to simplify boundary checks: ensure stack never underflows.
        # We will compare the last three characters; having a dummy avoids
        # repeated length checks.
        # Using a placeholder that cannot be part of "abc".
        stack.append('')
        
        for ch in s:
            stack.append(ch)
            # Check if the last three characters form "abc"
            if stack[-3:] == ['a', 'b', 'c']:
                # Pop the three characters.
                stack.pop()
                stack.pop()
                stack.pop()
        
        # The sentinel remains; valid only when only the sentinel is left.
        return len(stack) == 1
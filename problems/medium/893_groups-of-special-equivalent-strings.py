from __future__ import annotations

class Solution:
    def numSpecialEquivGroups(self, words: list[str]) -> int:
        """
        Returns the number of groups of special-equivalent strings.
        Two strings are special-equivalent if they have the same multiset
        of characters at even indices and same multiset at odd indices.
        We compute a canonical signature for each word and count distinct ones.
        """
        seen = set()
        for w in words:
            # Separate characters by parity of index.
            # Since all words have the same length, we can simply iterate.
            even_chars = []
            odd_chars = []
            for i, ch in enumerate(w):
                if i % 2 == 0:
                    even_chars.append(ch)
                else:
                    odd_chars.append(ch)

            # Sort both lists to get a canonical representation.
            even_chars.sort()
            odd_chars.sort()

            # Combine into a unique signature.
            # Using a tuple of sorted strings works and is hashable.
            signature = (''.join(even_chars), ''.join(odd_chars))
            seen.add(signature)

        # Number of distinct signatures equals number of groups.
        return len(seen)
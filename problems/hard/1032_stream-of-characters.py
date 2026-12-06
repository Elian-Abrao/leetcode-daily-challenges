from collections import deque

class StreamChecker:
    def __init__(self, words: list[str]):
        # Build a trie of reversed words.
        # Sentinel '#' marks a node as the end of a word.
        self.root = {}
        # Determine the maximum length among all words (for stream buffer size).
        self.max_len = 0
        for w in words:
            self.max_len = max(self.max_len, len(w))
            node = self.root
            # Insert word in reverse order.
            for ch in reversed(w):
                if ch not in node:
                    node[ch] = {}   # new node
                node = node[ch]
            node['#'] = True        # mark word end

        # Circular buffer that stores the last `max_len` characters of the stream.
        # If there are no words, max_len is 0 and the buffer stores nothing.
        self.stream = deque(maxlen=self.max_len)

    def query(self, letter: str) -> bool:
        # Append the new character to the stream (buffer automatically drops old ones).
        self.stream.append(letter)

        # If no word exists, the answer is always false.
        if self.max_len == 0:
            return False

        # Walk down the reversed trie along the characters of the stream,
        # starting from the most recent character and moving backwards.
        node = self.root
        for ch in reversed(self.stream):
            # If the current character is not a child, no longer suffix can match.
            if ch not in node:
                break
            node = node[ch]
            # If we have reached an end marker, the current suffix is a word.
            if '#' in node:
                return True

        return False
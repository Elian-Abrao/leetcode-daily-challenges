class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        # If lengths differ, rotation is impossible
        if len(s) != len(goal):
            return False

        # A rotation of s is a substring of s+s of length len(s).
        # Conversely, any such substring corresponds to a rotation.
        # Hence check if goal appears as a substring.
        return goal in s + s
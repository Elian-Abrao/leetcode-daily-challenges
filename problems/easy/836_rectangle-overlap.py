class Solution:
    def isRectangleOverlap(self, rec1: list[int], rec2: list[int]) -> bool:
        # Extract coordinates for clarity
        x1, y1, x2, y2 = rec1  # bottom-left and top-right of first rectangle
        x3, y3, x4, y4 = rec2  # bottom-left and top-right of second rectangle
        
        # Two rectangles overlap if and only if their projections onto
        # both the x-axis and y-axis overlap.
        #
        # For x-axis overlap: the left edge of one rectangle must be
        # strictly less than the right edge of the other.
        # Since area must be positive, we use strict inequality.
        # If rec1 is entirely to the left of rec2: x2 <= x3
        # If rec1 is entirely to the right of rec2: x4 <= x1
        # Overlap on x-axis requires: x1 < x4 AND x3 < x2
        
        # Check x-axis overlap
        x_overlap = x1 < x4 and x3 < x2
        
        # Check y-axis overlap
        y_overlap = y1 < y4 and y3 < y2
        
        # Intersection has positive area only if both axes overlap
        return x_overlap and y_overlap
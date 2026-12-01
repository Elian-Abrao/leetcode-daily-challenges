from typing import List
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        Returns the k closest points to the origin using Euclidean distance.
        Uses a max-heap of size k for O(n log k) time and O(k) space.
        """
        # Edge case: if k equals total points, return all points directly
        if k == len(points):
            return points
        
        # Max-heap stores (-distance_squared, index) to keep smallest distances
        # Python's heapq is a min-heap, so we negate distance for max-heap behavior
        heap = []
        
        for idx, (x, y) in enumerate(points):
            # Compute squared Euclidean distance (avoid sqrt for performance)
            dist_sq = x * x + y * y
            
            if len(heap) < k:
                # Build heap with first k points
                heapq.heappush(heap, (-dist_sq, idx))
            else:
                # If current point is closer than the farthest in heap, replace it
                # Compare distances (negated so -dist_sq > -largest_dist_sq when closer)
                if -dist_sq > heap[0][0]:  # Since max-heap, top has largest distance
                    heapq.heapreplace(heap, (-dist_sq, idx))
        
        # Extract original points using stored indices
        return [points[idx] for _, idx in heap]
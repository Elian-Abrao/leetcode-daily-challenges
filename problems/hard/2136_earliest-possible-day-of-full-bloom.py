from typing import List

class Solution:
    def earliestFullBloom(self, plantTime: List[int], growTime: List[int]) -> int:
        """
        Returns the earliest day when all flowers bloom.
        Approach: plant seeds with longer grow time first (greedy).
        """
        # Pair each plant time with its grow time, then sort by grow time descending.
        # Reason: longer-growing seeds should be started earlier to minimize overall wait.
        seeds = sorted(zip(plantTime, growTime), key=lambda x: -x[1])

        total_plant_days = 0  # cumulative days spent planting so far
        earliest_bloom = 0

        for plant, grow in seeds:
            # Plant this seed (total_plant_days increases by plant)
            total_plant_days += plant
            # This seed will bloom at total_plant_days + grow (since growth starts after planting)
            bloom_day = total_plant_days + grow
            # Keep the maximum bloom day among all seeds
            earliest_bloom = max(earliest_bloom, bloom_day)

        return earliest_bloom
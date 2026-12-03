class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        """
        Simulates the prison state after n days using cycle detection.
        Since there are only 2^8 possible states (or less after the first day),
        we can detect a repeating cycle and avoid simulating all n days.
        """
        # Helper to compute the next day's state.
        def next_day(state: list[int]) -> list[int]:
            new = [0] * 8
            # Ends always become 0 (no two neighbours).
            new[0] = 0
            new[7] = 0
            # Middle cells: become 1 iff both neighbours are equal.
            for i in range(1, 7):
                new[i] = 1 if state[i - 1] == state[i + 1] else 0
            return new

        # Convert to tuple for hashing (list is not hashable).
        curr = tuple(cells)
        # Map each state (tuple) to the day it first appears.
        seen = {curr: 0}
        # List of states by day index: states[day] = state_tuple
        states = [curr]

        # Simulate day by day up to n.
        day = 0
        while day < n:
            day += 1  # We are about to compute the state for this day.
            prev = states[-1]
            nxt = next_day(list(prev))
            nxt_tup = tuple(nxt)

            if nxt_tup in seen:
                # Cycle detected: the current state first occurred at cycle_start.
                cycle_start = seen[nxt_tup]
                cycle_len = day - cycle_start
                # We want the state after n days.
                if n >= cycle_start:
                    # Equivalent day inside the cycle.
                    eq_day = cycle_start + ((n - cycle_start) % cycle_len)
                    return list(states[eq_day])
                # else (n < cycle_start) should not be reached because we
                # detected at day ≤ n, but handle safely.
                return list(states[n])
            else:
                # Record new state and continue.
                seen[nxt_tup] = day
                states.append(nxt_tup)

        # If we never detect a cycle (impossible for n ≤ 1e9, but safe):
        return list(states[n])
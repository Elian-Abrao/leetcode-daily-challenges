class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        n = len(arr)
        if n == 1:
            return 1

        # inc/dec store the length of the longest turbulent subarray ending at
        # the current index, with the last step being increasing (arr[i] > arr[i-1])
        # or decreasing (arr[i] < arr[i-1]) respectively.
        inc = 1
        dec = 1
        best = 1

        for i in range(1, n):
            if arr[i] > arr[i-1]:
                # Current step is up: it can only extend a subarray that ended with a down step.
                inc_new = dec + 1
                dec_new = 1          # No down-ending subarray can end here.
            elif arr[i] < arr[i-1]:
                inc_new = 1
                dec_new = inc + 1
            else:   # Equality resets all turbulence.
                inc_new = 1
                dec_new = 1

            inc, dec = inc_new, dec_new
            best = max(best, inc, dec)

        return best
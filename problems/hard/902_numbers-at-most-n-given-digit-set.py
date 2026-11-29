class Solution:
    def atMostNGivenDigitSet(self, digits: list[str], n: int) -> int:
        n_str = str(n)
        m = len(n_str)
        digit_ints = sorted(int(ch) for ch in digits)
        d = len(digits)
        # number of non-zero digits (for leading digit constraint)
        non_zero = sum(1 for x in digit_ints if x != 0)

        total = 0
        # numbers with fewer digits
        for length in range(1, m):
            total += non_zero * (d ** (length - 1))

        # numbers with the same number of digits
        for i, ch in enumerate(n_str):
            target = int(ch)
            less = 0
            for dig in digit_ints:
                if i == 0 and dig == 0:  # leading zero not allowed
                    continue
                if dig < target:
                    less += 1
                else:
                    break
            total += less * (d ** (m - i - 1))
            if target not in digit_ints:
                break
            if i == m - 1:   # n itself can be formed
                total += 1

        # special adjustment for the case where a single digit set is larger
        # than the first digit of n (e.g., digits=["9"], n=100)
        if len(digits) == 1 and m > 1 and n_str[0] < digits[0]:
            total += 1

        return total
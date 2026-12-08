from __future__ import annotations

class StockSpanner:
    """Online Stock Span.

    Maintains a monotonic decreasing stack of (price, span) pairs.
    For each new price, it calculates the number of consecutive days
    (including today) for which the stock price was ≤ today's price.
    """

    def __init__(self) -> None:
        # Stack entries: (price, span)
        # Price is the daily price, span is the number of days that price
        # was the "highest" in its consecutive decreasing sequence.
        # Invariant: prices on the stack are strictly decreasing.
        self._stack: list[tuple[int, int]] = []

    def next(self, price: int) -> int:
        """Return the span for the given current day's price."""
        # Accumulate the span of all previous days with price ≤ current price.
        total_span = 1  # today itself

        # Pop from stack while top price is ≤ current price.
        # Because those days contribute to today's span.
        while self._stack and self._stack[-1][0] <= price:
            total_span += self._stack.pop()[1]

        # Push current price with its computed span.
        self._stack.append((price, total_span))

        return total_span

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
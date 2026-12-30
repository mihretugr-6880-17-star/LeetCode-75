class StockSpanner:

    def __init__(self):
        self.price_spans = []

    def next(self, price: int) -> int:
        if not self.price_spans:
            self.price_spans.append((price, 1))
            return 1

        if price < self.price_spans[-1][0]:
            self.price_spans.append((price, 1))
            return 1

        span = 1

        while self.price_spans and self.price_spans[-1][0] <= price:
            i, old_span = self.price_spans.pop()
            span += old_span

        self.price_spans.append((price, span))
        return span

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
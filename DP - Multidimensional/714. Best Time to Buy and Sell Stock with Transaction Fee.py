class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        if not prices:
            return 0

        if len(prices) == 1:
            return 0

        if len(prices) == 2:
            return max(0, prices[1] - prices[0] - fee)

        if max(prices) - min(prices) <= fee:
            return 0

        no_stock = 0
        has_stock = -prices[0]

        for i in range(1, len(prices)):
            price = prices[i]

            sell_now = has_stock + price - fee
            buy_now = no_stock - price

            best_no_stock = max(no_stock, sell_now)
            best_has_stock = max(has_stock, buy_now)

            no_stock = best_no_stock
            has_stock = best_has_stock

        return no_stock
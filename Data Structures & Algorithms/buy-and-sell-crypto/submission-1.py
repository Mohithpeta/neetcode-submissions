class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            # 1. Update the minimum buying price
            min_price = min(price,min_price)
            

            # 2. Calculate today's potential profit
            profit = price - min_price
            

            # 3. Update the maximum profit
            max_profit = max(profit, max_profit)

        return max_profit
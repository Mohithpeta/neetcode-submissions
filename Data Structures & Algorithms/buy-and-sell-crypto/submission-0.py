class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # two pointer approach
        # minimum from left
        # maximum from right
        # there will be no trade days
        # above approach won't work 
        # at every item i calculate the profit and see if it's the maximum
        profit = 0
        for i in range (len(prices)):
            for j in range(i,len(prices)):
                cur_profit = prices[j] - prices[i]
                profit = max(profit, cur_profit)

        return profit

                
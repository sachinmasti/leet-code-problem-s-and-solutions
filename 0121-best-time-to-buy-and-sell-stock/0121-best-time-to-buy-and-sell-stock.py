class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit,min_price = 0,prices[0]

        for p in prices[1:]:
            if p < min_price:
                min_price = p
            today_profit = p - min_price
            max_profit = max(today_profit,max_profit)
        
        return max_profit
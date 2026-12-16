class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 1000000
        for right in range(len(prices)):
            # if we found a lower amount, reset the window from that value
            if left >= prices[right]:
                left = prices[right]
            max_profit = max(max_profit, prices[right] - left)

        return max_profit

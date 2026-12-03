class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        current_max = 0
        lowest_until_this = prices[0]

        for price in prices[1:]:
            if price >= lowest_until_this:
                current_max = max(current_max, price - lowest_until_this)
            else:
                lowest_until_this = price
        return current_max


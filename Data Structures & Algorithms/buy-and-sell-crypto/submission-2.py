class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointer
        l, r = 0, 1
        res = 0

        while r < len(prices):
            profit = prices[r] - prices[l]
            # L is cheapest so far, attempt to find larger sell
            if prices[r] > prices[l]:

                r += 1
            else:
                # found cheaper buy
                l = r
                r = r + 1

            res = max(res, profit)
        return res
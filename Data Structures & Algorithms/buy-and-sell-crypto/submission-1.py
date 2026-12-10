class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force would be iterating through all values O(n*n)
        res = 0
        for i in range(len(prices)):
            for n in range(i + 1, len(prices)):
                res = max(res, prices[n] - prices[i])
        return res

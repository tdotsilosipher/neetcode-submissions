class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # use 1 - max(piles) as binary search range of k
        # each pile is pile // k
        # use binary search to find k

        # can use binary search on non array just integers!
        # find minimum eating speed within h hours
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2
            total = 0
            for p in piles:
                total += math.ceil(float(p) / k)
            if total <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res
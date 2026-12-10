class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        res = 0

        for i in numbers:
            if i - 1 not in numbers:
                count = 1
                curr = i + 1
                while curr in numbers:
                    count += 1
                    curr += 1
                res = max(res, count)
        return res
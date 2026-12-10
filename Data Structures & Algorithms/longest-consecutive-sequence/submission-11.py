class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # set to check
        numbers = set(nums)
        res = 0
        # for i in number 
        # if it is beginning of sequence
        # {0} COUNTS AS 1
        # while i + count is in number increment 1
        # max(res, count)

        for i in numbers:
            if i - 1 not in numbers:
                count = 1
                while i + count in numbers:
                    count += 1
                res = max(res, count)
        return res 
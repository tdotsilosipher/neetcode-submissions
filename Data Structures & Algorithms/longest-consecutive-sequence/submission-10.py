class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        res = 0
        # for each number if it is beginning of sequence 1 number is 1
        # count up
        for i in numbers:
            if i - 1 not in numbers:
                count = 1
                curr = i
                while curr + 1 in numbers:
                    count += 1
                    curr += 1
                res = max(res, count)
        return res
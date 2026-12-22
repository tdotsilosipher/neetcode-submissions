class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            # if m is apart of left section
            if nums[m] >= nums[l]:
                # if target is not in left side
                if target < nums[l] or target > nums[m]:
                    l = m + 1
                else:
                    r = m - 1
            # if m is not apart of left section
            else:
                if target > nums[r] or target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
        return -1
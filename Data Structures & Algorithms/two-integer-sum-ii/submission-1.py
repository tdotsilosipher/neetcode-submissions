class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # use two ptrs one left one right
        # if l and r  = target return index
        # solution is guarenteed
        l,r = 0, len(numbers) - 1
        curr = numbers[l] + numbers[r]
        while curr != target and l < r:
            curr = numbers[l] + numbers[r]
            if curr < target:
                l += 1
            elif curr > target:
                r -= 1
        

        return [l+1, r+1]

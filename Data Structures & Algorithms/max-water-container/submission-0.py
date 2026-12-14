class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute for would be n^2
        # area is dist in index * smaller height
        # move lower bar
        l, r = 0, len(heights) - 1
        maxArea = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            maxArea = max(maxArea, area)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return maxArea
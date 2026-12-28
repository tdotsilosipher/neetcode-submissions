class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # widest area is based on the shortest bar
        # keep stack of increasing height order, with the earliest index the height can start
        # if new bar is shorter than top of the stack means taller bar cannot extend to the right
            # pop can compute the area it could cover
        # shorter bar starts as far left as popped bar's start index (reuse index)
        # after whole pass compute areas for remiaining bars in stack extending them to the end
        maxArea = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                maxArea = max(maxArea, height * (i - idx))
                start = idx
            stack.append((start, h))
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea
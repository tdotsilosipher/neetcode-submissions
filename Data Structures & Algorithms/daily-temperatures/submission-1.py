class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # default state is 0 = no higher temp
        # answer is array
        res = [0] * len(temperatures)
        # need to backtrack or keep index (enumerate)
        # stack to keep track, pop all and then append
        stack = []
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                # get index is i - index
                temp, idx = stack.pop()
                res[idx] = i - idx
            stack.append([t, i])
        return res
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # stack
        #output is an array
        # 0 if cannot find a higher temp so default to 0
        res = [0] * len(temperatures)
        stack = []
        # once find higher return index distance
        # add on to stack
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                temp, index = stack.pop()
                res[index] = i - index
            stack.append([t, i])
        return res
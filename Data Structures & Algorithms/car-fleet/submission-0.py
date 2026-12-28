class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # compare the times
        # start backwards from stack
        # (target - position) / speed = time to reach target
        # add on stack
        # if stack latest >= second latest pop top and keep slower and prev position
        #combine 
        pairs = [(p, s) for p, s in zip(position, speed)]
        pairs.sort(reverse=True)
        stack = []
        for p, s in pairs:
            stack.append((target - p) / s)
            # ignore first, if stack has 2 or more and comparison
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)